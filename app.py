import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import plotly.graph_objects as go

from utils.dataset_loader import SatelliteDatasetLoader
from main import run_pipeline


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="ORBITGUARD | Satellite Cyber Defense",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================================
# THEME
# ==========================================================

BG = "#010711"
PANEL = "#0B1729"
BORDER = "#203A59"

BLUE = "#48A2E7"
GREEN = "#45C69A"
ORANGE = "#DF9660"
RED = "#C45D62"

WHITE = "#F2F6FC"
MUTED = "#899BB1"


# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
);

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #010711;
    color: #F2F6FC;
}

header[data-testid="stHeader"] {
    background: #010711;
}

section[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1650px;
    padding: 1.5rem 2rem 3rem 2rem;
}

h1, h2, h3, h4 {
    color: #F2F6FC !important;
}

p {
    color: #A6B5C9;
}

hr {
    border-color: #203A59;
}

div[data-testid="stMetric"] {
    background: #0B1729;
    border: 1px solid #203A59;
    border-radius: 12px;
    padding: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #899BB1;
}

div[data-testid="stMetricValue"] {
    color: #F2F6FC;
    font-size: 1.35rem !important;
    white-space: nowrap;
}

div[data-testid="stMetricLabel"] {
    font-size: 0.68rem !important;
    white-space: nowrap;
}

div[data-testid="stTabs"] button {
    color: #899BB1;
    font-size: 12px;
    font-weight: 700;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #48A2E7;
    border-bottom: 2px solid #48A2E7;
}

.stExpander {
    background: #0B1729;
    border: 1px solid #203A59;
    border-radius: 10px;
}

.report-card {
    background: #0B1729;
    border: 1px solid #203A59;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 15px;
}

.report-label {
    color: #48A2E7;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.report-description {
    color: #A6B5C9;
    font-size: 13px;
    line-height: 1.8;
}

.agent-card {
    background: #0B1729;
    border: 1px solid #203A59;
    border-radius: 12px;
    padding: 15px;
    min-height: 115px;
}

.agent-number {
    color: #48A2E7;
    font-size: 11px;
    font-weight: 800;
}

.agent-name {
    color: #F2F6FC;
    font-size: 13px;
    font-weight: 700;
    margin-top: 9px;
}

