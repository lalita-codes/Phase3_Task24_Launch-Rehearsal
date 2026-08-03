"""
performance_report.py

Performance monitoring report generation
for Task 24 - Launch Rehearsal.
"""


import json
import time
import os

import psutil

import config

from src.logger import get_logger


logger = get_logger()



def get_memory_usage_mb():

    """
    Get current process memory usage.
    """

    try:

        process = psutil.Process(
            os.getpid()
        )

        memory = (
            process.memory_info()
            .rss
            /
            (1024 * 1024)
        )

        return round(
            memory,
            2
        )


    except Exception as e:

        logger.warning(
            f"Memory calculation failed: {e}"
        )

        return 0




def generate_performance_report(
    start_time,
    end_time,
    students_processed,
    jobs_processed,
    recommendations_processed,
):

    """
    Generate production performance report.

    Includes:
    - Runtime
    - Throughput
    - Memory
    - Processing volume
    """

    try:


        runtime_seconds = (
            end_time -
            start_time
        )


        runtime_seconds = round(
            runtime_seconds,
            4
        )



        throughput = (

            recommendations_processed /
            runtime_seconds

            if runtime_seconds > 0

            else 0

        )


        throughput = round(
            throughput,
            2
        )



        memory_usage = get_memory_usage_mb()



        report = {


            "runtime_seconds":
                runtime_seconds,


            "throughput":
                throughput,


            "memory_usage_mb":
                memory_usage,


            "students_processed":
                int(students_processed),


            "jobs_processed":
                int(jobs_processed),


            "recommendations_processed":
                int(recommendations_processed)

        }



        # Save report

        with open(
            config.PERFORMANCE_REPORT_FILE,
            "w",
            encoding="utf-8"
        ) as file:


            json.dump(
                report,
                file,
                indent=4
            )



        logger.info(
            "Performance Report:"
        )


        logger.info(
            f"Runtime          : "
            f"{report['runtime_seconds']} seconds"
        )


        logger.info(
            f"Throughput       : "
            f"{report['throughput']} records/sec"
        )


        logger.info(
            f"Memory Usage     : "
            f"{report['memory_usage_mb']} MB"
        )


        logger.info(
            f"Students Processed       : "
            f"{report['students_processed']}"
        )


        logger.info(
            f"Jobs Processed           : "
            f"{report['jobs_processed']}"
        )


        logger.info(
            f"Recommendations Processed: "
            f"{report['recommendations_processed']}"
        )


        logger.info(
            "=" * 60
        )


        return report



    except Exception as e:


        logger.exception(
            f"Performance report generation failed: {e}"
        )

        raise