
import joblib
import os
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.joblib")

class AnomalyDetector:
    def __init__(self, model_path=MODEL_PATH):
        self.model = None
        if os.path.exists(model_path):
            try:
                self.model = joblib.load(model_path)
                print("Model loaded successfully.")
            except Exception as e:
                print("Model load failed:", e)
        else:
            print("No model found. Anomaly detection disabled.")

    def is_anomaly(self, features):
        if self.model is None:
            return False

        arr = np.array([[
            features.get("temp", 0),
            features.get("hum", 0),
            features.get("pressure", 0),
            features.get("accel_mag", 0)
        ]])

        pred = self.model.predict(arr)
        return pred[0] == -1
