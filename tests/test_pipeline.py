"""
test_pipeline.py

End-to-end pipeline tests for Task 24.
"""

import pandas as pd

from src.feature_pipeline import build_feature_table
from src.matcher import generate_recommendations



def test_feature_pipeline_generation():

    students = pd.DataFrame(
        {
            "student_id": ["S001"],

            "skills": [
                "Python,SQL,ML"
            ],

            "experience_years": [
                2
            ],

            "verified_score": [
                90
            ],

            "cgpa": [
                8.5
            ],

            "preferred_domain": [
                "Data Science"
            ]
        }
    )


    jobs = pd.DataFrame(
        {
            "job_id": [
                "J001"
            ],

            "required_skills": [
                "Python,SQL"
            ],

            "experience_required": [
                1
            ],

            "minimum_cgpa": [
                7.0
            ],

            "domain": [
                "Data Science"
            ]
        }
    )


    result = build_feature_table(
        students,
        jobs
    )


    assert len(result) == 1


    assert (
        "skill_overlap"
        in result.columns
    )


    assert (
        "experience_match"
        in result.columns
    )


    assert (
        "cgpa_match"
        in result.columns
    )



def test_recommendation_generation():


    features = pd.DataFrame(
        {

            "student_id": [
                "S001"
            ],

            "job_id": [
                "J001"
            ],

            "skill_overlap": [
                2
            ],

            "experience_match": [
                1
            ],

            "verified_score": [
                90
            ],

            "cgpa_match": [
                1
            ],

            "domain_match": [
                1
            ]

        }
    )


    result = generate_recommendations(
        features
    )


    assert (
        "match_score"
        in result.columns
    )


    assert (
        "status"
        in result.columns
    )


    assert (
        "reason"
        in result.columns
    )


    assert (
        result.iloc[0]["match_score"]
        > 0
    )



def test_pipeline_missing_skill_value():


    students = pd.DataFrame(
        {

            "student_id": [
                "S001"
            ],

            "skills": [
                ""
            ],

            "experience_years": [
                0
            ],

            "verified_score": [
                50
            ],

            "cgpa": [
                6.5
            ],

            "preferred_domain": [
                "Data Science"
            ]

        }
    )


    jobs = pd.DataFrame(
        {

            "job_id": [
                "J001"
            ],

            "required_skills": [
                "Python"
            ],

            "experience_required": [
                1
            ],

            "minimum_cgpa": [
                7.0
            ],

            "domain": [
                "Data Science"
            ]

        }
    )


    result = build_feature_table(
        students,
        jobs
    )


    assert len(result) == 1


    assert (
        result.iloc[0]["skill_overlap"]
        == 0
    )