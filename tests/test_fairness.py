"""
test_fairness.py

Tests for Task 24 fairness audit.
"""

import pandas as pd
import pytest

from src.fairness_close import run_fairness_audit



def test_fairness_audit_pass():

    recommendations = pd.DataFrame(
        {
            "student_id": [
                "S001",
                "S002",
                "S003",
                "S004",
                "S005",
                "S006"
            ],

            "match_score": [
                80,
                75,
                70,
                65,
                50,
                45
            ]
        }
    )


    students = pd.DataFrame(
        {
            "student_id": [
                "S001",
                "S002",
                "S003",
                "S004",
                "S005",
                "S006"
            ],

            "preferred_domain": [
                "AI/ML",
                "AI/ML",
                "Backend",
                "Backend",
                "Frontend",
                "Frontend"
            ]
        }
    )


    result = run_fairness_audit(
        recommendations,
        students
    )


    assert "fairness_metrics" in result
    assert "disparate_impact" in result["fairness_metrics"]
    assert "parity_gap" in result["fairness_metrics"]
    assert "fairness_status" in result


    assert result["fairness_status"] in [
        "PASS",
        "FAIL"
    ]



def test_fairness_empty_dataset():


    recommendations = pd.DataFrame(
        columns=[
            "student_id",
            "match_score"
        ]
    )


    students = pd.DataFrame(
        columns=[
            "student_id",
            "preferred_domain"
        ]
    )


    with pytest.raises(Exception):

        run_fairness_audit(
            recommendations,
            students
        )



def test_fairness_missing_attribute_column():


    recommendations = pd.DataFrame(
        {
            "student_id":[
                "S001",
                "S002"
            ],

            "match_score":[
                80,
                70
            ]
        }
    )


    students = pd.DataFrame(
        {
            "student_id":[
                "S001",
                "S002"
            ]
        }
    )


    with pytest.raises(Exception):

        run_fairness_audit(
            recommendations,
            students
        )



def test_fairness_missing_match_score():


    recommendations = pd.DataFrame(
        {
            "student_id":[
                "S001"
            ]
        }
    )


    students = pd.DataFrame(
        {
            "student_id":[
                "S001"
            ],

            "preferred_domain":[
                "AI/ML"
            ]
        }
    )


    with pytest.raises(Exception):

        run_fairness_audit(
            recommendations,
            students
        )