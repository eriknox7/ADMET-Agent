
import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from modules.benchmarking import show_benchmarking
from modules.scaffold_analysis import show_scaffold_analysis
from modules.screening import show_screening
from modules.budget_analysis import show_budget_analysis
from modules.candidate_explorer import show_candidate_explorer
from modules.live_prediction import show_live_prediction
from modules.analytics import show_analytics

# ============================================================
# CONFIGURATION
# ============================================================

APP_DIR = Path(__file__).resolve().parent
PROJECT_DIR = APP_DIR.parent

sys.path.insert(0, str(APP_DIR))

from utils.data_loader import (
    load_master_results,
    load_regression_comparison,
    load_classification_comparison,
    load_strategy_comparison,
    load_budget_analysis,
    load_scaffold_degradation,
    get_dataset_overview
)

st.set_page_config(
    page_title="ADMET-Agent | Research Dashboard",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS — ADMET-AGENT DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

/* =========================
   GLOBAL
========================= */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 0%, rgba(14, 165, 233, 0.06), transparent 30%),
        #080d18;
    color: #e5eaf2;
}

[data-testid="stAppViewContainer"] {
    background-color: #080d18;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* =========================
   TYPOGRAPHY
========================= */

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}

h1 {
    letter-spacing: -1.5px;
}

p {
    color: #a3b3c7;
    line-height: 1.7;
}

[data-testid="stMarkdownContainer"] {
    color: #cbd5e1;
}

/* =========================
   SIDEBAR
========================= */

[data-testid="stSidebar"] {
    background: #0c1422;
    border-right: 1px solid #1b2a3d;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

[data-testid="stSidebar"] * {
    color: #dce5f1;
}

[data-testid="stSidebar"] hr {
    border-color: #243449;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 5px 0;
}

/* =========================
   HERO
========================= */

.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(circle at 85% 15%, rgba(34, 211, 238, 0.13), transparent 35%),
        linear-gradient(135deg, #101a2c, #101d35 65%, #11253b);
    border: 1px solid #243a52;
    border-radius: 22px;
    padding: 38px 42px;
    margin-bottom: 28px;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.18);
}

.hero::after {
    content: "";
    position: absolute;
    right: -80px;
    top: -100px;
    width: 300px;
    height: 300px;
    border-radius: 50%;
    background: rgba(34, 211, 238, 0.04);
    border: 1px solid rgba(34, 211, 238, 0.08);
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 42px;
    font-weight: 700;
    letter-spacing: -1.5px;
    color: #f8fafc;
    margin-bottom: 12px;
}

.hero-subtitle {
    max-width: 850px;
    color: #a8bdd2;
    font-size: 15px;
    line-height: 1.8;
}

/* =========================
   METRIC CARDS
========================= */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #111c2d, #0e1725);
    border: 1px solid #22334a;
    border-radius: 16px;
    padding: 20px 22px;
    transition: all 0.2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #287c91;
    transform: translateY(-2px);
}

[data-testid="stMetricLabel"] {
    color: #91a5bd !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #f1f5f9 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 32px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricDelta"] {
    font-size: 12px !important;
}

/* =========================
   SELECTBOXES / INPUTS
========================= */

div[data-baseweb="select"] > div {
    background-color: #111c2d;
    border-color: #26384f;
    border-radius: 10px;
}

[data-testid="stTextInput"] input {
    background: #111c2d;
    border: 1px solid #26384f;
    border-radius: 10px;
    color: #f1f5f9;
}

[data-testid="stTextArea"] textarea {
    background: #111c2d;
    border: 1px solid #26384f;
    border-radius: 10px;
    color: #f1f5f9;
}

/* =========================
   BUTTONS
========================= */

