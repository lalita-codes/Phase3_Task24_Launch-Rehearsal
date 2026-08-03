"""
matcher.py

Recommendation engine for Task 24 - Launch Rehearsal.

Generates explainable job matching scores.

"""

import pandas as pd

import config

from src.logger import get_logger


logger = get_logger()



def calculate_match_score(
    skill_overlap: int,
    experience_match: float,
    cgpa_match: float,
    domain_match: int,
) -> float:
    """
    Calculate recommendation score.

    Final Score = 100

    Skill Score      : 50
    Experience Score : 20
    CGPA Score       : 20
    Domain Score     : 5
    Base Score       : 5
    """

    try:

        skill_score = min(max(skill_overlap, 0), 10) * 5

        experience_score = min(max(experience_match, 0), 1) * 20

        cgpa_score = min(max(cgpa_match, 0), 1) * 20

        domain_score = 5 if domain_match else 0

        base_score = 5

        score = (
            skill_score
            + experience_score
            + cgpa_score
            + domain_score
            + base_score
        )

        score = max(
            config.MIN_MATCH_SCORE,
            min(score, config.MAX_MATCH_SCORE)
        )

        return round(score, 2)

    except Exception as e:

        logger.exception(
            f"Score calculation failed: {e}"
        )

        raise



def get_recommendation_reason(
    skill_overlap: int,
    experience_match: int,
    cgpa_match: int,
    domain_match: int,
) -> str:
    """
    Generate human readable explanation.

    Required for Task 24 explainability.
    """

    try:

        reasons = []


        if skill_overlap > 0:

            reasons.append(
                f"{skill_overlap} skill(s) matched"
            )

        else:

            reasons.append(
                "No direct skill match"
            )



        if experience_match:

            reasons.append(
                "Experience requirement satisfied"
            )

        else:

            reasons.append(
                "Experience requirement not satisfied"
            )



        if cgpa_match:

            reasons.append(
                "CGPA requirement satisfied"
            )

        else:

            reasons.append(
                "CGPA requirement not satisfied"
            )



        if domain_match:

            reasons.append(
                "Preferred domain matched"
            )

        else:

            reasons.append(
                "Domain preference mismatch"
            )


        return ". ".join(reasons)



    except Exception as e:

        logger.exception(
            f"Reason generation failed: {e}"
        )

        raise



def generate_recommendations(
    feature_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Generate final recommendation results.

    Input:
        Feature dataframe from feature_pipeline

    Output:
        Recommendation dataframe
    """

    try:

        logger.info(
            "Generating recommendations..."
        )


        recommendations = feature_df.copy()



        recommendations["match_score"] = (

            recommendations.apply(

                lambda row:

                calculate_match_score(

                    row["skill_overlap"],

                    row["experience_match"],

                    row["cgpa_match"],

                    row["domain_match"]

                ),

                axis=1

            )

        )



        recommendations["status"] = (

            recommendations["match_score"]

            .apply(

                lambda score:

                "RECOMMENDED"

                if score >= config.MATCH_THRESHOLD

                else "NOT_RECOMMENDED"

            )

        )



        recommendations["reason"] = (

            recommendations.apply(

                lambda row:

                get_recommendation_reason(

                    row["skill_overlap"],

                    row["experience_match"],

                    row["cgpa_match"],

                    row["domain_match"]

                ),

                axis=1

            )

        )



        recommendations = (

            recommendations

            .sort_values(

                by="match_score",

                ascending=False

            )

            .reset_index(
                drop=True
            )

        )



        logger.info(

            f"{len(recommendations)} recommendations generated."

        )


        return recommendations



    except Exception as e:

        logger.exception(

            f"Recommendation generation failed: {e}"

        )

        raise