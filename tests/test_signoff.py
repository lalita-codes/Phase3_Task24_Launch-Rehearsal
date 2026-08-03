"""
test_signoff.py

Tests for Task 24 model sign-off.
"""

from src.model_signoff import generate_model_signoff



def test_model_signoff_pass():

    launch_checks = {

        "fairness": True,
        "precision": True,
        "recall": True,
        "false_positive_rate": True,
        "explainability": True,
        "launch_ready": True

    }


    result = generate_model_signoff(
        launch_checks
    )


    assert result["status"] == "APPROVED"

    assert result["approval"] is True



def test_model_signoff_fail():

    launch_checks = {

        "fairness": False,
        "precision": True,
        "recall": True,
        "false_positive_rate": False,
        "explainability": False,
        "launch_ready": False

    }


    result = generate_model_signoff(
        launch_checks
    )


    assert result["status"] == "NOT_APPROVED"

    assert result["approval"] is False