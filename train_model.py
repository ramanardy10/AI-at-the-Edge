
import numpy as np
from sklearn.ensemble import IsolationForest
import joblib
import os

# Create synthetic "normal" data
N = 3000
temps = np.random.normal(25, 1, N)
hums = np.random.normal(45, 3, N)
press = np.random.normal(1013, 1.5, N)
acc = np.random.normal(1.0, 0.2, N)

X = np.vstack([temps, hums, press, acc]).T

model = IsolationForest(contamination=0.01, random_state=42)
model.fit(X)

output = os.path.join(os.path.dirname(__file__), "model.joblib")
joblib.dump(model, output)

print("Model saved to", output)
