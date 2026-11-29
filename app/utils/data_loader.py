from pathlib import Path
import pandas as pd
import json

# =========================
# PROJECT PATHS
# =========================

APP_DIR = Path(__file__).resolve().parent.parent
PROJECT_DIR = APP_DIR.parent

DATA_DIR = APP_DIR / "data"

PHASE1_DIR = DATA_DIR / "phase1"
PHASE2_DIR = DATA_DIR / "phase2"


# =========================
# GENERIC DATA LOADER
# =========================

def load_csv(path):
    """Safely load a CSV file."""

    if path.exists():
        try:
            return pd.read_csv(path)
        except Exception as e:
            print(f"Error loading {path}: {e}")

    return pd.DataFrame()


# =========================
# PHASE 1: MODEL BENCHMARKING
# =========================

def load_master_results():
    return load_csv(
        PHASE1_DIR / "master_results.csv"
    )


def load_model_summary():
    return load_csv(
        PHASE1_DIR / "model_summary.csv"
    )


def load_regression_comparison():
    return load_csv(
        PHASE1_DIR / "final_regression_comparison.csv"
    )


def load_classification_comparison():
    return load_csv(
        PHASE1_DIR / "final_classification_comparison.csv"
    )


def load_scaffold_degradation():
    return load_csv(
        PHASE1_DIR / "scaffold_degradation.csv"
    )


# =========================
# PHASE 2: AGENTIC SCREENING
# =========================

def load_strategy_comparison():
    return load_csv(
        PHASE2_DIR / "strategy_comparison.csv"
    )


def load_screening_outcomes():
    return load_csv(
        PHASE2_DIR / "screening_outcomes.csv"
    )


def load_topk_retention():
    return load_csv(
        PHASE2_DIR / "topk_retention.csv"
    )


def load_ranking_agreement():
    return load_csv(
        PHASE2_DIR / "ranking_agreement.csv"
    )


def load_rejection_breakdown():
    return load_csv(
        PHASE2_DIR / "rejection_breakdown.csv"
    )


def load_budget_analysis():
    return load_csv(
        PHASE2_DIR / "budget_quality_analysis.csv"
    )


def load_exhaustive_results():
    return load_csv(
        PHASE2_DIR / "exhaustive_results.csv"
    )


def load_adaptive_results():
    return load_csv(
        PHASE2_DIR / "adaptive_results.csv"
    )


# =========================
# GENERAL UTILITIES
# =========================

def get_project_metadata():

    metadata_path = PHASE1_DIR / "experiment_metadata.json"

    if metadata_path.exists():

        try:
            with open(metadata_path, "r") as f:
                return json.load(f)

        except Exception as e:
            print(f"Error loading metadata: {e}")

    return {}


def get_dataset_overview():

    master = load_master_results()

    if master.empty:
        return {}

    return {
        "total_experiments": len(master),
        "models": master["model"].nunique(),
        "datasets": master["dataset"].nunique(),
        "splits": master["split_strategy"].nunique(),
        "seeds": master["seed"].nunique()
    }