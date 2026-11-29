# 🧬 ADMET-Agent

### Adaptive Molecular Screening with Machine Learning

**ADMET-Agent** is a machine-learning-powered molecular screening system designed to investigate the prediction of molecular ADMET properties and the potential reduction of computational cost during large-scale molecular screening.

The project combines molecular property prediction, model benchmarking, scaffold-based evaluation, and adaptive screening strategies into an interactive dashboard.

---

## 📌 Overview

Drug discovery involves evaluating large numbers of candidate molecules for their pharmacokinetic and toxicity-related properties. Computational ADMET prediction can help reduce the cost and time associated with experimental evaluation.

However, conventional screening approaches may evaluate every candidate against every endpoint, resulting in unnecessary computational overhead.

ADMET-Agent explores an **adaptive screening strategy** in which candidates are progressively evaluated and rejected when they fail predefined criteria, potentially reducing the number of prediction calls required while preserving promising candidates.

The system consists of two major experimental phases:

- **Phase 1 — Model Benchmarking:** Evaluation of multiple machine-learning architectures across ADMET datasets using random and scaffold-based splits.
- **Phase 2 — Adaptive Screening:** Comparison of exhaustive, rule-based, and adaptive molecular screening strategies.

---

## 🎯 Objectives

- Benchmark different machine-learning approaches for molecular ADMET prediction.
- Investigate the impact of scaffold-based data splitting on model performance.
- Develop an adaptive molecular screening pipeline.
- Reduce unnecessary prediction calls during molecular screening.
- Analyze the trade-off between computational savings and candidate retention.
- Provide an interactive dashboard for exploring experimental results and performing live molecular predictions.

---

## 🧪 Phase 1 — Model Benchmarking

Three model architectures were evaluated:

| Model | Approach |
|---|---|
| XGBoost | Molecular descriptors with gradient boosting |
| SMILES-LSTM | Sequence-based molecular representation |
| GCN | Graph-based molecular representation |

### Datasets

Four ADMET datasets were used:

| Dataset | Task |
|---|---|
| Solubility | Regression |
| Lipophilicity | Regression |
| AMES | Classification |
| BBB | Classification |

### Evaluation Strategy

Models were evaluated using:

- Random train-test split
- Scaffold train-test split
- Three independent random seeds

This resulted in:

> **72 experiments**  
> 3 models × 4 datasets × 2 split strategies × 3 seeds

### Evaluation Metrics

**Regression**

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

**Classification**

- AUROC
- Area Under the Precision-Recall Curve (AUPRC)
- F1 Score

The experiments were designed to evaluate both predictive performance and generalization to structurally different molecules.

---

## 🔬 Phase 2 — Adaptive Molecular Screening

The screening pipeline was evaluated using **1,000 molecular candidates from ZINC250K**, with random seed `42`.

Candidates overlapping with the benchmarking datasets were excluded.

Three screening strategies were compared:

### 1. Exhaustive Screening

Every candidate is evaluated against all four ADMET endpoints.

### 2. Rule-Based Screening

Candidates undergo structural-rule filtering before endpoint evaluation.

### 3. Adaptive Screening

Candidates are evaluated progressively.

A candidate can be rejected when an evaluated endpoint violates the screening criteria, avoiding unnecessary evaluations of subsequent endpoints.

---

## 📊 Screening Results

### Computational Cost

| Strategy | Candidates | Prediction Calls |
|---|---:|---:|
| Exhaustive | 1,000 | 4,000 |
| Rule-Based | 1,000 | 4,000 |
| Adaptive | 1,000 | 2,283 |

### Adaptive Screening Performance

| Metric | Result |
|---|---:|
| Candidates fully evaluated | 282 |
| Candidates rejected | 718 |
| Candidates deferred | 0 |
| Prediction calls | 2,283 |
| Prediction calls saved | 1,717 |
| Computational savings | **42.93%** |

The adaptive strategy reduced the number of prediction calls by approximately **42.93%** compared with exhaustive evaluation.

### Endpoint-Level Rejections

| Endpoint | Candidates Rejected |
|---|---:|
| AMES | 281 |
| Solubility | 437 |
| Lipophilicity | 0 |
| BBB | 0 |
| **Total** | **718** |

---

## 🏆 Candidate Retention

The adaptive screening strategy was also evaluated based on its ability to retain highly ranked candidates.

| Metric | Retention |
|---|---:|
| Top-10 candidates retained | **10 / 10 — 100%** |
| Top-20 candidates retained | **15 / 20 — 75%** |

The results indicate that, under the evaluated screening configuration, the adaptive strategy retained all top-10 candidates while reducing prediction calls.

> Candidate-retention results are specific to the evaluated dataset, ranking procedure, screening criteria, and experimental configuration. They should not be interpreted as universal guarantees.

---

## 💰 Budget Analysis

The adaptive screening strategy was evaluated under different computational budgets.

| Budget | Calls Used | Fully Evaluated | Top-10 Retention | Top-20 Retention |
|---|---:|---:|---:|---:|
| 20% | 800 | 100 | 30% | 35% |
| 40% | 1,600 | 202 | 80% | 60% |
| 60% | 2,283 | 282 | 100% | 75% |
| 80% | 2,283 | 282 | 100% | 75% |
| 100% | 2,283 | 282 | 100% | 75% |

