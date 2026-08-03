"""
test_metrics.py

Tests for Task 24 model metrics.
"""

import pandas as pd

from src.metrics import calculate_metrics



def test_metrics_calculation():

    recommendations = pd.DataFrame(
        {
            "match_score": [
                90,
                80,
                40,
                30,
                75
            ],

            "status": [
                "RECOMMENDED",
                "RECOMMENDED",
                "NOT_RECOMMENDED",
                "NOT_RECOMMENDED",
                "RECOMMENDED"
            ]
        }
    )


    result = calculate_metrics(
        recommendations
    )


    assert "accuracy" in result
    assert "precision" in result
    assert "recall" in result
    assert "f1_score" in result
    assert "false_positive_rate" in result



def test_metrics_zero_prediction_case():

    recommendations = pd.DataFrame(
        {
            "match_score": [
                0,
                0,
                0
            ],

            "status": [
                "NOT_RECOMMENDED",
                "NOT_RECOMMENDED",
                "NOT_RECOMMENDED"
            ]
        }
    )


    result = calculate_metrics(
        recommendations
    )


    assert result["precision"] == 0
    assert result["recall"] == 0