
import time, os, socket
from sensors import read_env, read_imu, set_color, clear_led
from processing import RunningWindow, simple_fuse, zscore_outlier
from mqtt_client import MQTTClient
from anomaly import AnomalyDetector
import dashboard
import threading

EDGE_ID = os.uname().nodename  # use hostname as device ID


def main_loop():
    # Rolling windows for smoothing & spike detection
    temp_win = RunningWindow(maxlen=60)
    acc_win = RunningWindow(maxlen=60)

    # MQTT middleware
    mqtt = MQTTClient(broker="localhost", port=1883, topic_base="sense")

    # Load AI model (if model.joblib exists)
    detector = AnomalyDetector()

    # Start dashboard server (Flask + SocketIO)
    t = threading.Thread(target=dashboard.run_dashboard, daemon=True)
    t.start()

    print("Starting Sense HAT monitoring loop...")
    print("Dashboard: http://<your-pi-ip>:5000")

    while True:
       
        env = read_env()
        imu = read_imu()

        if env["temperature"] is not None:
            temp_win.append(env["temperature"])

        acc_win.append(imu["accel_mag"])

        # -------------------------
        # 2. Fuse + spike detection
        # -------------------------
        fused = simple_fuse(env, imu)
        anomaly = detector.is_anomaly(fused)

        temp_spike = False
        if env["temperature"] is not None:
            temp_spike = zscore_outlier(env["temperature"], temp_win, thresh=3.0)

        acc_spike = zscore_outlier(imu["accel_mag"], acc_win, thresh=4.0)

        # -------------------------
        # 3. LED logic (adaptive UI)
        # -------------------------
        if anomaly or temp_spike:
            set_color(255, 0, 0)        # RED – Critical
            level = "critical"
        elif acc_spike:
            set_color(255, 165, 0)      # ORANGE – Warning
            level = "warning"
        elif imu["accel_mag"] > 2.0:
            set_color(255, 255, 0)      # YELLOW – Movement
            level = "motion"
        else:
            set_color(0, 40, 0)         # GREEN – Normal
            level = "normal"

        # -------------------------
        # 4. Build payload + MQTT
        # -------------------------
        payload = {
            "ts": time.time(),
            "env": env,
            "imu": imu,
            "fused": fused,
            "anomaly": bool(anomaly),
            "temp_spike": bool(temp_spike),
            "acc_spike": bool(acc_spike),
            "level": level
        }

        mqtt.publish_sensor(EDGE_ID, payload)

        if anomaly or temp_spike or acc_spike:
            mqtt.publish_alert(EDGE_ID, payload)

        # -------------------------
        # 5. Update Dashboard
        # -------------------------
        dashboard.update_latest(payload)

        
        try:
            from sense_hat import SenseHat
            s = SenseHat()
            events = s.stick.get_events()
            for e in events:
                if e.action == "pressed":
                    temp_win = RunningWindow(maxlen=60)
                    acc_win = RunningWindow(maxlen=60)
                    print("Joystick pressed → Windows reset")
        except:
            pass

        time.sleep(1.0)


if __name__ == "__main__":
    main_loop()
