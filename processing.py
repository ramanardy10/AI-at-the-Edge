
import collections
import statistics

class RunningWindow:
    def __init__(self, maxlen=60):
        self.buf = collections.deque(maxlen=maxlen)

    def append(self, v):
        
        if v is None:
            return
        self.buf.append(v)

    def mean(self):
        if not self.buf:
            return None
        return statistics.mean(self.buf)

    def std(self):
        if len(self.buf) < 2:
            return 0.0
        return statistics.stdev(self.buf)

    def last(self):
        return self.buf[-1] if self.buf else None

def zscore_outlier(value, window, thresh=3.0):
    """Return True if value is an outlier relative to running window using z-score."""
    if value is None or len(window.buf) < 5:
        return False
    m = window.mean()
    s = window.std() or 1e-6
    z = abs((value - m) / s)
    return z > thresh

def simple_fuse(env, imu):
    """Return fused features dict for anomaly detector."""
    return {
        "temp": env.get("temperature"),
        "hum": env.get("humidity"),
        "pressure": env.get("pressure"),
        "accel_mag": imu.get("accel_mag")
    }
