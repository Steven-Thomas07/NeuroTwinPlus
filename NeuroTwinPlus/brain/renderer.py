import plotly.graph_objects as go

def render_brain(risk):
    colors = ['green', 'orange', 'red'] if risk > 70 else ['green', 'yellow', 'blue']
    sizes = [15, 20, 12]
    fig = go.Figure(data=[go.Scatter3d(
        x=[0, 1, 2], y=[0, 1, 0], z=[0, 0, 1],
        mode='markers+text',
        marker=dict(size=sizes, color=colors),
        text=["Prefrontal", "Amygdala", "Hippocampus"],
        textposition="top center"
    )])
    fig.update_layout(title=f"Brain Twin | Risk={risk}%", height=600)
    return fig
