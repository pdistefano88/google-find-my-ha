import asyncio
import base64
import json
import sys
import types

import http_ece
import pytest
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.serialization import (
    Encoding,
    NoEncryption,
    PrivateFormat,
    PublicFormat,
)
from firebase_messaging.proto.mcs_pb2 import DataMessageStanza

from google_find_my_ha.auth import (
    aas_token_retrieval,
    adm_token_retrieval,
    authenticate,
    spot_token_retrieval,
    token_cache,
    token_retrieval,
    username_provider,
)
from google_find_my_ha.auth.fcm_receiver import FcmReceiver


def test_token_cache_reads_writes_and_generates_once(tmp_path, monkeypatch):
    monkeypatch.setenv("SECRETS_DIR", str(tmp_path))

    calls = []

    assert token_cache.get_cached_value("missing") is None
    assert token_cache.get_cached_value_or_set("token", lambda: calls.append(1) or "abc") == "abc"
    assert token_cache.get_cached_value_or_set("token", lambda: calls.append(2) or "def") == "abc"
    assert calls == [1]
    assert json.loads((tmp_path / "secrets.json").read_text())["token"] == "abc"


def test_token_cache_invalid_json_gets_none_and_set_raises(tmp_path, monkeypatch):
    monkeypatch.setenv("SECRETS_DIR", str(tmp_path))
    (tmp_path / "secrets.json").write_text("not-json")

    assert token_cache.get_cached_value("anything") is None
    with pytest.raises(Exception, match="Could not read secrets file"):
        token_cache.set_cached_value("anything", "value")


def test_username_provider_returns_cached_or_empty(monkeypatch):
    monkeypatch.setattr(username_provider, "get_cached_value", lambda name: "user@example.com")
    assert username_provider.get_username() == "user@example.com"
    monkeypatch.setattr(username_provider, "get_cached_value", lambda name: None)
    assert username_provider.get_username() == ""


def test_token_retrieval_uses_scope_app_and_android_id(monkeypatch):
    calls = []

    monkeypatch.setattr(token_retrieval, "get_aas_token", lambda: "aas")
    monkeypatch.setattr(token_retrieval, "FcmReceiver", lambda: types.SimpleNamespace(get_android_id=lambda: "android"))
    monkeypatch.setattr(
        token_retrieval.gpsoauth,
        "perform_oauth",
        lambda *args, **kwargs: calls.append((args, kwargs)) or {"Auth": "oauth"},
    )

    assert token_retrieval.request_token("user", "spot", play_services=True) == "oauth"
    args, kwargs = calls[0]
    assert args == ("user", "aas", "android")
    assert kwargs["service"] == "oauth2:https://www.googleapis.com/auth/spot"
    assert kwargs["app"] == "com.google.android.gms"


def test_aas_token_generation_caches_returned_email(monkeypatch):
    auth_flow = types.SimpleNamespace(request_oauth_account_token_flow=lambda: "account-token")
    monkeypatch.setitem(sys.modules, "google_find_my_ha.auth.auth_flow", auth_flow)
    monkeypatch.setattr(aas_token_retrieval, "get_username", lambda: "old@example.com")
    monkeypatch.setattr(aas_token_retrieval, "FcmReceiver", lambda: types.SimpleNamespace(get_android_id=lambda: "android"))
    monkeypatch.setattr(
        aas_token_retrieval.gpsoauth,
        "exchange_token",
        lambda username, token, android_id: {"Token": "aas", "Email": "new@example.com"},
    )
    cached = []
    monkeypatch.setattr(aas_token_retrieval, "set_cached_value", lambda name, value: cached.append((name, value)))

    assert aas_token_retrieval._generate_aas_token() == "aas"
    assert cached == [("username", "new@example.com")]


def test_get_aas_token_delegates_to_cache(monkeypatch):
    monkeypatch.setattr(aas_token_retrieval, "get_cached_value_or_set", lambda name, generator: (name, generator))
    name, generator = aas_token_retrieval.get_aas_token()
    assert name == "aas_token"
    assert generator is aas_token_retrieval._generate_aas_token


