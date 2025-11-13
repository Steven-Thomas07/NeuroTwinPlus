import numpy as np
def forecast_mood(df):
    days = np.arange(len(df))
    trend = np.polyfit(days, df['stress'], 1)
    next_stress = trend[0] * (len(df)+1) + trend[1]
    return max(0, min(10, next_stress))
