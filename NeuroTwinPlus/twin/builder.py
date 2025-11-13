import pandas as pd, numpy as np, logging
from predictor.risk import predict_depression
from predictor.mood_cluster import cluster_moods
from predictor.forecast import forecast_mood
from twin.graph_builder import build_brain_graph

logging.basicConfig(filename='logs/neurotwin.log', level=logging.INFO)

class DigitalTwin:
    def __init__(self, mood_file):
        self.df = pd.read_csv(f"NeuroTwinPlus/{mood_file}")
        self.risk = 0
        self.graph = None
        self.forecast = None

    def build(self):
        logging.info(f"Building Digital Twin for {len(self.df)} days of data")
        self.risk = predict_depression(self.df['stress'].mean(), self.df['sleep_hours'].mean())
        self.graph = build_brain_graph(self.df)
        self.forecast = forecast_mood(self.df)
        self.df['cluster'] = cluster_moods(self.df)
        print("Twin ready. Graph, forecast and clusters built.")

    def predict_depression(self):
        return int(self.risk)