@pytest.mark.parametrize("existing", [False, True])
@pytest.mark.parametrize("oauth_response", [{"Auth": "oauth"}, {"Error": "BadAuthentication"}])
def test_authentication_saves_only_a_verified_token(
    tmp_path, monkeypatch, reimport, fake_firebase_module, existing, oauth_response
):
    secrets_file = tmp_path / "secrets.json"
    fcm_credentials = {
        "gcm": {"android_id": "android"},
        "fcm": {"registration": {"token": "fcm-token"}},
    }
    credentials = {"username": "user@example.com", "fcm_credentials": fcm_credentials}
    if existing:
        credentials["other_key"] = "preserve"
        original = json.dumps({**credentials, "aas_token": "old-token"})
        secrets_file.write_text(original)

    monkeypatch.setenv("SECRETS_DIR", str(tmp_path))
    fcm_receiver = reimport("google_find_my_ha.auth.fcm_receiver").FcmReceiver
    monkeypatch.setattr(aas_token_retrieval, "FcmReceiver", fcm_receiver)
    monkeypatch.setattr(token_retrieval, "FcmReceiver", fcm_receiver)
    auth_flow = types.SimpleNamespace(request_oauth_account_token_flow=lambda: "account-token")
    monkeypatch.setitem(sys.modules, "google_find_my_ha.auth.auth_flow", auth_flow)

    def exchange_token(username, token, android_id):
        assert username == ("user@example.com" if existing else "")
        assert (token, android_id) == ("account-token", "android")
        return {"Token": "new-token", "Email": "user@example.com"}

    monkeypatch.setattr(
        aas_token_retrieval.gpsoauth, "exchange_token", exchange_token
    )

    def assert_original_secrets():
        if existing:
            assert secrets_file.read_text() == original
        else:
            assert not secrets_file.exists()

    def perform_oauth(username, token, android_id, **kwargs):
        assert (username, token, android_id) == ("user@example.com", "new-token", "android")
        assert_original_secrets()
        return oauth_response

    monkeypatch.setattr(token_retrieval.gpsoauth, "perform_oauth", perform_oauth)
    if "Auth" in oauth_response:
        authenticate.authenticate(secrets_file)
        assert json.loads(secrets_file.read_text()) == {**credentials, "aas_token": "new-token"}
    else:
        with pytest.raises(RuntimeError, match="Google did not accept the new token"):
            authenticate.authenticate(secrets_file)
        assert_original_secrets()

    if not existing:
        receiver_client, registration_client = fake_firebase_module.created
        assert receiver_client.credentials == fcm_credentials
        assert registration_client.checkins == 1
        assert not registration_client.started
        assert registration_client.http_client_session.headers["X-Android-Package"] == (
            "com.google.android.apps.adm"
        )


def test_adm_and_spot_tokens_delegate_with_expected_scopes(monkeypatch):
    adm_calls = []
    spot_calls = []
    monkeypatch.setattr(adm_token_retrieval, "request_token", lambda *args: adm_calls.append(args) or "adm")
    monkeypatch.setattr(spot_token_retrieval, "request_token", lambda *args: spot_calls.append(args) or "spot")

    assert adm_token_retrieval.get_adm_token("user") == "adm"
    assert spot_token_retrieval.get_spot_token("user") == "spot"
    assert adm_calls == [("user", "android_device_manager")]
    assert spot_calls == [("user", "spot", True)]


def test_fcm_receiver_handles_credentials_callbacks_and_payload(
    monkeypatch, reimport, fake_firebase_module
):
    monkeypatch.setattr("google_find_my_ha.auth.token_cache.get_cached_value", lambda name: None)
    cached = []
    monkeypatch.setattr("google_find_my_ha.auth.token_cache.set_cached_value", lambda name, value: cached.append((name, value)))
    module = reimport("google_find_my_ha.auth.fcm_receiver")
    module.FcmReceiver._instance = None
    receiver = module.FcmReceiver()
    seen = []

    receiver._on_credentials_updated({"fcm": "creds"})
    receiver.location_update_callbacks.append(seen.append)
    receiver._on_notification(
        {"data": {"com.google.android.apps.adm.FCM_PAYLOAD": base64.b64encode(b"abc").decode()}},
        None,
        None,
    )

    assert cached == [("fcm_credentials", {"fcm": "creds"})]
    assert seen == ["616263"]
    assert module.FcmReceiver() is receiver


