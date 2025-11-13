from sklearn.cluster import KMeans
import pandas as pd

def cluster_moods(df):
    X = df[['stress', 'sleep_hours']].values
    kmeans = KMeans(n_clusters=3, n_init='auto').fit(X)
    return kmeans.labels_