The screening process reached its observed plateau at the **60% budget level**, requiring 2,283 prediction calls.

Increasing the budget beyond this point did not result in additional evaluations under the implemented screening configuration.

---

## 📈 Ranking Agreement

Ranking agreement was measured among candidates evaluated by both approaches.

| Metric | Value |
|---|---:|
| Spearman Correlation | 1.000 |
| Kendall Correlation | ≈ 1.000 |
| Top-10 Overlap | 10 / 10 |

**Important:** Ranking agreement is calculated among common evaluated candidates and does not imply identical rankings across the entire original candidate pool.

---

## 🖥️ Interactive Dashboard

ADMET-Agent includes an interactive Streamlit dashboard for exploring the experiments.

### Modules

- **Overview** — Project overview and experimental summary
- **Model Benchmarking** — Compare models across datasets and metrics
- **Scaffold Analysis** — Investigate performance degradation under scaffold splits
- **Screening Strategies** — Compare exhaustive, rule-based, and adaptive approaches
- **Budget Analysis** — Analyze computational budget versus screening quality
- **Candidate Explorer** — Explore screening outcomes and candidate rankings
- **Live Prediction** — Predict ADMET properties for user-provided SMILES
- **Analytics** — Interactive visualizations and experimental analysis

### Live Prediction

The dashboard supports predictions for:

- Solubility
- Lipophilicity
- AMES Mutagenicity
- Blood-Brain Barrier permeability

Users can provide a molecular SMILES string and obtain predictions using the trained XGBoost models.

The live prediction module also provides molecular information and visualization using RDKit.

---

## 🏗️ Architecture

```text
ADMET-Agent
│
├── app/
│   ├── app.py
│   │
│   ├── modules/
│   │   ├── analytics.py
│   │   ├── benchmarking.py
│   │   ├── budget_analysis.py
│   │   ├── candidate_explorer.py
│   │   ├── descriptor_generator.py
│   │   ├── live_prediction.py
│   │   ├── model_loader.py
│   │   ├── prediction_engine.py
│   │   ├── scaffold_analysis.py
│   │   └── screening.py
│   │
│   ├── data/
│   │   ├── phase1/
│   │   └── phase2/
│   │
│   ├── models/
│   │   └── xgboost/
│   │
│   └── utils/
│       └── data_loader.py
│
├── docs/
│
├── requirements.txt
├── PROJECT_STATUS.md
├── .gitignore
└── README.md
```

---

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Interactive dashboard |
| XGBoost | Machine-learning prediction |
| Scikit-learn | ML utilities and evaluation |
| RDKit | Molecular processing and descriptors |
| NumPy | Numerical computation |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| Joblib | Model artifact management |

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/eriknox7/ADMET-Agent.git
cd ADMET-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Dashboard

Navigate to the application directory:

```bash
cd app
```

Run Streamlit:

```bash
streamlit run app.py
```

The dashboard should open automatically in your browser.

---

## 🧬 Live Prediction Example

Input:

```text
CCO
```

This SMILES represents ethanol.

The live prediction module generates predictions for the available ADMET endpoints using the trained models.

The system also generates molecular descriptors using RDKit and aligns them with the feature requirements of the trained models.

---

## 📁 Experimental Data

The repository contains experimental results for both phases.

### Phase 1

```text
app/data/phase1/
```

Includes:

- Master experimental results
- Regression comparisons
- Classification comparisons
- Model summaries
- Scaffold degradation analysis

### Phase 2

```text
app/data/phase2/
```

Includes:

- Exhaustive screening results
- Adaptive screening results
- Strategy comparisons
- Screening outcomes
- Rejection breakdown
- Top-K retention analysis
- Budget-quality analysis
- Ranking agreement

---

## 🔍 Limitations

ADMET-Agent is an experimental machine-learning project and is not intended to replace laboratory testing or professional drug-discovery workflows.

The current implementation has several limitations:

- Predictions are dependent on the training datasets and models used.
- Model performance may vary significantly for molecules outside the training distribution.
- Scaffold splitting provides a more challenging evaluation setting but does not fully represent every real-world deployment scenario.
- Adaptive screening results depend on the chosen screening criteria and endpoint ordering.
- Candidate-retention metrics are specific to the evaluated candidate pool.
- Qualitative interpretations displayed for predicted values are heuristic and should not be treated as experimentally validated classifications.
- The system is not clinically validated.

---

## 📌 Future Work

Potential extensions include:

- More ADMET endpoints
- Additional molecular datasets
- Improved molecular representations
- Better adaptive screening policies
- Uncertainty-aware screening
- Active learning
- Multi-objective molecular optimization
- Larger-scale candidate evaluation
- Improved out-of-distribution evaluation

---

## 👨‍💻 Project

**ADMET-Agent**  
Machine Learning | Computational Drug Discovery | Molecular Screening | Algorithmic Optimization

Developed as an academic research-oriented project exploring machine learning applications in computational drug discovery.

---

## 📜 Disclaimer

This project is intended for educational and research purposes only.

Predictions generated by ADMET-Agent should not be used as the sole basis for pharmaceutical, clinical, or experimental decisions.

---