from sense_hat import SenseHat
import math

sense = SenseHat()

def read_env():
    try:
        temp = sense.get_temperature()
        hum = sense.get_humidity()
        pres = sense.get_pressure()
    except Exception:
        return {"temperature": None, "humidity": None, "pressure": None}
    return {
        "temperature": round(temp, 2),
        "humidity": round(hum, 2),
        "pressure": round(pres, 2)
    }

def read_imu():
    accel = sense.get_accelerometer_raw()
    gyro = sense.get_gyroscope_raw()
    ax, ay, az = accel["x"], accel["y"], accel["z"]
    accel_mag = math.sqrt(ax*ax + ay*ay + az*az)
    return {
        "accel": accel,
        "gyro": gyro,
        "accel_mag": round(accel_mag, 3)
    }

def set_color(r,g,b):
    sense.clear(r,g,b)

def clear_led():
    sense.clear()
