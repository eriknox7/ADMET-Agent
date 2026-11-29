import numpy as np
import pandas as pd

from .descriptor_generator import generate_descriptors
from .model_loader import load_all_models

def interpret_prediction(endpoint, value):

    if endpoint == "solubility":

        if value >= -1:
            return "High predicted solubility"

        elif value >= -3:
            return "Moderate predicted solubility"

        else:
            return "Low predicted solubility"

    elif endpoint == "lipophilicity":

        if value < 0:
            return "Hydrophilic"

        elif value < 2:
            return "Low lipophilicity"

        elif value < 5:
            return "Moderate lipophilicity"

        else:
            return "High lipophilicity"

    elif endpoint == "ames":

        if value == 1:
            return "Potential mutagenicity detected"

        else:
            return "No mutagenicity predicted"

    elif endpoint == "bbb":

        if value == 1:
            return "Predicted BBB permeable"

        else:
            return "Predicted BBB non-permeable"

    return "No interpretation available"

def predict_molecule(smiles):

    # 1. Validate and generate molecular descriptors
    descriptors = generate_descriptors(smiles)

    if descriptors is None:
        return None

    # 2. Load trained models
    predictors = load_all_models()

    results = {}

    # 3. Predict each ADMET endpoint
    for endpoint, predictor in predictors.items():

        model = predictor["model"]
        imputer = predictor["imputer"]
        features = predictor["features"]
        task_type = predictor["task_type"]

        # Align descriptors with exact training features
        X = descriptors.reindex(columns=features)

        # Replace infinities
        X.replace([np.inf, -np.inf], np.nan, inplace=True)

        # Apply original training imputer
        X_processed = imputer.transform(X)

        # Prediction
        if task_type == "regression":

            prediction = model.predict(X_processed)[0]

            results[endpoint] = {
                "prediction": float(prediction),
                "interpretation": interpret_prediction(
                    endpoint,
                    float(prediction)
                ),
                "type": "regression"
            }

        else:

            prediction = model.predict(X_processed)[0]
            probabilities = model.predict_proba(X_processed)[0]

            results[endpoint] = {
                "prediction": int(prediction),
                "probability": float(probabilities[1]),
                "interpretation": interpret_prediction(
                    endpoint,
                    int(prediction)
                ),
                "type": "classification"
            }

    return results