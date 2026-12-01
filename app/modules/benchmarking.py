import streamlit as st
import pandas as pd
import plotly.express as px
import re

from utils.data_loader import (
    load_regression_comparison,
    load_classification_comparison,
    load_model_summary
)


# ============================================================
# HELPERS
# ============================================================

def extract_mean(value):
    value = str(value)

    match = re.search(r"[-+]?\d*\.?\d+", value)

    return float(match.group()) if match else float("nan")


def extract_std(value):
    value = str(value)

    match = re.search(r"±\s*([-+]?\d*\.?\d+)", value)

    return float(match.group(1)) if match else 0.0


def normalize_model_names(df):

    df = df.copy()

    if "Model" in df.columns:
        df["Model"] = (
            df["Model"]
            .str.replace("_", "-", regex=False)
        )

    return df


# ============================================================
# CHART STYLING
# ============================================================

def style_chart(fig, height=430):

    fig.update_layout(
        height=height,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        margin=dict(
            l=20,
            r=20,
            t=45,
            b=30
        ),

        legend=dict(
            orientation="h",
            y=-0.15,
            x=0.5,
            xanchor="center"
        ),

        xaxis=dict(
            showgrid=False
        ),

        yaxis=dict(
            gridcolor="rgba(255,255,255,0.08)"
        )
    )

    return fig


# ============================================================
# REGRESSION BENCHMARKING
# ============================================================

def regression_section(regression):

    st.markdown("## Regression Benchmarking")

    col1, col2 = st.columns(2)

    with col1:

        dataset = st.selectbox(
            "Dataset",
            regression["Dataset"].unique(),
            key="benchmark_reg_dataset"
        )

    with col2:

        metric = st.selectbox(
            "Metric",
            ["MAE", "RMSE", "R2"],
            key="benchmark_reg_metric"
        )

    filtered = regression[
        regression["Dataset"] == dataset
    ].copy()

    filtered["Model"] = (
        filtered["Model"]
        .str.replace("_", "-", regex=False)
    )

    filtered["Mean"] = filtered[metric].apply(extract_mean)
    filtered["Std"] = filtered[metric].apply(extract_std)

    fig = px.bar(
        filtered,
        x="Model",
        y="Mean",
        color="Split",

        error_y="Std",

        barmode="group",

        text_auto=".4f",

        color_discrete_map={
            "Random": "#6366f1",
            "Scaffold": "#f97316"
        },

        category_orders={
            "Model": [
                "XGBoost",
                "SMILES-LSTM",
                "GCN"
            ]
        },

        title=f"{metric} Comparison — {dataset}"
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# CLASSIFICATION BENCHMARKING
# ============================================================

def classification_section(classification):

    st.markdown("## Classification Benchmarking")

    col1, col2 = st.columns(2)

    with col1:

        dataset = st.selectbox(
            "Dataset",
            classification["Dataset"].unique(),
            key="benchmark_cls_dataset"
        )

    with col2:

        metric = st.selectbox(
            "Metric",
            ["AUROC", "AUPRC", "F1"],
            key="benchmark_cls_metric"
        )

    filtered = classification[
        classification["Dataset"] == dataset
    ].copy()

    filtered["Model"] = (
        filtered["Model"]
        .str.replace("_", "-", regex=False)
    )

    filtered["Mean"] = filtered[metric].apply(extract_mean)
    filtered["Std"] = filtered[metric].apply(extract_std)

    fig = px.bar(
        filtered,
        x="Model",
        y="Mean",
        color="Split",

        error_y="Std",

        barmode="group",

        text_auto=".4f",

        color_discrete_map={
            "Random": "#6366f1",
            "Scaffold": "#f97316"
        },

        category_orders={
            "Model": [
                "XGBoost",
                "SMILES-LSTM",
                "GCN"
            ]
        },

        title=f"{metric} Comparison — {dataset}"
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# DETAILED RESULTS
# ============================================================

def detailed_results(regression, classification):

    st.markdown("## Detailed Results")

    result_type = st.radio(
        "Result Category",
        ["Regression", "Classification"],
        horizontal=True,
        key="benchmark_results_type"
    )

    if result_type == "Regression":

        data = regression.copy()

    else:

        data = classification.copy()

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# MAIN PAGE
# ============================================================

def show_benchmarking():

    st.markdown("""
    <div class="hero">
        <div class="hero-title">Model Benchmarking</div>
    </div>
    """, unsafe_allow_html=True)

    regression = load_regression_comparison()
    classification = load_classification_comparison()
    model_summary = load_model_summary()

    # --------------------------------------------------------
    # KPI ROW
    # --------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Experiments",
            "72"
        )

    with col2:

        st.metric(
            "Models Evaluated",
            "3"
        )

    with col3:

        st.metric(
            "Random Seeds",
            "3"
        )

    with col4:

        st.metric(
            "Validation Strategies",
            "2"
        )

    st.divider()

    # --------------------------------------------------------
    # REGRESSION
    # --------------------------------------------------------

    regression_section(regression)

    st.divider()

    # --------------------------------------------------------
    # CLASSIFICATION
    # --------------------------------------------------------

    classification_section(classification)

    st.divider()

    # --------------------------------------------------------
    # TABLE
    # --------------------------------------------------------

    detailed_results(
        regression,
        classification
    )