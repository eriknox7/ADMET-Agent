import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.data_loader import (
    load_master_results,
    load_model_summary,
    load_strategy_comparison,
    load_screening_outcomes,
    load_topk_retention,
    load_ranking_agreement,
    load_budget_analysis,
    get_dataset_overview
)


def show_analytics():

    st.title("📊 Analytics")

    st.markdown(
        "Cross-experiment analysis, performance trends, "
        "model comparisons, and research insights."
    )

    st.divider()

    # ==================================================
    # LOAD DATA
    # ==================================================

    master = load_master_results()
    model_summary = load_model_summary()

    strategy = load_strategy_comparison()
    outcomes = load_screening_outcomes()
    topk = load_topk_retention()
    ranking = load_ranking_agreement()
    budget = load_budget_analysis()

    # ==================================================
    # PROJECT OVERVIEW
    # ==================================================

    st.header("Project Overview")

    overview = get_dataset_overview()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Experiments",
            overview.get("total_experiments", 0)
        )

    with col2:
        st.metric(
            "Models",
            overview.get("models", 0)
        )

    with col3:
        st.metric(
            "Datasets",
            overview.get("datasets", 0)
        )

    with col4:
        st.metric(
            "Evaluation Seeds",
            overview.get("seeds", 0)
        )

    st.divider()

    # ==================================================
    # PHASE 1
    # ==================================================

    st.header("Phase 1 — Model Benchmarking")

    if not model_summary.empty:

        st.subheader("Model Performance Summary")

        st.dataframe(
            model_summary,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning("Model summary data unavailable.")

    # ==================================================
    # PHASE 2
    # ==================================================

    st.header("Phase 2 — Adaptive Screening")

    if not strategy.empty:

        st.subheader("Screening Strategy Comparison")

        st.dataframe(
            strategy,
            use_container_width=True,
            hide_index=True
        )

        # Prediction Calls Comparison
        fig_calls = px.bar(
            strategy,
            x="strategy",
            y="prediction_calls",
            color="strategy",
            title="Prediction Calls Across Screening Strategies",
            text="prediction_calls"
        )

        fig_calls.update_layout(
            showlegend=False,
            yaxis_title="Prediction Calls",
            xaxis_title="Screening Strategy"
        )

        st.plotly_chart(
            fig_calls,
            use_container_width=True
        )

        # Computational Savings
        fig_savings = px.bar(
            strategy,
            x="strategy",
            y="savings_percent",
            color="strategy",
            title="Computational Savings",
            text="savings_percent"
        )

        fig_savings.update_layout(
            showlegend=False,
            yaxis_title="Calls Saved (%)",
            xaxis_title="Screening Strategy"
        )

        st.plotly_chart(
            fig_savings,
            use_container_width=True
        )

    if not outcomes.empty:

        st.subheader("Screening Outcomes")

        st.dataframe(
            outcomes,
            use_container_width=True,
            hide_index=True
        )

    # ==================================================
    # TOP-K
    # ==================================================

    if not topk.empty:

        st.subheader("Candidate Retention")

        st.dataframe(
            topk,
            use_container_width=True,
            hide_index=True
        )

    # =========================
    # RANKING AGREEMENT
    # =========================

    st.markdown("## Ranking Agreement")

    ranking = load_ranking_agreement()

    if not ranking.empty:

        st.dataframe(
            ranking,
            use_container_width=True,
            hide_index=True
        )

        # Extract values safely
        metrics = ranking["metric"].tolist()
        values = ranking["value"].tolist()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Spearman Correlation",
                f"{float(values[0]):.4f}"
            )

        with col2:
            st.metric(
                "Kendall Correlation",
                f"{float(values[1]):.4f}"
            )

        with col3:
            st.metric(
                "Top-10 Overlap",
                f"{float(values[2]) * 100:.1f}%"
            )

    else:
        st.warning("Ranking agreement data unavailable.")

    # ==================================================
    # BUDGET ANALYSIS
    # ==================================================

    if not budget.empty:

        st.subheader("Computational Budget Analysis")

        st.dataframe(
            budget,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.caption(
        "Analytics aggregates experimental results from Phase 1 "
        "and Phase 2 of ADMET-Agent."
    )