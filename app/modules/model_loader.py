import os
import json
import streamlit as st
import joblib
import xgboost as xgb

from rdkit.Chem import Descriptors


MODEL_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "models",
    "xgboost"
)


MODEL_CONFIG = {
    "solubility": {
        "model": "solubility_random_seed42_xgb.json",
        "imputer": "solubility_random_seed42_imputer.joblib",
        "metadata": "solubility_random_seed42_metadata.json",
    },

    "lipophilicity": {
        "model": "lipophilicity_random_seed42_xgb.json",
        "imputer": "lipophilicity_random_seed42_xgb_imputer.joblib",
        "metadata": "lipophilicity_random_seed42_xgb_metadata.json",
    },

    "ames": {
        "model": "ames_random_seed42_xgb.json",
        "imputer": "ames_random_seed42_xgb_imputer.joblib",
        "metadata": "ames_random_seed42_xgb_metadata.json",
    },

    "bbb": {
        "model": "bbb_random_seed42_xgb.json",
        "imputer": "bbb_random_seed42_xgb_imputer.joblib",
        "metadata": "bbb_random_seed42_xgb_metadata.json",
    },
}


@st.cache_resource
def load_all_models():

    predictors = {}

    for endpoint, config in MODEL_CONFIG.items():

        model_path = os.path.join(MODEL_DIR, config["model"])
        imputer_path = os.path.join(MODEL_DIR, config["imputer"])
        metadata_path = os.path.join(MODEL_DIR, config["metadata"])

        if not all(os.path.exists(p) for p in [
            model_path,
            imputer_path,
            metadata_path
        ]):
            raise FileNotFoundError(
                f"Missing model artifacts for {endpoint}"
            )

        # Load model
        if endpoint in ["solubility", "lipophilicity"]:
            model = xgb.XGBRegressor()
        else:
            model = xgb.XGBClassifier()

        model.load_model(model_path)

        # Load preprocessing artifact
        imputer = joblib.load(imputer_path)

        # Load metadata
        with open(metadata_path, "r") as f:
            metadata = json.load(f)

        # Reconstruct Solubility features
        if endpoint == "solubility":

            features = [
                name for name, _ in Descriptors._descList
                if name not in [
                    "SMR_VSA8",
                    "SlogP_VSA9",
                    "Ipc"
                ]
            ]

        else:
            features = metadata["features"]

        predictors[endpoint] = {
            "model": model,
            "imputer": imputer,
            "metadata": metadata,
            "features": features,
            "task_type": (
                "regression"
                if endpoint in ["solubility", "lipophilicity"]
                else "classification"
            )
        }

        print(
            f"Loaded {endpoint}: "
            f"{len(features)} features"
        )

    return predictors