# Imports
from categoriser.data import load_data


# Functions

def categorise_transaction(model, transaction_description, threshold):
    """Categorises one transaction"""

    prediction = model.predict([transaction_description])
    probabilities = model.predict_proba([transaction_description])
    confidence = probabilities.max()

    prediction = prediction[0]


    if confidence >= threshold:
        status = "Accepted"
    else:
        status = "Needs Review"

    return prediction, confidence, status


def categorise_transactions(model, transaction_descriptions, threshold):
    """Categorises multiple transactions"""

    predictions = model.predict(transaction_descriptions)
    probabilities = model.predict_proba(transaction_descriptions)
    confidence_scores = probabilities.max(axis=1)


    statuses = []
    for confidence in confidence_scores:
        if confidence >= threshold:
            statuses.append("Accepted")
        else:
            statuses.append("Needs Review")

    return predictions, confidence_scores, statuses


def categorise_file(model, input_filepath, output_filepath, threshold):
    """Validates and categorises transactions from an Excel file, then saves the results"""

    new_df = load_data(input_filepath)

    # Validates input file
    if "DESCRIPTION" not in new_df.columns:
        raise ValueError("DESCRIPTION column not found in file.")

    if new_df["DESCRIPTION"].isna().any():
        raise ValueError("One or more rows have a missing DESCRIPTION.")

    predictions, confidence_scores, statuses = categorise_transactions(
        model,
        new_df["DESCRIPTION"],
        threshold)

    new_df["PREDICTED_CATEGORY"] = predictions
    new_df["CONFIDENCE"] = confidence_scores
    new_df["STATUS"] = statuses
    new_df["CORRECTED_CATEGORY"] = "" # Empty to start

    new_df.to_excel(output_filepath, index=False)