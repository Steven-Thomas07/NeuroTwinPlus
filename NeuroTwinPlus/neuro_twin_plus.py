from twin.builder import DigitalTwin
from dashboard.app import run_dashboard

print("🧠 Building your enhanced NeuroTwin+ ...")
twin = DigitalTwin("data/sample_mood_log.csv")
twin.build()
risk = twin.predict_depression()
print(f"7-Day Depression Risk: {risk}%")
run_dashboard(twin)