.agent-status {
    color: #45C69A;
    font-size: 10px;
    margin-top: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# LOAD DATASET
# ==========================================================

@st.cache_data
def load_satellite_data():

    loader = SatelliteDatasetLoader()

    return loader.load_channel("P-1")


@st.cache_data
def run_agent_pipeline():

    dataset = load_satellite_data()

    return run_pipeline(
        channel_id=dataset["channel_id"],
        spacecraft=dataset["spacecraft"],
        telemetry=dataset["test_values"],
        anomaly_sequences=dataset["anomaly_intervals"],
        anomaly_classes=dataset["anomaly_classes"]
    )


try:

    with st.spinner("Initializing ORBITGUARD..."):

        dataset = load_satellite_data()
        pipeline = run_agent_pipeline()

except Exception as error:

    st.error(f"System initialization failed: {error}")
    st.stop()


# ==========================================================
# PIPELINE RESULTS
# ==========================================================

evidence = pipeline["evidence_report"]
investigation = pipeline["investigation_report"]
risk = pipeline["risk_report"]
response = pipeline["response_report"]

telemetry_df = dataset["test_data"]
telemetry = dataset["test_values"]

anomaly_intervals = dataset["anomaly_intervals"]


# ==========================================================
# HEADER
# ==========================================================

components.html("""
<!DOCTYPE html>
<html>
<head>

<style>

* {
    box-sizing: border-box;
    font-family: Arial, sans-serif;
}

body {
    margin: 0;
    background: #010711;
}

.header {
    width: 100%;
    min-height: 100px;
    background: #091629;
    border: 1px solid #203A59;
    border-radius: 13px;

    display: flex;
    justify-content: space-between;
    align-items: center;

    padding: 20px 28px;
}

.logo {
    color: #F2F6FC;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 2px;
}

.logo span {
    color: #48A2E7;
}

.subtitle {
    color: #A6B5C9;
    font-size: 11px;
    letter-spacing: 2px;
    margin-top: 9px;
}

.right {
    text-align: right;
}

.status {
    color: #45C69A;
    font-size: 12px;
    font-weight: bold;
}

.dataset {
    color: #899BB1;
    font-size: 10px;
    margin-top: 9px;
}

@media(max-width:650px) {

    .header {
        flex-direction: column;
        align-items: flex-start;
        gap: 18px;
    }

    .right {
        text-align: left;
    }

}

</style>

</head>

<body>

<div class="header">

    <div>
        <div class="logo">
            ORBIT<span>GUARD</span>
        </div>

        <div class="subtitle">
            AUTONOMOUS MULTI-AGENT SATELLITE CYBER DEFENSE
        </div>
    </div>

    <div class="right">

        <div class="status">
            ● ANALYSIS SYSTEM READY
        </div>

        <div class="dataset">
            NASA SMAP / HISTORICAL TELEMETRY
        </div>

    </div>

</div>

</body>
</html>
""", height=125, scrolling=False)


# ==========================================================
# PAGE INTRODUCTION
# ==========================================================

st.markdown("### SATELLITE MISSION CONTROL")

st.caption(
    "Historical telemetry analysis · NASA SMAP benchmark · Offline environment"
)


# ==========================================================
# TOP METRICS
# ==========================================================

m1, m2, m3, m4, m5 = st.columns(5)

m1.metric("SPACECRAFT", "SMAP", "NASA mission")
m2.metric("CHANNEL", "P-1", "Selected")
m3.metric("POINTS", f"{len(telemetry):,}")
m4.metric("ANOMALIES", len(anomaly_intervals))
m5.metric("AGENTS", "04 / 04")


# ==========================================================
# ORBITAL MISSION OVERVIEW
# ==========================================================

st.markdown("### ORBITAL MISSION OVERVIEW")

left, right = st.columns([1.6, 1])


# ==========================================================
# INTERACTIVE ROTATING EARTH
# ==========================================================

with left:

    st.markdown(
        """
        <div style="
            background:#091629;
            border:1px solid #203A59;
            border-radius:12px 12px 0 0;
            padding:15px 20px;
            color:#48A2E7;
            font-size:11px;
            font-weight:700;
            letter-spacing:2px;
        ">
            3D EARTH / SMAP ORBITAL VISUALIZATION
        </div>
        """,
        unsafe_allow_html=True
    )

    components.html("""
    <!DOCTYPE html>
    <html>

    <head>

    <style>

    html, body {
        margin: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        background: #020B18;
        font-family: Arial, sans-serif;
    }

    #globe {
        width: 100%;
        height: 100%;
    }

    .info {
        position: absolute;
        top: 14px;
        left: 15px;
        z-index: 5;
        color: white;
        font-size: 11px;
        line-height: 1.7;
        background: rgba(3, 14, 30, 0.78);
        padding: 10px 13px;
        border: 1px solid #29496D;
        border-radius: 8px;
    }

    .legend {
        position: absolute;
        bottom: 12px;
        left: 15px;
        z-index: 5;
        color: #D5E4F4;
        font-size: 10px;
        background: rgba(3, 14, 30, 0.82);
        padding: 10px 13px;
        border-radius: 8px;
        line-height: 1.8;
    }

    .dot {
        color: #48A2E7;
    }

    </style>

    </head>

    <body>

    <div class="info">
        <b style="color:#48A2E7">
            NASA SMAP
        </b>
        <br>
        Near-polar orbit
        <br>
        685 km altitude
    </div>

    <div class="legend">
        <span class="dot">●</span> SMAP orbital path
        <br>
        <span style="color:#45C69A">●</span> Satellite marker
        <br>
        Drag to rotate · Scroll to zoom
    </div>

    <div id="globe"></div>

    <script src="https://unpkg.com/globe.gl"></script>

    <script>

    const earthTexture =
        "https://unpkg.com/three-globe/example/img/earth-blue-marble.jpg";

    const globe = Globe()(document.getElementById("globe"))

        .globeImageUrl(earthTexture)

        .backgroundColor("#020B18")

        .showAtmosphere(true)

        .atmosphereColor("#398ACD")

        .atmosphereAltitude(0.18)

        .width(window.innerWidth)

        .height(window.innerHeight)

        .enablePointerInteraction(true);

    // --------------------------------------------------
    // ILLUSTRATIVE NEAR-POLAR ORBIT
    // --------------------------------------------------

    const inclination = 98.12 * Math.PI / 180;

    const orbitPath = [];

    for (let i = 0; i <= 360; i++) {

        const u = i * Math.PI / 180;

        const x = Math.cos(u);

        const y = Math.sin(u) * Math.cos(inclination);

        const z = Math.sin(u) * Math.sin(inclination);

        const latitude = Math.asin(z) * 180 / Math.PI;

        const longitude = Math.atan2(y, x) * 180 / Math.PI;

        orbitPath.push({
            lat: latitude,
            lng: longitude
        });

    }

    globe
        .pathsData([{
            coords: orbitPath
        }])
        .pathPoints("coords")
        .pathPointLat(p => p.lat)
        .pathPointLng(p => p.lng)
        .pathColor(() => "#48A2E7")
        .pathStroke(1.5)
        .pathDashLength(0.04)
        .pathDashGap(0.015)
        .pathDashAnimateTime(12000);

    // --------------------------------------------------
    // SATELLITE MARKER
    // --------------------------------------------------

    globe
        .pointsData([{
            lat: 25,
            lng: 15,
            name: "SMAP"
        }])
        .pointLat("lat")
        .pointLng("lng")
        .pointColor(() => "#45C69A")
        .pointRadius(0.45)
        .pointAltitude(0.035)
        .pointLabel("name");

    // --------------------------------------------------
    // AUTOMATIC EARTH ROTATION
    // --------------------------------------------------

    globe.controls().autoRotate = true;

    globe.controls().autoRotateSpeed = 0.35;

    globe.controls().enableZoom = true;

    globe.controls().minDistance = 130;

    globe.controls().maxDistance = 350;

    globe.pointOfView({
        lat: 15,
        lng: 0,
        altitude: 2.1
    }, 0);

    // --------------------------------------------------
    // RESPONSIVE SIZE
    // --------------------------------------------------

    window.addEventListener("resize", () => {

        globe
            .width(window.innerWidth)
            .height(window.innerHeight);

    });

    </script>

    </body>
    </html>
    """, height=510, scrolling=False)

    st.caption(
        "Illustrative orbital visualization using published SMAP "
        "orbit characteristics. It is not live spacecraft tracking."
    )


# ==========================================================
# ==========================================================
# MISSION INFORMATION AND DEFENSE PIPELINE
# ==========================================================

with right:

    # Compact mission card: fixed-width labels and values prevent
    # Streamlit metrics from wrapping inside the narrower right column.
    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        * { box-sizing: border-box; font-family: Arial, sans-serif; }
        html, body { margin: 0; padding: 0; background: #010711; color: #F2F6FC; }
        .card {
            width: 100%; background: #0B1729; border: 1px solid #203A59;
            border-radius: 13px; padding: 17px 18px;
        }
        .eyebrow { color: #48A2E7; font-size: 10px; font-weight: 700; letter-spacing: 1.8px; }
        .mission { font-size: 23px; font-weight: 700; margin-top: 9px; }
        .subtitle { color: #899BB1; font-size: 10px; margin-top: 4px; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 16px; }
        .item { background: #091629; border: 1px solid #203A59; border-radius: 8px; padding: 9px 10px; min-width: 0; }
        .value { color: #F2F6FC; font-size: 16px; font-weight: 700; white-space: nowrap; }
        .label { color: #899BB1; font-size: 8px; letter-spacing: 1px; margin-top: 5px; white-space: nowrap; }
    </style>
    </head>
    <body>
        <div class="card">
            <div class="eyebrow">MISSION INFORMATION</div>
            <div class="mission">NASA SMAP</div>
            <div class="subtitle">Soil Moisture Active Passive</div>
            <div class="grid">
                <div class="item"><div class="value">685 km</div><div class="label">ORBIT ALTITUDE</div></div>
                <div class="item"><div class="value">98.12°</div><div class="label">INCLINATION</div></div>
                <div class="item"><div class="value">98.5 min</div><div class="label">ORBIT PERIOD</div></div>
                <div class="item"><div class="value">P-1</div><div class="label">TELEMETRY CHANNEL</div></div>
            </div>
        </div>
    </body>
    </html>
    """, height=218, scrolling=False)

    st.write("")

    # Five-stage timeline. Four software agents have completed their
    # work; Safety Validation is a separate pending approval gate.
    components.html("""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        * { box-sizing: border-box; font-family: Arial, sans-serif; }
        html, body { margin: 0; padding: 0; background: #010711; color: #F2F6FC; }
        .panel {
            width: 100%; background: #0B1729; border: 1px solid #203A59;
            border-radius: 13px; padding: 17px 16px 15px;
        }
        .heading { color: #48A2E7; font-size: 10px; font-weight: 700; letter-spacing: 1.55px; }
        .subheading { color: #899BB1; font-size: 10px; margin-top: 6px; margin-bottom: 13px; }
        .stage {
            display: grid; grid-template-columns: 29px minmax(0, 1fr) auto;
            align-items: center; gap: 8px; min-height: 49px;
            padding: 8px 9px; margin-top: 7px;
            background: #091629; border: 1px solid #203A59; border-radius: 8px;
        }
        .number { color: #48A2E7; font-size: 10px; font-weight: 800; }
        .name { color: #EAF2FC; font-size: 10px; font-weight: 700; line-height: 1.35; }
        .badge {
            font-size: 8px; font-weight: 700; letter-spacing: .5px;
            padding: 5px 7px; border-radius: 5px; white-space: nowrap;
        }
        .done { color: #45C69A; background: rgba(69,198,154,.10); border: 1px solid rgba(69,198,154,.28); }
        .pending { color: #DF9660; background: rgba(223,150,96,.10); border: 1px solid rgba(223,150,96,.32); }
        .gate-note {
            margin-top: 12px; padding: 10px 11px; border-left: 3px solid #DF9660;
            background: rgba(223,150,96,.07); color: #B8C5D5;
            font-size: 9px; line-height: 1.6; border-radius: 0 7px 7px 0;
        }
        .gate-note strong { color: #DF9660; }
    </style>
    </head>
    <body>
        <div class="panel">
            <div class="heading">MULTI-AGENT DEFENSE PIPELINE</div>
            <div class="subheading">Four operational agents · One safety approval gate</div>

            <div class="stage"><div class="number">01</div><div class="name">Evidence Collection</div><div class="badge done">✓ COMPLETE</div></div>
            <div class="stage"><div class="number">02</div><div class="name">Threat Investigation</div><div class="badge done">✓ COMPLETE</div></div>
            <div class="stage"><div class="number">03</div><div class="name">Risk Assessment</div><div class="badge done">✓ COMPLETE</div></div>
            <div class="stage"><div class="number">04</div><div class="name">Response Planning</div><div class="badge done">✓ COMPLETE</div></div>
            <div class="stage"><div class="number">05</div><div class="name">Safety Validation</div><div class="badge pending">● PENDING</div></div>

            <div class="gate-note"><strong>SAFETY GATE</strong><br>Recommended actions are awaiting safety checks and human approval. No action is executed automatically.</div>
        </div>
    </body>
    </html>
    """, height=425, scrolling=False)


# ==========================================================
# NAVIGATION
# ==========================================================

overview_tab, telemetry_tab, investigation_tab, risk_tab, response_tab = st.tabs([
    "OVERVIEW",
    "TELEMETRY ANALYSIS",
    "THREAT INVESTIGATION",
    "RISK ASSESSMENT",
    "RESPONSE PLANNING"
])


# ==========================================================
# OVERVIEW TAB
# ==========================================================

with overview_tab:

    st.markdown("### ORBITGUARD — SATELLITE TELEMETRY MONITORING")

    st.caption(
        "Historical P-1 telemetry with NASA benchmark anomaly intervals."
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=telemetry_df["timestep"],
        y=telemetry_df["value"],
        mode="lines",
        name="P-1 Telemetry",
        line=dict(color=BLUE, width=1.4)
    ))

    for index, (start, end) in enumerate(anomaly_intervals):

        fig.add_vrect(
            x0=start,
            x1=end,
            fillcolor=RED,
            opacity=0.20,
            line_width=0,
            annotation_text=f"Anomaly {index + 1}"
        )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        height=410,
        font=dict(color=WHITE),
        margin=dict(l=20, r=20, t=35, b=20),
        xaxis_title="Timestep",
        yaxis_title="Telemetry Value",
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### ANOMALY COMMAND LOG")

    anomaly_rows = []

    for item in investigation["investigation_results"]:

        anomaly_rows.append({
            "Sequence": item["sequence_number"],
            "Start": item["anomaly_interval"]["start"],
            "End": item["anomaly_interval"]["end"],
            "Investigation": item["investigation_outcome"],
            "Confirmed Attack": item["confirmed_cyberattack"]
        })

    st.dataframe(
        pd.DataFrame(anomaly_rows),
        use_container_width=True,
        hide_index=True
    )


# ==========================================================
# TELEMETRY ANALYSIS TAB
# ==========================================================

with telemetry_tab:

    st.markdown("### TELEMETRY CHANNEL ANALYSIS")

    a, b, c, d = st.columns(4)

    a.metric("OBSERVATIONS", f"{len(telemetry):,}")
    b.metric("MEAN", f"{np.mean(telemetry):.5f}")
    c.metric("MINIMUM", f"{np.min(telemetry):.5f}")
    d.metric("MAXIMUM", f"{np.max(telemetry):.5f}")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=telemetry_df["timestep"],
        y=telemetry_df["value"],
        mode="lines",
        name="P-1",
        line=dict(color=BLUE, width=1.4)
    ))

    for index, (start, end) in enumerate(anomaly_intervals):

        fig.add_vrect(
            x0=start,
            x1=end,
            fillcolor=RED,
            opacity=0.20,
            line_width=0,
            annotation_text=f"Anomaly {index + 1}"
        )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        height=470,
        font=dict(color=WHITE),
        xaxis_title="Timestep",
        yaxis_title="Telemetry Value"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### TELEMETRY DISTRIBUTION")

    histogram = go.Figure()

    histogram.add_trace(go.Histogram(
        x=telemetry,
        nbinsx=45,
        marker_color=BLUE
    ))

    histogram.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        height=330,
        font=dict(color=WHITE),
        xaxis_title="Telemetry Value",
        yaxis_title="Frequency"
    )

    st.plotly_chart(histogram, use_container_width=True)

    st.markdown("### RAW TELEMETRY RECORDS")

    st.dataframe(
        telemetry_df.head(200),
        use_container_width=True,
        hide_index=True
    )


# ==========================================================
# THREAT INVESTIGATION TAB
# ==========================================================

with investigation_tab:

    st.markdown("### EVIDENCE COLLECTION & INVESTIGATION")

    for ev, result_item in zip(
        evidence["evidence"],
        investigation["investigation_results"]
    ):

        with st.expander(
            f"ANOMALY SEQUENCE {ev['sequence_number']}",
            expanded=True
        ):

            st.markdown("#### INVESTIGATION SUMMARY")

            with st.container(border=True):

                summary_col1, summary_col2 = st.columns([0.06, 0.94])

                with summary_col1:
                    st.markdown("### ⚠️")

                with summary_col2:
                    st.caption("INVESTIGATION STATUS")
                    st.markdown("**Further Investigation Required**")
                    st.write(
                        "Unusual telemetry behaviour was identified. "
                        "Current evidence does not confirm a cyberattack."
                    )

            col1, col2, col3 = st.columns(3)

            col1.metric("START INDEX", ev["start_index"])
            col2.metric("END INDEX", ev["end_index"])
            col3.metric("DURATION", ev["duration"])

            st.markdown("#### BENCHMARK CLASSIFICATION")

            anomaly_class = ev["anomaly_class"]

            if anomaly_class == "contextual":

                st.info(
                    "Contextual anomaly: NASA's benchmark identifies "
                    "this telemetry interval as unusual in its "
                    "surrounding context."
                )

            elif anomaly_class == "point":

                st.info(
                    "Point anomaly: NASA's benchmark identifies "
                    "an unusual observation or interval."
                )

            else:

                st.info(
                    f"Benchmark classification: {anomaly_class}"
                )

            # BASELINE COMPARISON

            st.markdown("#### 01 — BASELINE COMPARISON")

            baseline_finding = next(
                (
                    item for item in result_item["findings"]
                    if item["observation"] == "Baseline comparison"
                ),
                None
            )

            if baseline_finding:

                c1, c2, c3 = st.columns(3)

                c1.metric(
                    "BASELINE MEAN",
                    f"{baseline_finding['baseline_mean']:.4f}"
                )

                c2.metric(
                    "ANOMALY MEAN",
                    f"{baseline_finding['anomaly_mean']:.4f}"
                )

                percentage = baseline_finding["deviation_percentage"]

                c3.metric(
                    "DEVIATION",
                    f"{percentage:.2f}%"
                    if percentage is not None else "N/A"
                )

                st.caption(
                    "The baseline mean represents nearby telemetry "
                    "outside the anomaly interval."
                )

            else:

                st.info(
                    "A baseline comparison could not be calculated."
                )

            # STATISTICAL ANALYSIS

            st.markdown("#### 02 — STATISTICAL ANALYSIS")

            statistical_finding = next(
                (
                    item for item in result_item["findings"]
                    if item["observation"] == "Statistical deviation"
                ),
                None
            )

            if statistical_finding:

                score = statistical_finding["z_score"]
                threshold = statistical_finding["threshold"]

                c1, c2 = st.columns(2)

                c1.metric("CALCULATED Z-SCORE", f"{score:.4f}")
                c2.metric("CONFIGURED THRESHOLD", f"{threshold:.1f}")

                st.progress(
                    min(max(score / threshold, 0.0), 1.0)
                )

                if score >= threshold:

                    st.warning(
                        "The interval average shows significant "
                        "statistical deviation from its baseline."
                    )

                else:

                    st.success(
                        "The interval average is below the configured "
                        "statistical deviation threshold."
                    )

                st.caption(
                    "This calculation compares the interval mean "
                    "with the surrounding baseline. It does not "
                    "evaluate every individual telemetry point."
                )

            else:

                st.info(
                    "A reliable Z-score could not be calculated."
                )

            # ADDITIONAL OBSERVATIONS

            st.markdown("#### 03 — ADDITIONAL OBSERVATIONS")

            other_findings = [
                item for item in result_item["findings"]
                if item["observation"] not in [
                    "Baseline comparison",
                    "Statistical deviation"
                ]
            ]

            for finding in other_findings:

                observation = finding["observation"]

                if observation == "Contextual anomaly":

                    st.info(
                        "The NASA benchmark classifies this interval "
                        "as a contextual anomaly."
                    )

                elif observation == "Point anomaly":

                    st.info(
                        "The NASA benchmark classifies this interval "
                        "as a point anomaly."
                    )

                elif observation == "LSTM reconstruction error":

                    st.write("LSTM reconstruction error information:")

                    st.metric(
                        "MEAN RECONSTRUCTION ERROR",
                        f"{finding['mean_error']:.5f}"
                    )

                else:

                    st.write(
                        finding.get("details", observation)
                    )

            # POSSIBLE CAUSES

            st.markdown("#### 04 — POSSIBLE CAUSES")

            for cause in result_item["possible_causes"]:

                st.write("•", cause)

            # INVESTIGATION CONCLUSION

            st.markdown("#### 05 — INVESTIGATION CONCLUSION")

            with st.container(border=True):

                st.markdown(
                    '<div class="report-label">AGENT CONCLUSION</div>',
                    unsafe_allow_html=True
                )

                st.warning(
                    "Further Investigation Required",
                    icon="⚠️"
                )

                st.write(
                    "The observed telemetry behaviour requires "
                    "additional examination. Statistical comparison "
                    "alone cannot establish the cause of the anomaly. "
                    "A cyberattack has not been confirmed."
                )

            st.markdown("**Additional evidence required:**")

            for requirement in result_item[
                "additional_evidence_required"
            ]:

                st.write("•", requirement)


# ==========================================================
# RISK ASSESSMENT TAB
# ==========================================================

with risk_tab:

    st.markdown("### RISK INTELLIGENCE CENTER")

    st.caption(
        "Risk scores are rule-based assessment values, "
        "not probabilities of cyberattack."
    )

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=[
            f"Sequence {item['sequence_number']}"
            for item in risk["risk_assessments"]
        ],
        y=[
            item["risk_score"]
            for item in risk["risk_assessments"]
        ],
        marker_color=BLUE
    ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        height=350,
        font=dict(color=WHITE),
        yaxis=dict(range=[0, 100]),
        xaxis_title="Anomaly Sequence",
        yaxis_title="Risk Score"
    )

    st.plotly_chart(fig, use_container_width=True)

    for item in risk["risk_assessments"]:

        with st.expander(
            f"RISK ASSESSMENT / SEQUENCE {item['sequence_number']}",
            expanded=True
        ):

            a, b, c = st.columns(3)

            a.metric("RISK SCORE", item["risk_score"])
            b.metric("RISK LEVEL", item["risk_level"])
            c.metric("PRIORITY", item["priority"])

            st.progress(item["risk_score"] / 100)

            st.markdown("#### Assessment reasons")

            for reason in item["assessment_reasons"]:

                st.write("•", reason)

            st.info(item["operational_attention"])


# ==========================================================
# RESPONSE PLANNING TAB
# ==========================================================

with response_tab:

    st.markdown("### DEFENSIVE RESPONSE COMMAND CENTER")

    st.warning(
        "All recommended actions require safety validation "
        "and human approval. No real satellite commands are executed."
    )

    for plan in response["response_plans"]:

        with st.expander(
            f"RESPONSE PLAN / SEQUENCE {plan['sequence_number']}",
            expanded=True
        ):

            a, b, c = st.columns(3)

            a.metric("RISK LEVEL", plan["risk_level"])

            b.metric(
                "SAFETY VALIDATION",
                plan["safety_validation_status"]
            )

            c.metric("EXECUTION", "NOT EXECUTED")

            for index, action in enumerate(
                plan["recommended_actions"],
                start=1
            ):

                st.markdown(
                    f"#### {index}. {action['action']}"
                )

                st.write("Reason:", action["reason"])
                st.write("Description:", action["description"])
                st.write("Expected outcome:", action["expected_outcome"])

                st.markdown("**Safety checks**")

                for check in action["safety_checks"]:

                    st.write("✓", check)


# ==========================================================
# BOTTOM MULTI-AGENT WORKFLOW
# ==========================================================

st.markdown("---")

st.markdown("### MULTI-AGENT WORKFLOW PROGRESS")

workflow_columns = st.columns(5)

workflow = [
    ("01", "Evidence Collection", "COMPLETED"),
    ("02", "Threat Investigation", "COMPLETED"),
    ("03", "Risk Assessment", "COMPLETED"),
    ("04", "Response Planning", "COMPLETED"),
    ("05", "Safety Validation", "PENDING")
]

for column, (number, name, status) in zip(
    workflow_columns,
    workflow
):

    with column:

        with st.container(border=True):

            st.markdown(
                f'<div class="agent-number">{number}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="agent-name">{name}</div>',
                unsafe_allow_html=True
            )

            if status == "COMPLETED":

                st.markdown(
                    '<div class="agent-status">✓ COMPLETED</div>',
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    '<div style="color:#DF9660;font-size:10px;">'
                    '● PENDING</div>',
                    unsafe_allow_html=True
                )


# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#899BB1;
        font-size:10px;
        letter-spacing:2px;
        line-height:2;
        padding:15px;
    ">
        ORBITGUARD
        <br>
        AUTONOMOUS MULTI-AGENT CYBER DEFENSE
        <br>
        NASA SMAP / P-1 / HISTORICAL TELEMETRY ANALYSIS
    </div>
    """,
    unsafe_allow_html=True
)