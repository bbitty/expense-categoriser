import numpy as np

from categoriser.predictions import categorise_transaction

class FakeModel:
    """Fake model for testing"""
    def predict(self, transaction_description):
        return ["Dining"]

    def predict_proba(self, transaction_description):
        return np.array([[0.4, 0.2, 0.2, 0.2]])


def test_low_confidence_needs_review():
    model = FakeModel()
    threshold = 0.6

    prediction, confidence, status = categorise_transaction(
        model,
        "Mystery Transaction",
        threshold
    )

    assert prediction == "Dining"
    assert confidence == 0.4
    assert status == "Needs Review"