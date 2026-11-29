import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_scaffold_degradation


def show_scaffold_analysis():

    # =========================================================
    # HEADER
    # =========================================================

    st.markdown("""
    <div class="hero">
        <div class="hero-title">Scaffold Analysis</div>
        <div class="hero-subtitle">
            Evaluating model generalization on structurally unseen
            molecular scaffolds compared with random validation.
        </div>
    </div>
    """, unsafe_allow_html=True)

    scaffold = load_scaffold_degradation()

    if scaffold.empty:
        st.error("Scaffold degradation data could not be loaded.")
        return

    # Normalize column names for internal handling
    scaffold.columns = scaffold.columns.str.strip()

    # =========================================================
    # DATA PREPARATION
    # =========================================================

    scaffold["model"] = scaffold["model"].str.replace(
        "_", "-", regex=False
    )

    scaffold = scaffold.dropna(subset=["dataset", "model"])
    datasets = sorted(scaffold["dataset"].unique())

    models = sorted(scaffold["model"].unique())

    # =========================================================
    # KPI ROW
    # =========================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Models Evaluated",
            len(models)
        )

    with col2:
        st.metric(
            "Datasets",
            len(datasets)
        )

    with col3:
        st.metric(
            "Regression Endpoints",
            "2"
        )

    with col4:
        st.metric(
            "Classification Metrics",
            "4"
        )

    st.divider()

    # =========================================================
    # FILTERS
    # =========================================================

    st.markdown("## Explore Generalization")

    col1, col2 = st.columns(2)

    with col1:

        selected_dataset = st.selectbox(
            "Dataset",
            datasets,
            key="scaffold_dataset"
        )

    with col2:

        selected_metric = st.selectbox(
            "Metric",
            [
                "MAE",
                "RMSE",
                "R²",
                "AUROC",
                "AUPRC",
                "F1"
            ],
            key="scaffold_metric"
        )

    filtered = scaffold[
        scaffold["dataset"] == selected_dataset
    ].copy()

    # =========================================================
    # METRIC CONFIGURATION
    # =========================================================

    metric_config = {

        "MAE": {
            "random": "random_MAE",
            "scaffold": "scaffold_MAE",
            "change": "MAE_increase_percent",
            "change_label": "MAE Increase (%)",
            "higher_better": False
        },

        "RMSE": {
            "random": "random_RMSE",
            "scaffold": "scaffold_RMSE",
            "change": "RMSE_increase_percent",
            "change_label": "RMSE Increase (%)",
            "higher_better": False
        },

        "R²": {
            "random": "random_R2",
            "scaffold": "scaffold_R2",
            "change": "R2_change",
            "change_label": "R² Change",
            "higher_better": True
        },

        "AUROC": {
            "random": "random_AUROC",
            "scaffold": "scaffold_AUROC",
            "change": "AUROC_change",
            "change_label": "AUROC Change",
            "higher_better": True
        },

        "AUPRC": {
            "random": "random_AUPRC",
            "scaffold": "scaffold_AUPRC",
            "change": "AUPRC_change",
            "change_label": "AUPRC Change",
            "higher_better": True
        },

        "F1": {
            "random": "random_F1",
            "scaffold": "scaffold_F1",
            "change": "F1_change",
            "change_label": "F1 Change",
            "higher_better": True
        }
    }

    config = metric_config[selected_metric]

    # =========================================================
    # RANDOM VS SCAFFOLD COMPARISON
    # =========================================================

    st.markdown("## Random vs Scaffold Performance")

    comparison = filtered[
        ["model", config["random"], config["scaffold"]]
    ].copy()

    comparison = comparison.rename(
        columns={
            "model": "Model",
            config["random"]: "Random",
            config["scaffold"]: "Scaffold"
        }
    )

    comparison_long = comparison.melt(
        id_vars="Model",
        value_vars=["Random", "Scaffold"],
        var_name="Split",
        value_name="Performance"
    )

    fig = px.bar(
        comparison_long,
        x="Model",
        y="Performance",
        color="Split",
        barmode="group",
        text_auto=".4f",
        color_discrete_map={
            "Random": "#6366f1",
            "Scaffold": "#f97316"
        },
        title=f"{selected_metric}: Random vs Scaffold — {selected_dataset}"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=430,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=40
        ),
        xaxis=dict(
            showgrid=False
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.08)"
        ),
        legend=dict(
            orientation="h",
            y=-0.15,
            x=0.5,
            xanchor="center"
        )
    )

    fig.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # =========================================================
    # PERFORMANCE CHANGE
    # =========================================================

    st.markdown("## Generalization Gap")

    change_data = filtered[
        ["model", config["change"]]
    ].copy()

    change_data = change_data.rename(
        columns={
            "model": "Model",
            config["change"]: "Change"
        }
    )

    fig2 = px.bar(
        change_data,
        x="Model",
        y="Change",
        color="Model",
        text_auto=".3f",
        title=config["change_label"]
    )

    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=350,
        showlegend=False,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=40
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.08)"
        )
    )

    fig2.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # =========================================================
    # RESULTS TABLE
    # =========================================================

    st.markdown("## Detailed Results")

    display_columns = [
        "model",
        config["random"],
        config["scaffold"],
        config["change"]
    ]

    table = filtered[display_columns].copy()

    table = table.rename(
        columns={
            "model": "Model",
            config["random"]: f"Random {selected_metric}",
            config["scaffold"]: f"Scaffold {selected_metric}",
            config["change"]: config["change_label"]
        }
    )

    st.dataframe(
        table,
        use_container_width=True,
        hide_index=True
    )

    # =========================================================
    # AUTOMATED INSIGHT
    # =========================================================

    st.markdown("## Research Insight")

    metric_values = filtered[config["change"]].dropna()

    if metric_values.empty:

        st.warning(
            f"No valid values available for {config['change_label']} "
            f"on {selected_dataset}. Unable to generate insight."
        )

    else:

        valid_data = filtered.loc[metric_values.index].copy()

        if selected_metric in ["MAE", "RMSE"]:

            best_idx = metric_values.idxmin()
            worst_idx = metric_values.idxmax()

            best_model = valid_data.loc[best_idx, "model"]
            worst_model = valid_data.loc[worst_idx, "model"]

            best_value = metric_values.loc[best_idx]
            worst_value = metric_values.loc[worst_idx]

            st.info(
                f"**{best_model}** experienced the smallest "
                f"{config['change_label']} ({best_value:.2f}), "
                f"while **{worst_model}** experienced the largest "
                f"increase ({worst_value:.2f}) on {selected_dataset}."
            )

        else:

            best_idx = metric_values.idxmax()
            worst_idx = metric_values.idxmin()

            best_model = valid_data.loc[best_idx, "model"]
            worst_model = valid_data.loc[worst_idx, "model"]

            best_value = metric_values.loc[best_idx]
            worst_value = metric_values.loc[worst_idx]

            st.info(
                f"**{best_model}** showed the strongest "
                f"{config['change_label']} ({best_value:.4f}), "
                f"while **{worst_model}** showed the weakest "
                f"change ({worst_value:.4f}) on {selected_dataset}."
            )