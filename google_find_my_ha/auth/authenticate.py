import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from google_find_my_ha.auth.aas_token_retrieval import get_aas_token
from google_find_my_ha.auth.adm_token_retrieval import get_adm_token
from google_find_my_ha.auth.token_cache import SECRETS_FILE
from google_find_my_ha.auth.username_provider import get_username, username_string


def authenticate(secrets_file: Path) -> None:
    """Verify a new Google token before creating or updating the secrets file."""
    original = secrets_file.read_bytes() if secrets_file.exists() else None
    credentials = json.loads(original) if original is not None else {}
    if not isinstance(credentials, dict):
        raise ValueError("secrets.json must contain a JSON object.")
    fcm_credentials = credentials.get("fcm_credentials")
    if fcm_credentials:
        gcm_credentials = fcm_credentials.get("gcm") if isinstance(fcm_credentials, dict) else None
        if not isinstance(gcm_credentials, dict) or not gcm_credentials.get("android_id"):
            raise ValueError("secrets.json contains an invalid Firebase device registration.")
    original_username = credentials.get(username_string, "")
    if not isinstance(original_username, str):
        raise ValueError("secrets.json contains an invalid username.")

    # The existing auth flow writes to the cache during sign-in. Give it a
    # private copy so a failed sign-in or token exchange cannot affect the original.
    with TemporaryDirectory(dir=secrets_file.parent) as staging_dir:
        staged_file = Path(staging_dir) / SECRETS_FILE
        credentials.pop("aas_token", None)
        staged_file.write_text(json.dumps(credentials), encoding="utf-8")
        staged_file.chmod(0o600)
        previous_dir = os.environ.get("SECRETS_DIR")
        os.environ["SECRETS_DIR"] = staging_dir
        try:
            try:
                aas_token = get_aas_token()
            except KeyError as exc:
                raise RuntimeError("Google did not return a usable account token.") from exc
            if not aas_token:
                raise RuntimeError("Google returned an empty account token.")

            username = get_username()
            if not username:
                raise RuntimeError("Google did not return an account email.")
            if original_username and username.casefold() != original_username.casefold():
                raise RuntimeError("Sign in with the Google account used to create secrets.json.")

            try:
                oauth_token = get_adm_token(username)
            except KeyError as exc:
                raise RuntimeError("Google did not accept the new token for Find Hub.") from exc
            if not oauth_token:
                raise RuntimeError("Google returned an empty OAuth token for Find Hub.")
        finally:
            if previous_dir is None:
                del os.environ["SECRETS_DIR"]
            else:
                os.environ["SECRETS_DIR"] = previous_dir

        current = secrets_file.read_bytes() if secrets_file.exists() else None
        if current != original:
            raise RuntimeError("secrets.json changed during sign-in. Run the command again.")
        staged_file.replace(secrets_file)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sign into Google in Chrome and create or refresh secrets.json."
    )
    parser.add_argument(
        "--secrets-dir",
        type=Path,
        default=Path(os.environ.get("SECRETS_DIR", ".")),
        help="directory for secrets.json (default: SECRETS_DIR or the current directory)",
    )
    args = parser.parse_args()
    secrets_file = (args.secrets_dir / SECRETS_FILE).resolve()
    try:
        authenticate(secrets_file)
    except (OSError, RuntimeError, ValueError) as exc:
        parser.exit(1, f"Authentication failed: {exc}\n")
    except (EOFError, KeyboardInterrupt):
        parser.exit(1, "Authentication cancelled.\n")
    print(f"Google accepted the token. Saved {secrets_file}")


if __name__ == "__main__":
    main()
