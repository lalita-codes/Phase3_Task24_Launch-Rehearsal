"""
explainability.py

Generates human-readable explainability reports
for Task 24 - Launch Rehearsal.

"""

import json
import pandas as pd

import config
from src.logger import get_logger


logger = get_logger()



def safe_value(row, column, default="Not Available"):

    """
    Safely fetch dataframe values.
    """

    try:

        if column in row:

            value = row[column]

            if pd.isna(value):

                return default

            return value


        return default


    except Exception:

        return default




def generate_explanation(
    row: pd.Series
) -> dict:

    """
    Generate detailed explanation
    for a recommendation.
    """


    try:


        factors = []

        reasons = []



        # -----------------------------
        # Match score
        # -----------------------------

        match_score = safe_value(
            row,
            "match_score"
        )


        if match_score != "Not Available":


            factors.append(
                f"Match score achieved: {match_score}"
            )


            if float(match_score) >= 80:

                reasons.append(
                    "High similarity between student profile and job requirements"
                )


            elif float(match_score) >= 50:

                reasons.append(
                    "Moderate alignment between skills and job requirements"
                )


            else:

                reasons.append(
                    "Low matching score requires review"
                )



        # -----------------------------
        # Skill overlap
        # -----------------------------

        skill_overlap = safe_value(
            row,
            "skill_overlap"
        )


        if skill_overlap != "Not Available":


            factors.append(
                f"Skill overlap: {skill_overlap}"
            )


            reasons.append(
                "Recommendation considers verified skill compatibility"
            )



        # -----------------------------
        # Experience
        # -----------------------------

        experience = safe_value(
            row,
            "experience_match"
        )


        if experience != "Not Available":


            factors.append(
                f"Experience match: {experience}"
            )


            reasons.append(
                "Candidate experience matches expected requirements"
            )



        # -----------------------------
        # Status
        # -----------------------------

        status = safe_value(
            row,
            "status"
        )


        factors.append(
            f"Recommendation status: {status}"
        )



        # -----------------------------
        # Final explanation
        # -----------------------------

        if not reasons:


            reasons.append(
                "Recommendation generated using available matching signals"
            )



        return {


            "decision":

                status,


            "important_factors":

                factors,


            "reason":

                ". ".join(reasons)

        }



    except Exception as e:


        logger.exception(
            f"Explanation generation failed: {e}"
        )

        raise





def generate_explainability_report(
    recommendations_df: pd.DataFrame
) -> list:

    """
    Generate complete explainability report.
    """


    try:


        logger.info("=" * 60)
        logger.info("Generating Explainability Report")
        logger.info("=" * 60)



        explanations = []



        for index, row in recommendations_df.iterrows():



            explanation = generate_explanation(
                row
            )



            explanations.append(

                {

                    "record_id":
                        int(index),


                    "student_id":
                        row.get(
                            "student_id",
                            "unknown"
                        ),


                    "job_id":
                        row.get(
                            "job_id",
                            "unknown"
                        ),


                    "match_score":
                        row.get(
                            "match_score",
                            None
                        ),


                    "explanation":
                        explanation

                }

            )




        with open(

            config.EXPLAINABILITY_REPORT_FILE,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                explanations,

                file,

                indent=4

            )




        logger.info(

            f"Explainability generated for {len(explanations)} records."

        )



        return explanations




    except Exception as e:


        logger.exception(

            f"Explainability generation failed: {e}"

        )

        raise