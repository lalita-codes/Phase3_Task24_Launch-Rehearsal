"""
feature_pipeline.py

Feature engineering for the PlaceMux recommendation system.

"""

import pandas as pd

from src.logger import get_logger


logger = get_logger()



def normalize_skills(skill_text: str) -> set:
    """
    Convert skill string into normalized set.

    Supports:
    Python;SQL;ML
    Python,SQL,ML
    """

    try:

        if pd.isna(skill_text):
            return set()


        skills = (
            str(skill_text)
            .replace(";", ",")
            .split(",")
        )


        return {
            skill.strip().lower()
            for skill in skills
            if skill.strip()
        }


    except Exception as e:

        logger.exception(
            f"Skill normalization failed: {e}"
        )

        raise



def calculate_skill_overlap(
    student_skills: str,
    job_skills: str,
) -> int:
    """
    Calculate number of matching skills.
    """

    try:

        student_set = normalize_skills(
            student_skills
        )

        job_set = normalize_skills(
            job_skills
        )


        return len(
            student_set.intersection(
                job_set
            )
        )


    except Exception as e:

        logger.exception(
            f"Skill overlap calculation failed: {e}"
        )

        raise



def experience_match(
    student_experience,
    required_experience,
) -> int:
    """
    Check experience eligibility.
    """

    try:

        return int(
            float(student_experience)
            >=
            float(required_experience)
        )


    except Exception as e:

        logger.exception(
            f"Experience matching failed: {e}"
        )

        return 0



def cgpa_match(
    student_cgpa,
    minimum_cgpa,
) -> int:
    """
    Check CGPA requirement.
    """

    try:

        return int(
            float(student_cgpa)
            >=
            float(minimum_cgpa)
        )


    except Exception as e:

        logger.exception(
            f"CGPA comparison failed: {e}"
        )

        return 0



def domain_match(
    student_domain,
    job_domain,
) -> int:
    """
    Check preferred domain compatibility.
    """

    try:

        if (
            str(student_domain).lower()
            ==
            str(job_domain).lower()
        ):

            return 1


        return 0


    except Exception as e:

        logger.exception(
            f"Domain comparison failed: {e}"
        )

        return 0



def build_feature_table(
    students_df: pd.DataFrame,
    jobs_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Create student-job feature combinations.

    Generated features:

    - skill_overlap
    - experience_match
    - cgpa_match
    - domain_match
    """

    try:

        logger.info(
            "Building feature table..."
        )


        features = []


        for _, student in students_df.iterrows():


            for _, job in jobs_df.iterrows():


                overlap = calculate_skill_overlap(
                    student["skills"],
                    job["required_skills"],
                )


                exp_match = experience_match(
                    student["experience_years"],
                    job["experience_required"],
                )


                cgpa_status = cgpa_match(
                    student["cgpa"],
                    job["minimum_cgpa"],
                )


                domain_status = domain_match(
                    student["preferred_domain"],
                    job["domain"],
                )


                features.append(

                    {

                        "student_id":
                            student["student_id"],


                        "job_id":
                            job["job_id"],


                        "skill_overlap":
                            overlap,


                        "experience_match":
                            exp_match,


                        "cgpa_match":
                            cgpa_status,


                        "domain_match":
                            domain_status,


                        "student_cgpa":
                            student["cgpa"],


                        "experience_years":
                            student["experience_years"],


                    }

                )


        feature_df = pd.DataFrame(
            features
        )


        logger.info(
            "Feature table created successfully "
            f"({len(feature_df)} rows)"
        )


        return feature_df



    except Exception as e:

        logger.exception(
            f"Feature pipeline failed: {e}"
        )

        raise