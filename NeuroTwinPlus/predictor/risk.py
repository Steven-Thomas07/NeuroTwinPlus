import numpy as np
def predict_depression(avg_stress, avg_sleep):
    base = 45 + (avg_stress * 5.5) - (avg_sleep * 4)
    noise = np.random.uniform(-5, 5)
    return np.clip(base + noise, 0, 100)
