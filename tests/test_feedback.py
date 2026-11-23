# Imports

import pandas as pd
import pytest

from categoriser.feedback import add_corrections, collect_corrections

# Functions
def test_add_corrections():
    training_df = pd.DataFrame({
        "DESCRIPTION": ["Coles Sydney", "Uber Melbourne"],
        "CATEGORY": ["Groceries", "Transport"]
})

    corrections = pd.DataFrame({
        "DESCRIPTION": ["Club Penguin"],
        "CATEGORY": ["Entertainment"]
})

    result = add_corrections(training_df, corrections)

    club_penguin_row = result[
        result["DESCRIPTION"] == "Club Penguin"
    ]

    assert len(result) == 3
    assert club_penguin_row.iloc[0]["CATEGORY"] == "Entertainment"


def test_correction_replaces_old_category():
    training_df = pd.DataFrame({
        "DESCRIPTION": ["Club Penguin", "Uber Melbourne"],
        "CATEGORY": ["Dining", "Transport"]
    })

    corrections = pd.DataFrame({
        "DESCRIPTION": ["Club Penguin"],
        "CATEGORY": ["Entertainment"]
    })

    result = add_corrections(training_df, corrections)

    club_penguin_rows = result[
        result["DESCRIPTION"] == "Club Penguin"
    ]
    assert len(club_penguin_rows) == 1
    assert club_penguin_rows.iloc[0]["CATEGORY"] == "Entertainment"


def test_no_corrections(tmp_path):
    reviewed_df = pd.DataFrame({
        "DESCRIPTION": ["Coles Sydney", "Uber Melbourne"],
        "CORRECTED_CATEGORY": [None, None]
    })

    reviewed_file = tmp_path / "reviewed.xlsx"
    reviewed_df.to_excel(reviewed_file, index=False)

    with pytest.raises(ValueError, match="No corrections found in file"):
        collect_corrections(reviewed_file)