import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_budget_analysis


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


def show_budget_analysis():

    st.title("Budget Analysis")

    st.markdown(
        "Analyze the trade-off between computational budget, "
        "screening efficiency, and candidate quality."
    )

    budget = load_budget_analysis()

    if budget.empty:
        st.warning("Budget analysis data is unavailable.")
        return

    # ==============================
    # Budget Analysis KPIs
    # ==============================

    st.divider()
    st.subheader("Key Performance Indicators")

    final_row = budget.iloc[-1]
    optimal_row = budget.loc[budget["budget"] == "60%"].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Maximum Budget Tested",
            f'{final_row["budget"]}'
        )

    with col2:
        st.metric(
            "Maximum Candidates Evaluated",
            f'{int(final_row["fully_evaluated"])}'
        )

    with col3:
        st.metric(
            "Top-10 Retention at 60%",
            f'{optimal_row["top10_retention_pct"]:.1f}%'
        )

    with col4:
        st.metric(
            "Prediction Calls at 60%",
            f'{int(optimal_row["calls_used"]):,}'
        )

        st.divider()

    st.subheader("Computational Budget vs Prediction Calls")

    fig = px.line(
        budget,
        x="budget",
        y="calls_used",
        markers=True,
        text="calls_used",
        title="Prediction Calls Across Different Computational Budgets"
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=10),
        textposition="top center"
    )

    fig.update_layout(
        xaxis_title="Computational Budget",
        yaxis_title="Prediction Calls"
    )

    fig = style_chart(fig, height=450)

    st.plotly_chart(fig, use_container_width=True)


        # ==============================
    # Budget Allocation Outcomes
    # ==============================

    st.divider()
    st.subheader("Screening Outcomes Across Budgets")

    fig = px.bar(
        budget,
        x="budget",
        y=["fully_evaluated", "rejected", "deferred"],
        barmode="group",
        title="Candidate Screening Outcomes at Different Budgets",
        labels={
            "budget": "Computational Budget",
            "value": "Number of Candidates",
            "variable": "Screening Outcome"
        },
        color_discrete_sequence=[
            "#6366f1",
            "#f97316",
            "#10b981"
        ]
    )

    fig.update_layout(
        xaxis_title="Computational Budget",
        yaxis_title="Number of Candidates"
    )

    fig = style_chart(fig, height=450)

    st.plotly_chart(fig, use_container_width=True)

        # ==============================
    # Top-K Retention vs Budget
    # ==============================

    st.divider()
    st.subheader("Screening Quality vs Computational Budget")

    fig = px.line(
        budget,
        x="budget",
        y=["top10_retention_pct", "top20_retention_pct"],
        markers=True,
        title="Top-K Candidate Retention Across Budgets",
        labels={
            "budget": "Computational Budget",
            "value": "Retention (%)",
            "variable": "Metric"
        },
        color_discrete_sequence=[
            "#10b981",
            "#6366f1"
        ]
    )

    fig.update_traces(line=dict(width=3), marker=dict(size=9))

    fig.update_layout(
        xaxis_title="Computational Budget",
        yaxis_title="Candidate Retention (%)",
        yaxis_range=[0, 105],
        legend_title="Retention Metric"
    )

    fig = style_chart(fig, height=450)

    st.plotly_chart(fig, use_container_width=True)

        # ==============================
    # Candidate Quality vs Budget
    # ==============================

    st.divider()
    st.subheader("Candidate Quality Across Budgets")

    fig = px.line(
        budget,
        x="budget",
        y=["best_score", "mean_score"],
        markers=True,
        title="Candidate Quality vs Computational Budget",
        labels={
            "budget": "Computational Budget",
            "value": "Candidate Score",
            "variable": "Quality Metric"
        },
        color_discrete_sequence=[
            "#f97316",
            "#6366f1"
        ]
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=9)
    )

    fig.update_layout(
        xaxis_title="Computational Budget",
        yaxis_title="Candidate Score",
        legend_title="Metric"
    )

    fig = style_chart(fig, height=450)

    st.plotly_chart(fig, use_container_width=True)

        # ==============================
    # Key Insights
    # ==============================

    st.divider()
    st.subheader("Key Insights")

    st.markdown(
        """
        <div style="background-color:#111827;padding:20px;border-radius:12px;
                    border-left:4px solid #6366f1;">

        <h4>💰 Budget Efficiency</h4>

        The adaptive screening process achieved its most effective
        performance within a limited computational budget, substantially
        reducing prediction calls compared to exhaustive screening.

        <br>

        <h4>🎯 Top Candidate Preservation</h4>

        A computational budget of 60% retained <b>100% of the Top-10</b>
        candidates and <b>75% of the Top-20</b> candidates.

        <br>

        <h4>📈 Diminishing Returns</h4>

        Increasing the computational budget beyond 60% did not produce
        additional improvements in screening outcomes or candidate retention.

        <br>

        <h4>⚡ Optimal Budget Region</h4>

        The experimental results suggest that allocating approximately
        <b>60% of the computational budget</b> provides an effective
        balance between screening quality and computational efficiency.

        </div>
        """,
        unsafe_allow_html=True
    )