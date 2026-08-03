"""
test_launch_checks.py

Tests for Task 24 launch readiness validation.
"""

from src.launch_checks import run_launch_checks



def test_launch_checks_pass():

    fairness_report = {

        "fairness_status": "PASS"

    }


    metrics_report = {

        "precision": 0.85,
        "recall": 0.80,
        "false_positive_rate": 0.05

    }


    explainability_report = [

        {
            "student_id": "S001",
            "job_id": "J001",
            "explanation": "Skills matched"
        }

    ]


    result = run_launch_checks(
        fairness_report,
        metrics_report,
        explainability_report
    )


    assert result["fairness"] is True
    assert result["precision"] is True
    assert result["recall"] is True
    assert result["false_positive_rate"] is True
    assert result["explainability"] is True

    assert result["launch_ready"] is True



def test_launch_checks_fail_due_to_fairness():

    fairness_report = {

        "fairness_status": "FAIL"

    }


    metrics_report = {

        "precision": 0.85,
        "recall": 0.80,
        "false_positive_rate": 0.05

    }


    explainability_report = [

        {
            "student_id": "S001",
            "job_id": "J001",
            "explanation": "Skills matched"
        }

    ]


    result = run_launch_checks(
        fairness_report,
        metrics_report,
        explainability_report
    )


    assert result["fairness"] is False
    assert result["launch_ready"] is False



def test_launch_checks_fail_missing_explanation():

    fairness_report = {

        "fairness_status": "PASS"

    }


    metrics_report = {

        "precision": 0.85,
        "recall": 0.80,
        "false_positive_rate": 0.05

    }


    explainability_report = []


    result = run_launch_checks(
        fairness_report,
        metrics_report,
        explainability_report
    )


    assert result["explainability"] is False
    assert result["launch_ready"] is False