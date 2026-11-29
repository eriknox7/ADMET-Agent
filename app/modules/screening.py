import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import (
    load_strategy_comparison,
    load_screening_outcomes,
    load_rejection_breakdown,
    load_topk_retention,
    load_ranking_agreement
)

def style_chart(fig, height=420):
    fig.update_layout(
        height=height,
        template="plotly_dark",
        paper_bgcolor="#0b0f19",
        plot_bgcolor="#111827",
        font=dict(color="#e5e7eb"),
        margin=dict(l=20, r=20, t=60, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.25,
            xanchor="center",
            x=0.5
        )
    )

    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(
        gridcolor="rgba(255,255,255,0.08)",
        zerolinecolor="rgba(255,255,255,0.15)"
    )

    return fig

def format_number(value):
    return f"{value:,.0f}" if pd.notna(value) else "N/A"

def show_screening():

    st.title("Screening Strategies")

    st.markdown(
        "Comparative analysis of exhaustive screening, rule-based filtering, "
        "and adaptive sequential screening."
    )

    strategies = load_strategy_comparison()
    outcomes = load_screening_outcomes()
    rejection = load_rejection_breakdown()
    topk = load_topk_retention()
    ranking = load_ranking_agreement()

    st.divider()

    st.subheader("Strategy Overview")

    if not strategies.empty:

        cols = st.columns(len(strategies))

        for i, (_, row) in enumerate(strategies.iterrows()):

            with cols[i]:

                st.metric(
                    label=row["strategy"],
                    value=f'{row["prediction_calls"]:,}'
                )

                st.caption("Prediction Calls")

        st.subheader("Computational Savings")

    savings = strategies.copy()

    baseline = savings.loc[
        savings["strategy"].str.lower() == "exhaustive",
        "prediction_calls"
    ].iloc[0]

    savings["Calls Saved"] = baseline - savings["prediction_calls"]

    savings["Savings (%)"] = (
        savings["Calls Saved"] / baseline * 100
    )

    fig = px.bar(
        savings,
        x="strategy",
        y="Savings (%)",
        text="Savings (%)",
        color="strategy",
        title="Prediction Calls Saved Compared with Exhaustive Screening",
        color_discrete_map={
            "Exhaustive": "#6366f1",
            "Rule-Based": "#f97316",
            "Adaptive": "#10b981"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    fig = style_chart(fig, height=400)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Screening Outcomes")

    outcomes_display = outcomes.copy()

    fig = px.bar(
        outcomes_display,
        x="strategy",
        y=["fully_evaluated", "rejected", "deferred"],
        barmode="group",
        title="Candidate Outcomes by Strategy",
        labels={
            "value": "Number of Candidates",
            "variable": "Outcome",
            "strategy": "Strategy"
        },
        color_discrete_map={
            "fully_evaluated": "#10b981",
            "rejected": "#ef4444",
            "deferred": "#f59e0b"
        }
    )

    fig = style_chart(fig, height=420)

    st.plotly_chart(fig, use_container_width=True)


    st.divider()

    st.subheader("Why Were Candidates Rejected?")

    rejection_display = rejection.copy()

    fig = px.bar(
        rejection_display,
        x="rejection_stage",
        y="count",
        color="rejection_stage",
        text="count",
        title="Candidate Rejections by Screening Stage",
        hover_data=["percentage_of_all_candidates"],
        color_discrete_sequence=[
            "#6366f1",
            "#f97316",
            "#10b981",
            "#ec4899"
        ]
    )

    fig.update_traces(
        textposition="outside"
    )

    fig = style_chart(fig, height=400)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Top-K Candidate Retention")

    topk_display = topk.copy()

    fig = px.bar(
        topk_display,
        x="k",
        y="retention_percent",
        color="k",
        text="retention_percent",
        title="Top-K Candidates Retained After Adaptive Screening",
        hover_data=["retained", "total"],
        color_discrete_sequence=["#10b981"]
    )

    fig.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside"
    )

    fig.update_layout(
        xaxis_title="Top-K Candidates",
        yaxis_title="Retention (%)"
    )

    fig = style_chart(fig, height=400)

    st.plotly_chart(fig, use_container_width=True)

        # ==============================
    # Ranking Agreement
    # ==============================

    st.divider()
    st.subheader("Ranking Agreement")

    if not ranking.empty:

        st.markdown(
            "Evaluating how closely the adaptive screening strategy preserves "
            "the ranking of candidates compared to exhaustive screening."
        )

        cols = st.columns(len(ranking))

        for i, (_, row) in enumerate(ranking.iterrows()):

            with cols[i]:
                st.metric(
                    label=row.iloc[0],
                    value=f"{row.iloc[1]:.4f}"
                )
    # ==============================
    # Key Findings
    # ==============================

    st.divider()
    st.subheader("Key Findings")

    st.markdown(
        """
        <div style="background-color:#111827;padding:20px;border-radius:12px;
                    border-left:4px solid #6366f1;">

        <h4>⚡ Adaptive Screening Efficiency</h4>

        Adaptive screening evaluated only a subset of candidates while
        maintaining strong ranking quality, significantly reducing the
        computational cost compared to exhaustive screening.

        <br>

        <h4>🎯 Computational Savings</h4>

        Adaptive screening reduced prediction calls by approximately
        <b>42.93%</b> compared to exhaustive screening.

        <br>

        <h4>🔬 Screening Effectiveness</h4>

        The adaptive strategy successfully retained <b>100% of the Top-10</b>
        candidates and <b>75% of the Top-20</b> candidates from exhaustive
        screening.

        <br>

        <h4>📊 Ranking Consistency</h4>

        The evaluated candidates demonstrated perfect ranking agreement
        with exhaustive screening across the measured correlation metrics.

        </div>
        """,
        unsafe_allow_html=True
    )