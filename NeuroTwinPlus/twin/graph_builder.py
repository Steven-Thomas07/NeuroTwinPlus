import networkx as nx
def build_brain_graph(df):
    G = nx.Graph()
    G.add_nodes_from(["Amygdala", "Prefrontal Cortex", "Hippocampus"])
    stress, sleep = df['stress'].mean(), df['sleep_hours'].mean()
    G.add_edge("Amygdala", "Prefrontal Cortex", weight=stress/10)
    G.add_edge("Prefrontal Cortex", "Hippocampus", weight=sleep/10)
    return G
