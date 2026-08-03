"""
model_signoff.py

Generates final model sign-off report for Task 24.

"""

import json

import config
from src.logger import get_logger


logger = get_logger()



def convert_to_python_types(obj):
    """
    Convert numpy datatypes into native Python types
    for JSON serialization.
    """

    try:

        import numpy as np


        if isinstance(obj, dict):

            return {
                key: convert_to_python_types(value)
                for key, value in obj.items()
            }


        elif isinstance(obj, list):

            return [
                convert_to_python_types(item)
                for item in obj
            ]


        elif isinstance(obj, np.bool_):

            return bool(obj)


        elif isinstance(obj, np.integer):

            return int(obj)


        elif isinstance(obj, np.floating):

            return float(obj)


        else:

            return obj



    except Exception as e:

        logger.exception(
            f"Type conversion failed: {e}"
        )

        raise




def generate_model_signoff(
    launch_report: dict,
):

    """
    Generate final model approval report.
    """


    try:


        logger.info("=" * 60)
        logger.info("Generating Model Sign-off")
        logger.info("=" * 60)



        cleaned_report = convert_to_python_types(
            launch_report
        )



        launch_ready = bool(
            cleaned_report.get(
                "launch_ready",
                False
            )
        )



        status = (

            "APPROVED"

            if launch_ready

            else

            "NOT_APPROVED"

        )



        failed_checks = []


        for check, result in cleaned_report.items():

            if (
                isinstance(result, bool)
                and result is False
                and check != "launch_ready"
            ):

                failed_checks.append(check)



        if launch_ready:


            reason = (
                "All launch validation checks passed. "
                "Model is ready for production deployment."
            )


            next_action = (
                "Proceed with deployment monitoring."
            )


        else:


            reason = (

                "Launch blocked because "
                f"{len(failed_checks)} validation check(s) failed."
            )


            next_action = (

                "Resolve failed checks and repeat launch rehearsal."

            )




        report = {


            "task":

                "Task 24 - Launch Rehearsal",



            "status":

                status,



            "approval":

                launch_ready,



            "final_decision":

                status,



            "decision_reason":

                reason,



            "failed_checks":

                failed_checks,



            "recommended_action":

                next_action,



            "validation_summary":

                cleaned_report

        }




        with open(

            config.MODEL_SIGNOFF_FILE,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                report,

                file,

                indent=4

            )




        logger.info(
            f"Model Sign-off: {status}"
        )


        if failed_checks:

            logger.info(
                f"Failed Checks: {failed_checks}"
            )


        logger.info(
            f"Decision Reason: {reason}"
        )


        return report




    except Exception as e:


        logger.exception(

            f"Model sign-off failed: {e}"

        )

        raise