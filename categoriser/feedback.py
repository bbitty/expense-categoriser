# Imports

import pandas as pd
from categoriser.data import load_data


# Functions

def collect_corrections(input_filepath):
    """Extracts human corrections and formats them to match the training data"""

    reviewed_df = load_data(input_filepath)

    # Validates file

    if "DESCRIPTION" not in reviewed_df.columns:
        raise ValueError("DESCRIPTION column not found in file.")

    if "CORRECTED_CATEGORY" not in reviewed_df.columns:
        raise ValueError("CORRECTED_CATEGORY column not found in file.")

    corrections = reviewed_df[reviewed_df["CORRECTED_CATEGORY"].notna()]
    if corrections.empty:
        raise ValueError("No corrections found in file.")

    # Format to match training data
    corrections = corrections[["DESCRIPTION", "CORRECTED_CATEGORY"]]
    corrections = corrections.rename(columns={"CORRECTED_CATEGORY": "CATEGORY"})

    return corrections


def add_corrections(training_df, corrections):
    """Updates training data by replacing old labels and adding human corrections"""

    remaining_training_df = training_df[~training_df["DESCRIPTION"].isin(corrections["DESCRIPTION"])]
    corrected_df = pd.concat([remaining_training_df, corrections], ignore_index=True)

    return corrected_df