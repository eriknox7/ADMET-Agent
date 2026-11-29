import numpy as np
import pandas as pd

from rdkit import Chem
from rdkit.Chem import Descriptors


def smiles_to_molecule(smiles: str):
    """
    Convert SMILES string into an RDKit molecule.
    Returns None if the SMILES is invalid.
    """

    if not isinstance(smiles, str) or not smiles.strip():
        return None

    mol = Chem.MolFromSmiles(smiles.strip())

    return mol


def generate_descriptors(smiles: str):
    """
    Generate all RDKit molecular descriptors for a valid SMILES.

    Returns:
        pandas.DataFrame containing one molecular sample.
        Returns None if the SMILES is invalid.
    """

    mol = smiles_to_molecule(smiles)

    if mol is None:
        return None

    descriptor_names = [
        name for name, _ in Descriptors._descList
    ]

    descriptor_functions = [
        func for _, func in Descriptors._descList
    ]

    descriptor_values = []

    for func in descriptor_functions:

        try:
            value = func(mol)

            if value is None or not np.isfinite(value):
                value = np.nan

        except Exception:
            value = np.nan

        descriptor_values.append(value)

    descriptors_df = pd.DataFrame(
        [descriptor_values],
        columns=descriptor_names
    )

    # Replace infinities with NaN
    descriptors_df.replace(
        [np.inf, -np.inf],
        np.nan,
        inplace=True
    )

    return descriptors_df