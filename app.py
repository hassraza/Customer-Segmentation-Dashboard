from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
from fastapi import FastAPI
from fastapi.responses import HTMLResponse


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "clustered_data.csv"
MODEL_PATH = BASE_DIR / "kmeans_model.pkl"


app = FastAPI()


def load_data_and_model() -> tuple[pd.DataFrame, object]:
    df = pd.read_csv(DATA_PATH)
    model = joblib.load(MODEL_PATH)
    return df, model


def build_dashboard_html(selected_cluster: str | None = None) -> str:
    df, _ = load_data_and_model()
    all_clusters = sorted(df["Cluster"].unique())
    if selected_cluster not in all_clusters:
        selected_cluster = all_clusters[0]

    cluster_data = df[df["Cluster"] == selected_cluster]
    avg_features = df.groupby("Cluster")[["Recency", "Frequency", "Monetary"]].mean().reset_index()

    fig_pie = px.pie(df, names="Cluster", title="Proportion of Customers in Each Segment")
    fig_bar = px.bar(
        avg_features,
        x="Cluster",
        y=["Recency", "Frequency", "Monetary"],
        barmode="group",
        title="Average Recency, Frequency, and Monetary Value per Segment",
    )

    pie_html = fig_pie.to_html(full_html=False, include_plotlyjs="cdn")
    bar_html = fig_bar.to_html(full_html=False, include_plotlyjs=False)

    def metric_card(label: str, value: str) -> str:
        return f"""
            <div class=\"card\">
                <div class=\"label\">{label}</div>
                <div class=\"value\">{value}</div>
            </div>
        """

    metrics = "".join(
        [
            metric_card("Number of Customers", str(len(cluster_data))),
            metric_card("Avg. Recency (Days)", f"{round(cluster_data['Recency'].mean(), 1)}"),
            metric_card("Avg. Frequency", f"{round(cluster_data['Frequency'].mean(), 1)}"),
            metric_card("Avg. Monetary Value ($)", f"${round(cluster_data['Monetary'].mean(), 2)}"),
        ]
    )

    cluster_options = "".join(
        f'<option value="{cluster}"{" selected" if cluster == selected_cluster else ""}>{cluster}</option>'
        for cluster in all_clusters
    )

    return f"""<!doctype html>
<html lang=\"en\">
<head>
    <meta charset=\"utf-8\" />
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
    <title>Customer Segmentation Dashboard</title>
    <style>
        :root {{
            color-scheme: light;
            --bg: #f6efe7;
            --panel: #ffffff;
            --text: #1d1d1d;
            --muted: #6b6258;
            --accent: #0f766e;
            --border: #e7ddd1;
            --shadow: 0 18px 50px rgba(39, 30, 22, 0.12);
        }}
        * {{ box-sizing: border-box; }}
        body {{
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            color: var(--text);
            background: radial-gradient(circle at top, #fff9f2 0, var(--bg) 45%, #eadfce 100%);
        }}
        .shell {{ max-width: 1180px; margin: 0 auto; padding: 40px 20px 56px; }}
        .hero {{
            background: linear-gradient(135deg, #123b35, #0f766e 58%, #1a9b8f);
            color: white;
            border-radius: 28px;
            padding: 30px;
            box-shadow: var(--shadow);
        }}
        .hero h1 {{ margin: 0 0 10px; font-size: clamp(2rem, 4vw, 3.25rem); }}
        .hero p {{ margin: 0; max-width: 760px; line-height: 1.6; color: rgba(255,255,255,.88); }}
        .panel {{ background: var(--panel); border: 1px solid var(--border); border-radius: 24px; box-shadow: var(--shadow); margin-top: 22px; padding: 22px; }}
        .controls {{ display: flex; gap: 14px; align-items: center; justify-content: space-between; flex-wrap: wrap; }}
        .controls label {{ font-weight: 700; color: var(--muted); }}
        select {{
            min-width: 260px;
            padding: 12px 14px;
            border-radius: 14px;
            border: 1px solid var(--border);
            background: #fff;
            font-size: 16px;
        }}
        .metrics {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-top: 18px; }}
        .card {{
            background: linear-gradient(180deg, #fff, #faf6f0);
            border: 1px solid var(--border);
            border-radius: 20px;
            padding: 18px;
        }}
        .label {{ font-size: .88rem; color: var(--muted); margin-bottom: 10px; }}
        .value {{ font-size: 1.6rem; font-weight: 800; color: var(--text); }}
        .section-title {{ margin: 0 0 14px; font-size: 1.2rem; }}
        .chart {{ overflow: hidden; border-radius: 20px; }}
        .footer {{ margin-top: 22px; color: var(--muted); font-size: .95rem; }}
        @media (max-width: 900px) {{ .metrics {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} }}
        @media (max-width: 640px) {{
            .shell {{ padding: 18px; }}
            .metrics {{ grid-template-columns: 1fr; }}
            select {{ width: 100%; min-width: 0; }}
        }}
    </style>
</head>
<body>
    <main class="shell">
        <section class="hero">
            <h1>Customer Segmentation Analysis Dashboard</h1>
            <p>Explore customer groups based on purchasing behavior. This Vercel-friendly version preserves the core segmentation view and renders the charts as a standard FastAPI app.</p>
        </section>

        <section class="panel">
            <form class="controls" method="get">
                <div>
                    <label for="cluster">Select a Customer Segment</label>
                </div>
                <div style="display:flex; gap:12px; flex-wrap:wrap;">
                    <select id="cluster" name="cluster">
                        {cluster_options}
                    </select>
                    <button type="submit" style="padding:12px 18px;border:none;border-radius:14px;background:var(--accent);color:white;font-weight:700;cursor:pointer;">View Segment</button>
                </div>
            </form>
            <div class="metrics">{metrics}</div>
            <p class="footer">Profile shown for segment <strong>{selected_cluster}</strong>.</p>
        </section>

        <section class="panel">
            <h2 class="section-title">Segment Distribution</h2>
            <div class="chart">{pie_html}</div>
        </section>

        <section class="panel">
            <h2 class="section-title">Feature Comparison Across Segments</h2>
            <div class="chart">{bar_html}</div>
        </section>
    </main>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def home(cluster: str | None = None) -> HTMLResponse:
    return HTMLResponse(build_dashboard_html(cluster))