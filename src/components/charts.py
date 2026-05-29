import plotly.graph_objects as go


def create_gauge_chart(fake_score: float):
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=fake_score,
            title={"text": "Fake Job Risk Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#991b1b"},
                "steps": [
                    {"range": [0, 40], "color": "#dcfce7"},
                    {"range": [40, 70], "color": "#fef3c7"},
                    {"range": [70, 100], "color": "#fee2e2"},
                ],
            },
        )
    )
    fig.update_layout(height=320)
    return fig


def create_probability_chart(real_score: float, fake_score: float):
    fig = go.Figure(
        data=[
            go.Bar(
                x=["Real Job", "Fake Job"],
                y=[real_score, fake_score],
                text=[f"{real_score}%", f"{fake_score}%"],
                textposition="auto",
            )
        ]
    )

    fig.update_layout(
        title="Prediction Confidence",
        yaxis_title="Confidence (%)",
        height=350,
    )

    return fig