.stButton button {
    background: linear-gradient(135deg, #0891b2, #0e7490);
    color: white;
    border: 1px solid #155e75;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton button:hover {
    background: linear-gradient(135deg, #06b6d4, #0891b2);
    border-color: #22d3ee;
    color: white;
}

/* =========================
   CONTAINERS
========================= */

.info-box {
    background: linear-gradient(145deg, #111c2d, #0d1624);
    border: 1px solid #22334a;
    border-radius: 16px;
    padding: 22px;
    height: 100%;
}

.section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: #f1f5f9;
    margin-top: 28px;
    margin-bottom: 16px;
}

hr {
    border-color: #22334a;
}

/* =========================
   CHARTS
========================= */

[data-testid="stPlotlyChart"] {
    background: #0e1725;
    border: 1px solid #1f3045;
    border-radius: 16px;
    padding: 8px;
}

/* =========================
   STATUS
========================= */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* =========================
   HIDE STREAMLIT BRANDING
========================= */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 12px 0 24px 0;">
        <div style="font-size: 30px;">🧬</div>
        <div style="font-size: 22px; font-weight: 800; color: #f8fafc;">
            ADMET-Agent
        </div>
        <div style="font-size: 12px; color: #64748b;">
            Molecular Intelligence Platform
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Model Benchmarking",
            "Scaffold Analysis",
            "Screening Strategies",
            "Budget Analysis",
            "Candidate Explorer",
            "Live Prediction",
            "Analytics"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("""
    **PROJECT STATUS**

    🟢 Phase 1 — Benchmarking

    🟢 Phase 2 — Agentic Screening

    🟡 Live Inference — Development
    """)

    st.divider()

    st.caption("ADMET-Agent | Research Prototype")
    st.caption("Machine Learning × Molecular Screening")

# ============================================================
# DATA
# ============================================================

master = load_master_results()
regression = load_regression_comparison()
classification = load_classification_comparison()
strategies = load_strategy_comparison()
budget = load_budget_analysis()
scaffold = load_scaffold_degradation()

overview = get_dataset_overview()

# ============================================================
# OVERVIEW PAGE
# ============================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">ADMET-Agent</div>
        <div class="hero-subtitle">
            An agentic molecular screening framework integrating machine learning
            based ADMET prediction, sequential filtering, and computationally
            efficient candidate prioritization.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # KPI ROW

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Experiments",
            overview.get("total_experiments", 0),
            help="Total individual model-seed experiments"
        )

    with col2:
        st.metric(
            "Datasets",
            overview.get("datasets", 0)
        )

    with col3:
        st.metric(
            "Models",
            overview.get("models", 0)
        )

    with col4:
        st.metric(
            "Random / Scaffold",
            overview.get("splits", 0)
        )

    st.markdown("### Research Overview")

    col1, col2 = st.columns([1.15, 1])

    # --------------------------------------------------------
    # Regression performance
    # --------------------------------------------------------

    with col1:

        st.markdown("#### Regression Benchmark")

        if not regression.empty:

            metric_options = [
                c for c in ["MAE", "RMSE", "R2"]
                if c in regression.columns
            ]

            selected_metric = st.selectbox(
                "Metric",
                metric_options,
                key="overview_regression_metric"
            )

            selected_dataset = st.selectbox(
                "Dataset",
                sorted(regression["Dataset"].unique()),
                key="overview_regression_dataset"
            )

            import re

            filtered_regression = regression[
                regression["Dataset"] == selected_dataset
            ].copy()

            # Extract mean and standard deviation, ignoring emojis
            def extract_mean(value):
                value = str(value)
                match = re.search(r"[-+]?\d*\.?\d+", value)
                return float(match.group()) if match else float("nan")

            def extract_std(value):
                value = str(value)
                match = re.search(r"±\s*([-+]?\d*\.?\d+)", value)
                return float(match.group(1)) if match else 0.0

            filtered_regression["Mean"] = filtered_regression[selected_metric].apply(extract_mean)
            filtered_regression["Std"] = filtered_regression[selected_metric].apply(extract_std)

            filtered_regression["Model"] = (
                filtered_regression["Model"]
                .str.replace("_", "-", regex=False)
            )

            fig = px.bar(
                filtered_regression,
                x="Model",
                y="Mean",
                color="Split",
                barmode="group",
                text_auto=".3f",
                error_y="Std",
                color_discrete_map={
                    "Random": "#6366f1",
                    "Scaffold": "#f97316"
                },
                template="plotly_dark",
                category_orders={
                    "Model": ["XGBoost", "SMILES-LSTM", "GCN"],
                    "Split": ["Random", "Scaffold"]
                }
            )

            fig.update_layout(
                height=430,
                paper_bgcolor="#0e1725",
                plot_bgcolor="#0e1725",
                margin=dict(l=45, r=25, t=35, b=70),

                font=dict(
                    family="Inter",
                    color="#cbd5e1",
                    size=13
                ),

                legend=dict(
                    title="Split Strategy",
                    orientation="h",
                    y=-0.25,
                    x=0.5,
                    xanchor="center"
                ),

                xaxis=dict(
                    title="Model",
                    tickangle=0,
                    gridcolor="#243449"
                ),

                yaxis=dict(
                    title=selected_metric,
                    gridcolor="#243449"
                ),

                bargap=0.25,
                bargroupgap=0.08
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(size=11),
                marker_line_width=0
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("Regression data unavailable.")

    # --------------------------------------------------------
    # Classification performance
    # --------------------------------------------------------

    with col2:

        st.markdown("#### Classification Benchmark")

        if not classification.empty:

            metric_options = [
                c for c in ["AUROC", "AUPRC", "F1"]
                if c in classification.columns
            ]

            selected_classification_metric = st.selectbox(
                "Metric",
                metric_options,
                key="overview_classification_metric"
            )

            selected_classification_dataset = st.selectbox(
                "Dataset",
                sorted(classification["Dataset"].unique()),
                key="overview_classification_dataset"
            )

            filtered_classification = classification[
                classification["Dataset"] == selected_classification_dataset
            ].copy()

            filtered_classification["Model"] = (
                filtered_classification["Model"]
                .str.replace("_", "-", regex=False)
            )

            filtered_classification["Mean"] = (
                filtered_classification[selected_classification_metric]
                .apply(extract_mean)
            )

            filtered_classification["Std"] = (
                filtered_classification[selected_classification_metric]
                .apply(extract_std)
            )

            fig = px.bar(
                filtered_classification,
                x="Model",
                y="Mean",
                color="Split",
                barmode="group",
                text_auto=".3f",
                error_y="Std",
                color_discrete_map={
                    "Random": "#6366f1",
                    "Scaffold": "#f97316"
                },
                template="plotly_dark",
                category_orders={
                    "Model": ["XGBoost", "SMILES-LSTM", "GCN"],
                    "Split": ["Random", "Scaffold"]
                }
            )

            fig.update_layout(
                height=430,
                paper_bgcolor="#0e1725",
                plot_bgcolor="#0e1725",
                margin=dict(l=45, r=25, t=35, b=70),

                font=dict(
                    family="Inter",
                    color="#cbd5e1",
                    size=13
                ),

                legend=dict(
                    title="Split Strategy",
                    orientation="h",
                    y=-0.25,
                    x=0.5,
                    xanchor="center"
                ),

                xaxis=dict(
                    title="Model",
                    tickangle=0,
                    gridcolor="#243449"
                ),

                yaxis=dict(
                    title=selected_classification_metric,
                    gridcolor="#243449"
                ),

                bargap=0.25,
                bargroupgap=0.08
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(size=11),
                marker_line_width=0
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.warning("Classification data unavailable.")

    # ========================================================
    # SCREENING RESULTS
    # ========================================================

    st.markdown("### Agentic Screening Performance")

    if not strategies.empty:

        col1, col2, col3, col4 = st.columns(4)

        adaptive_row = strategies[
            strategies["strategy"].str.lower().str.contains("adaptive")
        ]

        if not adaptive_row.empty:

            adaptive_row = adaptive_row.iloc[0]

            with col1:
                st.metric(
                    "Prediction Calls",
                    f"{int(adaptive_row['prediction_calls']):,}"
                )

            with col2:
                st.metric(
                    "Calls Saved",
                    f"{int(adaptive_row['calls_saved']):,}"
                )

            with col3:
                st.metric(
                    "Computational Savings",
                    f"{adaptive_row['savings_percent']:.2f}%"
                )

            with col4:
                st.metric(
                    "Fully Evaluated",
                    f"{int(adaptive_row['fully_evaluated']):,}"
                )

        st.markdown("#### Strategy Comparison")

        fig = px.bar(
            strategies,
            x="strategy",
            y="prediction_calls",
            color="strategy",
            text="prediction_calls",
            template="plotly_dark"
        )

        fig.update_layout(
            height=350,
            paper_bgcolor="#0b1120",
            plot_bgcolor="#0b1120",
            showlegend=False,
            xaxis_title="Screening Strategy",
            yaxis_title="Prediction Calls"
        )

        st.plotly_chart(fig, use_container_width=True)

    # ========================================================
    # BUDGET ANALYSIS
    # ========================================================

    st.markdown("### Computational Budget")

    if not budget.empty:

        col1, col2 = st.columns(2)

        with col1:

            fig = px.line(
                budget,
                x="budget",
                y="top10_retention_pct",
                markers=True,
                template="plotly_dark",
                title="Top-10 Candidate Retention"
            )

            fig.update_layout(
                paper_bgcolor="#0b1120",
                plot_bgcolor="#0b1120",
                height=350
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:

            fig = px.line(
                budget,
                x="budget",
                y="calls_used",
                markers=True,
                template="plotly_dark",
                title="Prediction Calls Used"
            )

            fig.update_layout(
                paper_bgcolor="#0b1120",
                plot_bgcolor="#0b1120",
                height=350
            )

            st.plotly_chart(fig, use_container_width=True)

    # ========================================================
    # PROJECT METHODOLOGY
    # ========================================================

    st.markdown("### Framework")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-box">
            <h4>🔬 Phase 1</h4>
            <p>
                Benchmarking XGBoost, SMILES LSTM, and Molecular GCN
                across regression and classification ADMET endpoints.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-box">
            <h4>🤖 Phase 2</h4>
            <p>
                Evaluating sequential screening strategies to reduce
                prediction calls while preserving candidate quality.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-box">
            <h4>🧪 Live Laboratory</h4>
            <p>
                Interactive molecular prediction and candidate screening
                using trained models.
            </p>
        </div>
        """, unsafe_allow_html=True)

elif page == "Model Benchmarking":
    show_benchmarking()

elif page == "Scaffold Analysis":
    show_scaffold_analysis()

elif page == "Screening Strategies":
    show_screening()

elif page == "Budget Analysis":
    show_budget_analysis()

elif page == "Candidate Explorer":
    show_candidate_explorer()

elif page == "Live Prediction":
    show_live_prediction()

elif page == "Analytics":
    show_analytics()

# ============================================================
# PLACEHOLDER PAGES
# ============================================================

else:

    st.markdown(f"# {page}")

    st.info(
        f"The **{page}** module is under development. "
        "It will be implemented as a dedicated interactive page."
    )

    st.markdown("""
    This dashboard module will include:

    - Interactive data exploration
    - Scientific visualizations
    - Filtering and comparisons
    - Downloadable results
    """)

