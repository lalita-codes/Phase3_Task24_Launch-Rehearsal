"""
config.py

Central configuration file for Task 24 - Launch Rehearsal.

Fairness Close + Model Sign-off
"""

from pathlib import Path


# =============================================================================
# PROJECT PATHS
# =============================================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

REPORTS_DIR = BASE_DIR / "reports"

LOGS_DIR = BASE_DIR / "logs"

MODELS_DIR = BASE_DIR / "models"


# =============================================================================
# INPUT FILES
# =============================================================================

STUDENTS_FILE = DATA_DIR / "students.csv"

JOBS_FILE = DATA_DIR / "jobs.csv"

RECOMMENDATIONS_FILE = DATA_DIR / "recommendations.csv"

AUDIT_RESULTS_FILE = DATA_DIR / "audit_results.csv"


# =============================================================================
# OUTPUT REPORT FILES
# =============================================================================

FAIRNESS_REPORT_FILE = (
    REPORTS_DIR / "fairness_report.json"
)


METRICS_REPORT_FILE = (
    REPORTS_DIR / "metrics.json"
)


EXPLAINABILITY_REPORT_FILE = (
    REPORTS_DIR / "explainability_report.json"
)


MODEL_SIGNOFF_FILE = (
    REPORTS_DIR / "model_signoff.json"
)


LAUNCH_REPORT_FILE = (
    REPORTS_DIR / "launch_report.md"
)

PERFORMANCE_REPORT_FILE = ( 
    REPORTS_DIR / "performance_report.json"
)


# =============================================================================
# MODEL FILES
# =============================================================================

MODEL_FILE = (
    MODELS_DIR / "recommendation_model.pkl"
)


MODEL_METADATA_FILE = (
    MODELS_DIR / "model_metadata.json"
)


# =============================================================================
# LOGGING
# =============================================================================

LOG_FILE = (
    LOGS_DIR / "task24.log"
)


LOGGER_NAME = "Task24"


# =============================================================================
# FAIRNESS SETTINGS
# =============================================================================

# Fairness threshold
# Industry standard minimum acceptable value

MIN_DISPARATE_IMPACT = 0.74


# Maximum allowed false positive rate

MAX_FALSE_POSITIVE_RATE = 0.20


# Fairness grouping column
# Available in current student dataset

FAIRNESS_ATTRIBUTE = "preferred_domain"



# =============================================================================
# MATCH SETTINGS
# =============================================================================

MIN_MATCH_SCORE = 0

MAX_MATCH_SCORE = 100


# Recommendation threshold

MATCH_THRESHOLD = 55



# =============================================================================
# REQUIRED DATA COLUMNS
# =============================================================================


# -------------------------
# Students Dataset
# -------------------------

REQUIRED_STUDENT_COLUMNS = [

    "student_id",
    "student_name",
    "degree",
    "branch",
    "cgpa",
    "skills",
    "experience_years",
    "preferred_domain",
    "location",
    "college_id"

]


# -------------------------
# Jobs Dataset
# -------------------------

REQUIRED_JOB_COLUMNS = [

    "job_id",
    "company",
    "job_title",
    "required_skills",
    "minimum_cgpa",
    "experience_required",
    "domain",
    "location"

]


# -------------------------
# Recommendation Dataset
# -------------------------

REQUIRED_RECOMMENDATION_COLUMNS = [

    "student_id",
    "job_id",
    "match_score",
    "matched_skills",
    "missing_skills",
    "coverage",
    "confidence",
    "reason",
    "status"

]


# =============================================================================
# METRIC SETTINGS
# =============================================================================

MIN_PRECISION = 0.70

MIN_RECALL = 0.65



# =============================================================================
# API SETTINGS
# =============================================================================

API_TITLE = (
    "PlaceMux Launch Rehearsal API"
)


API_VERSION = (
    "1.0.0"
)


API_DESCRIPTION = (
    "Task 24 - Fairness Close & Model Sign-off API"
)



# =============================================================================
# STATUS VALUES
# =============================================================================

STATUS_PASS = "PASS"

STATUS_FAIL = "FAIL"

STATUS_WARNING = "WARNING"


APPROVAL_GO = (
    "GO_FOR_LAUNCH"
)


APPROVAL_HOLD = (
    "HOLD"
)



# =============================================================================
# CREATE REQUIRED DIRECTORIES
# =============================================================================

for directory in [

    DATA_DIR,
    REPORTS_DIR,
    LOGS_DIR,
    MODELS_DIR,

]:

    directory.mkdir(
        parents=True,
        exist_ok=True
    )