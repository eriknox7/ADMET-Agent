import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import (
    load_exhaustive_results,
    load_adaptive_results
)


def show_candidate_explorer():

    st.title("Candidate Explorer")

    st.markdown(
        "Explore screened molecular candidates, predicted ADMET properties, "
        "screening outcomes, and candidate prioritization."
    )

    exhaustive = load_exhaustive_results()
    adaptive = load_adaptive_results()

    # ==============================
    # Dataset Overview
    # ==============================

    st.divider()
    st.subheader("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Candidates",
            f"{len(exhaustive):,}"
        )

    with col2:
        st.metric(
            "Exhaustive Results",
            f"{len(exhaustive):,}"
        )

    with col3:
        st.metric(
            "Adaptive Results",
            f"{len(adaptive):,}"
        )

    with col4:
        evaluated = (adaptive["status"] == "FULLY_EVALUATED").sum()

        st.metric(
            "Fully Evaluated",
            f"{evaluated:,}"
        )


    # ==============================
    # Adaptive Screening Status
    # ==============================

    st.divider()
    st.subheader("Adaptive Screening Status")

    status_counts = adaptive["status"].value_counts().reset_index()

    status_counts.columns = ["Status", "Candidates"]

    fig = px.pie(
        status_counts,
        names="Status",
        values="Candidates",
        hole=0.55,
        title="Distribution of Adaptive Screening Outcomes"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b0f19",
        plot_bgcolor="#111827",
        font=dict(color="#e5e7eb")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader("🔎 Candidate Filters")

    col1, col2, col3 = st.columns(3)

    with col1:
        search_smiles = st.text_input(
            "Search SMILES",
            placeholder="Enter molecule SMILES..."
        )

    with col2:
        status_options = ["All"] + sorted(adaptive["status"].unique().tolist())
        selected_status = st.selectbox(
            "Screening Status",
            status_options
        )

    with col3:
        stage_options = ["All"] + sorted(
            adaptive["rejection_stage"].dropna().unique().tolist()
        )
        selected_stage = st.selectbox(
            "Rejection Stage",
            stage_options
        )

    # Apply filters
    filtered = adaptive.copy()

    # SMILES search
    if search_smiles:
        filtered = filtered[
            filtered["smiles"].str.contains(
                search_smiles,
                case=False,
                na=False
            )
        ]

    # Status filter
    if selected_status != "All":
        filtered = filtered[
            filtered["status"] == selected_status
        ]

    # Rejection stage filter
    if selected_stage != "All":
        filtered = filtered[
            filtered["rejection_stage"] == selected_stage
        ]

    # Final score filter
    if filtered["final_score"].notna().any():

        min_score = float(filtered["final_score"].min())
        max_score = float(filtered["final_score"].max())

        score_range = st.slider(
            "Final Score Range",
            min_value=min_score,
            max_value=max_score,
            value=(min_score, max_score)
        )

        filtered = filtered[
            filtered["final_score"].between(
                score_range[0],
                score_range[1]
            )
        ]

    st.write(f"**{len(filtered):,} candidates found**")

    st.divider()
    st.subheader("📋 Filtered Candidates")

    display_columns = [
        "smiles",
        "status",
        "rejection_stage",
        "final_score",
        "prediction_calls"
    ]

    available_columns = [
        col for col in display_columns
        if col in filtered.columns
    ]

    st.dataframe(
        filtered[available_columns],
        use_container_width=True,
        hide_index=True
    )