@pytest.mark.parametrize(
    ("crypto_key_header", "encryption_header"),
    [
        ("dh={padded}", "salt={padded}"),
        ("dh={unpadded}; p256ecdsa={padded}", "salt={padded}"),
        ("p256ecdsa={padded}, dh={unpadded}", "rs=4096; salt={unpadded}"),
    ],
)
def test_fcm_receiver_decrypts_web_push_headers(
    monkeypatch, tmp_path, crypto_key_header, encryption_header
):
    recipient_key = ec.generate_private_key(ec.SECP256R1())
    sender_key = ec.generate_private_key(ec.SECP256R1())
    recipient_public_key = recipient_key.public_key().public_bytes(
        Encoding.X962, PublicFormat.UncompressedPoint
    )
    sender_public_key = sender_key.public_key().public_bytes(
        Encoding.X962, PublicFormat.UncompressedPoint
    )
    recipient_private_key = recipient_key.private_bytes(
        Encoding.DER, PrivateFormat.PKCS8, NoEncryption()
    )
    salt = b"salt-for-testing"
    secret = b"auth-for-testing"
    credentials = {
        "gcm": {"app_id": "test-app"},
        "keys": {
            "private": base64.urlsafe_b64encode(recipient_private_key).decode("ascii"),
            "secret": base64.urlsafe_b64encode(secret).decode("ascii"),
        },
    }
    (tmp_path / "secrets.json").write_text(json.dumps({"fcm_credentials": credentials}))
    monkeypatch.setenv("SECRETS_DIR", str(tmp_path))
    monkeypatch.setattr(FcmReceiver, "_instance", None)

    receiver = FcmReceiver()
    received = []
    receiver.location_update_callbacks.append(received.append)
    notification = {"data": {"com.google.android.apps.adm.FCM_PAYLOAD": "YWJj"}}
    encrypted = http_ece.encrypt(
        json.dumps(notification).encode("utf-8"),
        salt=salt,
        private_key=sender_key,
        dh=recipient_public_key,
        auth_secret=secret,
        version="aesgcm",
    )
    sender_encoded = base64.urlsafe_b64encode(sender_public_key).decode("ascii")
    salt_encoded = base64.urlsafe_b64encode(salt).decode("ascii")
    message = DataMessageStanza(raw_data=encrypted)
    crypto_key = message.app_data.add(key="crypto-key", value="dh=X")
    message.app_data.add(
        key="encryption",
        value=encryption_header.format(padded=salt_encoded, unpadded=salt_encoded.rstrip("=")),
    )
    message.app_data.add(key="subtype", value="test-app")

    receiver.pc._handle_data_message(message)
    assert received == []

    crypto_key.value = crypto_key_header.format(
        padded=sender_encoded, unpadded=sender_encoded.rstrip("=")
    )
    receiver.pc._handle_data_message(message)
    assert received == ["616263"]


def test_fcm_receiver_register_stop_and_android_id(monkeypatch, reimport, fake_firebase_module):
    monkeypatch.setattr("google_find_my_ha.auth.token_cache.get_cached_value", lambda name: {"gcm": {"android_id": "android"}, "fcm": {"registration": {"token": "token"}}})
    module = reimport("google_find_my_ha.auth.fcm_receiver")
    module.FcmReceiver._instance = None
    receiver = module.FcmReceiver()

    assert receiver.get_android_id() == "android"
    assert receiver.register_for_location_updates(lambda payload: payload, timeout_seconds=0) == "token"
    assert receiver.listening is True
    receiver.stop_listening()
    assert receiver.listening is False
    assert fake_firebase_module.created[-1].stopped is True


def test_fcm_timeout_handler_stops_listener(monkeypatch, reimport, fake_firebase_module):
    monkeypatch.setattr("google_find_my_ha.auth.token_cache.get_cached_value", lambda name: None)
    module = reimport("google_find_my_ha.auth.fcm_receiver")
    module.FcmReceiver._instance = None
    receiver = module.FcmReceiver()
    receiver._listening = True
    asyncio.run(receiver._timeout_handler(0))
    assert receiver.listening is False
