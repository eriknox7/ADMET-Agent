# ADMET-Agent — Project Status

## Project Overview

ADMET-Agent is a machine-learning-powered molecular intelligence platform designed to predict ADMET properties and investigate adaptive molecular screening strategies that reduce computational prediction costs.

---

## Phase 1 — Model Benchmarking

### Status: Completed

- Evaluated 3 machine-learning models:
  - XGBoost
  - SMILES-LSTM
  - Graph Convolutional Network (GCN)
- Evaluated 4 datasets:
  - Solubility
  - Lipophilicity
  - AMES Toxicity
  - Blood-Brain Barrier (BBB)
- Compared Random and Scaffold-based data splits.
- Conducted experiments across 3 random seeds.
- Total experiments: 72.

### Evaluation Metrics

Regression:
- MAE
- RMSE
- R²

Classification:
- AUROC
- AUPRC
- F1-score

---

## Phase 2 — Adaptive Screening

### Status: Completed

Compared three screening strategies over 1,000 molecular candidates:

- Exhaustive Screening
- Rule-Based Screening
- Adaptive Screening

### Adaptive Screening Results

- Candidates: 1,000
- Prediction calls: 2,283
- Exhaustive prediction calls: 4,000
- Calls saved: 1,717
- Computational savings: approximately 42.93%
- Fully evaluated candidates: 282
- Rejected candidates: 718

### Candidate Retention

- Top-10 retention: 100%
- Top-20 retention: 75%

### Ranking Agreement

Among commonly evaluated candidates:

- Spearman correlation: 1.0
- Kendall correlation: approximately 1.0
- Top-10 overlap: 100%

---

## Dashboard Modules

- Overview
- Model Benchmarking
- Scaffold Analysis
- Screening Strategies
- Budget Analysis
- Candidate Explorer
- Live ADMET Prediction
- Analytics

---

## Live Prediction

The platform supports predictions for:

- Solubility
- Lipophilicity
- AMES toxicity
- Blood-Brain Barrier permeability

Molecules are provided using SMILES notation.

Predictions are generated using trained XGBoost models and their corresponding preprocessing artifacts.

---

## Current Status

- Phase 1 experimentation: Complete
- Phase 2 adaptive screening experiments: Complete
- Streamlit dashboard: Complete
- Live molecular prediction: Complete
- Analytics: Complete
- Documentation: In progress
- Presentation: In progress

---

## Limitations

- Predictions are computational estimates and are not experimental or clinical results.
- Model performance depends on training data quality and distribution.
- Scaffold-based evaluation highlights generalization limitations.
- Adaptive screening performance is dependent on the screening criteria and prediction models used.
- Live predictions currently use the deployed XGBoost models.