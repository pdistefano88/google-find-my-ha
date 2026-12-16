import asyncio
import base64
import binascii
import logging
import re

from aiohttp import ClientSession
from firebase_messaging import FcmPushClient, FcmRegisterConfig
from firebase_messaging.proto.mcs_pb2 import DataMessageStanza
from http_ece import ECEException  # type: ignore[import-untyped]

from google_find_my_ha.auth.token_cache import get_cached_value, set_cached_value

logger = logging.getLogger(__name__)

ANDROID_CERT_SHA1 = "38918a453d07199354f8b19af05ec6562ced5788"


class _FindHubPushClient(FcmPushClient):
    def _app_data_by_key(
        self, p: DataMessageStanza, key: str, do_not_raise: bool = False
    ) -> str:
        parameter = {"crypto-key": "dh", "encryption": "salt"}.get(key)
        if parameter is None:
            return super()._app_data_by_key(p, key, do_not_raise)

        # firebase-messaging 0.4.5 slices off a fixed prefix and expects
        # padded base64. Supply that format even if the wire header differs.
        header = super()._app_data_by_key(p, key, do_not_raise=True)
        for part in re.split(r"[,;]", header):
            name, _, value = part.partition("=")
            value = value.strip()
            if name.strip().lower() == parameter and value:
                padding = "=" * (-len(value) % 4)
                return f"{parameter}={value}{padding}"

        if do_not_raise:
            return ""
        raise ValueError(f"Missing {parameter} parameter in {key} header")

    def _handle_data_message(self, msg: DataMessageStanza) -> None:
        try:
            super()._handle_data_message(msg)
        except (ValueError, ECEException):
            self._log_warn_with_limit("Skipping invalid encrypted Firebase message")


class FcmReceiver:
    _instance = None
    _listening = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "_initialized") and self._initialized:
            return
        self._initialized = True

        # Define Firebase project configuration
        project_id = "google.com:api-project-289722593072"
        app_id = "1:289722593072:android:3cfcf5bc359f0308"
        api_key = "AIzaSyD_gko3P392v6how2H7UpdeXQ0v2HLettc"
        message_sender_id = "289722593072"
        self.fcm_config = FcmRegisterConfig(
            project_id=project_id,
            app_id=app_id,
            api_key=api_key,
            messaging_sender_id=message_sender_id,
            bundle_id="com.google.android.apps.adm",
        )
        self.credentials = get_cached_value("fcm_credentials")
        self.location_update_callbacks = []
        self.pc = _FindHubPushClient(
            self._on_notification,
            self.fcm_config,
            self.credentials,
            self._on_credentials_updated,
        )
        self.listen_task = None
        self.timeout_task = None
        self._listening = False

    @property
    def listening(self) -> bool:
        return self._listening

    def register_for_location_updates(self, callback, timeout_seconds=60):
        self.location_update_callbacks.append(callback)
        if not self._listening:
            asyncio.get_event_loop().run_until_complete(
                self._register_for_fcm_and_listen(timeout_seconds)
            )
        return self.credentials["fcm"]["registration"]["token"]

    def unregister_location_update_callback(self, callback):
        if callback in self.location_update_callbacks:
            self.location_update_callbacks.remove(callback)

    def stop_listening(self):
        if not self._listening:
            return
        if self.timeout_task and not self.timeout_task.done():
            self.timeout_task.cancel()
        if self.listen_task and not self.listen_task.done():
            self.listen_task.cancel()
        asyncio.get_event_loop().run_until_complete(self.pc.stop())
        self._listening = False

    def get_android_id(self):
        if self.credentials is None:
            with asyncio.Runner(loop_factory=asyncio.new_event_loop) as runner:
                runner.run(self._register_device())
        return self.credentials["gcm"]["android_id"]

    async def _register_device(self):
        # Firebase requires the Android app identity when creating an installation.
        headers = {
            "X-Android-Package": self.fcm_config.bundle_id,
            "X-Android-Cert": ANDROID_CERT_SHA1,
        }
        async with ClientSession(headers=headers) as session:
            registration_client = FcmPushClient(
                self._on_notification,
                self.fcm_config,
                None,
                self._on_credentials_updated,
                http_client_session=session,
            )
            await registration_client.checkin_or_register()
        self.pc.credentials = self.credentials

    # Define a callback function for handling notifications
    def _on_notification(self, obj, notification, data_message):
        # Reset the timeout timer when we receive a notification
        if self.timeout_task and not self.timeout_task.done():
            self.timeout_task.cancel()

        # Check if the payload is present
        if "data" in obj and "com.google.android.apps.adm.FCM_PAYLOAD" in obj["data"]:
            # Decode the base64 string
            base64_string = obj["data"]["com.google.android.apps.adm.FCM_PAYLOAD"]
            decoded_bytes = base64.b64decode(base64_string)
            # Convert to hex string
            hex_string = binascii.hexlify(decoded_bytes).decode("utf-8")
            for callback in list(self.location_update_callbacks):
                callback(hex_string)
        else:
            logger.error("[FCMReceiver] Payload not found in the notification.")

    def _on_credentials_updated(self, creds):
        self.credentials = creds
        # Also store to disk
        set_cached_value("fcm_credentials", self.credentials)
        logger.debug("[FCMReceiver] Credentials updated.")

    async def _timeout_handler(self, timeout_seconds):
        try:
            await asyncio.sleep(timeout_seconds)
            logger.error(f"[FCMReceiver] Timed out after {timeout_seconds} seconds")
            if self._listening:
                await self.pc.stop()
                self._listening = False
        except asyncio.CancelledError:
            # This is normal when a notification is received and the timeout is canceled
            pass

    async def _register_for_fcm(self):
        fcm_token = None
        # Register or check in with FCM and get the FCM token
        while fcm_token is None:
            try:
                fcm_token = await self.pc.checkin_or_register()
            except Exception as e:
                await self.pc.stop()
                logger.error(
                    f"[FCMReceiver] Failed to register with FCM: {e!s}. Retrying..."
                )
                await asyncio.sleep(5)

    async def _register_for_fcm_and_listen(self, timeout_seconds=60):
        await self._register_for_fcm()

        self.listen_task = asyncio.create_task(self.pc.start())
        self._listening = True
        logger.debug(
            "[FCMReceiver] Listening for notifications. This can take a few seconds..."
        )

        # Set up the timeout
        if timeout_seconds > 0:
            self.timeout_task = asyncio.create_task(
                self._timeout_handler(timeout_seconds)
            )


if __name__ == "__main__":
    receiver = FcmReceiver()
    try:
        # Example usage with a 30-second timeout
        def on_location_update(hex_data):
            print(f"Received location update: {hex_data[:20]}...")

        receiver.register_for_location_updates(on_location_update, timeout_seconds=30)
        # Keep the main thread running
        asyncio.get_event_loop().run_forever()
    except KeyboardInterrupt:
        print("Stopping...")
        receiver.stop_listening()
