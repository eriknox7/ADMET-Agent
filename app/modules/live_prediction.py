from rdkit import Chem
from rdkit.Chem import Draw
import streamlit as st

from .prediction_engine import predict_molecule
from .descriptor_generator import smiles_to_molecule


def show_live_prediction():

    st.title("🧪 Live ADMET Prediction")

    if "prediction_results" not in st.session_state:
        st.session_state["prediction_results"] = None

    if "prediction_smiles" not in st.session_state:
        st.session_state["prediction_smiles"] = ""

    st.markdown(
        "Predict molecular ADMET properties using our trained "
        "machine learning models."
    )

    st.divider()

    # Input section
    st.subheader("Molecular Input")

    examples = {
        "Ethanol": "CCO",
        "Aspirin": "CC(=O)OC1=CC=CC=C1C(=O)O",
        "Caffeine": "Cn1c(=O)c2c(ncn2C)n(C)c1=O",
        "Ibuprofen": "CC(C)CC1=CC=C(C=C1)C(C)C(=O)O",
        "Paracetamol": "CC(=O)NC1=CC=C(O)C=C1",
    }

    selected_example = st.selectbox(
        "Choose an example molecule",
        ["Custom SMILES"] + list(examples.keys())
    )

    if selected_example != "Custom SMILES":
        default_smiles = examples[selected_example]
    else:
        default_smiles = ""

    smiles = st.text_input(
        "Enter SMILES",
        value=default_smiles,
        placeholder="e.g. CCO"
    )

    predict_button = st.button(
        "🔬 Predict ADMET Properties",
        type="primary",
        use_container_width=True
    )

    if predict_button:

        if not smiles.strip():

            st.warning("Please enter a SMILES string.")

        else:

            mol = smiles_to_molecule(smiles)

            if mol is None:

                st.error("Invalid SMILES string. Please check your input.")

            else:

                with st.spinner("Analyzing molecule and predicting properties..."):

                    try:

                        results = predict_molecule(smiles)

                        st.session_state["prediction_results"] = results
                        st.session_state["prediction_smiles"] = smiles

                    except Exception as e:

                        st.error(f"Prediction failed: {e}")

    # Display predictions
    if st.session_state["prediction_results"] is not None:

        results = st.session_state["prediction_results"]

        st.divider()

        st.subheader("Prediction Results")

        col1, col2 = st.columns(2)

        with col1:

            result = results["solubility"]

            st.metric(
                "💧 Solubility",
                f"{result['prediction']:.4f}"
            )

            st.caption(result["interpretation"])

        # Lipophilicity
        with col2:

            result = results["lipophilicity"]

            st.metric(
                "🧪 Lipophilicity",
                f"{result['prediction']:.4f}"
            )

            st.caption(result["interpretation"])

        col3, col4 = st.columns(2)

        # AMES
        with col3:

            result = results["ames"]

            label = (
                "Positive"
                if result["prediction"] == 1
                else "Negative"
            )

            st.metric(
                "🧬 AMES Prediction",
                label
            )

            st.progress(
                result["probability"]
            )

            st.caption(
                f"Positive class probability: "
                f"{result['probability']:.2%}"
            )
            st.caption(result["interpretation"])

        # BBB
        with col4:

            result = results["bbb"]

            label = (
                "BBB Positive"
                if result["prediction"] == 1
                else "BBB Negative"
            )

            st.metric(
                "🧠 Blood-Brain Barrier",
                label
            )

            st.progress(
                result["probability"]
            )

            st.caption(
                f"Positive class probability: "
                f"{result['probability']:.2%}"
            )
            
            st.caption(result["interpretation"])

        st.divider()

    st.subheader("Molecule Information")

    mol_smiles = st.session_state["prediction_smiles"]
    mol = Chem.MolFromSmiles(mol_smiles)

    col1, col2 = st.columns([1, 2])

    with col1:

        if mol is not None:

            img = Draw.MolToImage(
                mol,
                size=(400, 400)
            )

            st.image(
                img,
                caption="2D Molecular Structure",
                use_container_width=True
            )

    with col2:

        st.markdown("### SMILES")

        st.code(mol_smiles)

        st.markdown("### Molecular Formula")

        from rdkit.Chem import rdMolDescriptors

        formula = rdMolDescriptors.CalcMolFormula(mol)

        st.info(formula)

        st.markdown("### Molecular Weight")

        from rdkit.Chem import Descriptors

        molecular_weight = Descriptors.MolWt(mol)

        st.metric(
            "Molecular Weight",
            f"{molecular_weight:.2f} g/mol"
        )

        st.success("Prediction completed successfully.")

        st.caption(
            "Predictions are generated using trained machine-learning "
            "models and should not be interpreted as experimental "
            "or clinical results."
        )