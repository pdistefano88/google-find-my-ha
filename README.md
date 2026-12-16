# GoogleFindMyTools Home Assistant

This is based on https://github.com/leonboe1/GoogleFindMyTools and https://github.com/endeavour/GoogleFindMyTools-homeassistant.

With respect to the latter, I have done some refactoring, type hinting and removal of redundant code. Most importantly, 
I provide a Dockerfile to run the app as a service. 

### Google authentication

From this checkout on a computer with up-to-date Chrome, run:

```sh
uv run google-find-my-ha-auth
```

Press Enter when prompted and sign into Chrome with your Find Hub account. The command
creates `secrets.json` in the current directory after Google accepts the token.
Use `--secrets-dir /path/to/directory` to choose a different directory.

To refresh a deployment, copy its existing `secrets.json` to that directory before
running the command. This keeps its Firebase device registration and other saved keys.
After the command succeeds, copy the file to the host path mounted at `/var/secrets.json`
and restart the container.


- MQTT_BROKER: MQTT broker host
- MQTT_PORT: MQTT port, defaults to "1883"
- MQTT_USERNAME: MQTT username
- MQTT_PASSWORD: MQTT password
- POLL_INTERVAL: Poll interval in seconds. Location data will be pulled accordingly.
- FCM_RECONNECT_FAILURE_THRESHOLD: Reconnect the FCM listener after this many consecutive empty/timeout polls for one device. Defaults to 5. Set to 0 to disable.
- LOG_LEVEL: Log level, defaults to INFO

It includes a new script, publish_mqtt.py that will publish the location of all your devices to an MQTT broker. These devices are then discoverable by home assistant and you can display them on a map, make automations etc.

Just run this script on a cronjob every so often to keep things up to date.
