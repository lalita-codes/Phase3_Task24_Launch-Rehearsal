"""
exceptions.py

Custom exception classes for Task 24 - Launch Rehearsal.
These exceptions provide meaningful error messages throughout
the pipeline and simplify error handling.
"""


class Task24Error(Exception):
    """
    Base exception for all Task 24 errors.
    """

    def __init__(self, message: str = "Task 24 Error"):
        self.message = message
        super().__init__(self.message)


# -------------------------------------------------------------------------
# Data Exceptions
# -------------------------------------------------------------------------

class DataFileNotFoundError(Task24Error):
    """Raised when an input CSV file is missing."""


class EmptyDataError(Task24Error):
    """Raised when an input CSV contains no records."""


class InvalidColumnError(Task24Error):
    """Raised when required columns are missing."""


class DuplicateDataError(Task24Error):
    """Raised when duplicate records are detected."""


# -------------------------------------------------------------------------
# Validation Exceptions
# -------------------------------------------------------------------------

class ValidationError(Task24Error):
    """Raised when validation fails."""


class InvalidMatchScoreError(Task24Error):
    """Raised when match score is outside the valid range."""


class MissingExplanationError(Task24Error):
    """Raised when recommendation reason is missing."""


# -------------------------------------------------------------------------
# Fairness Exceptions
# -------------------------------------------------------------------------

class FairnessError(Task24Error):
    """Raised when fairness audit cannot be completed."""


class ProtectedAttributeMissingError(FairnessError):
    """Raised when the protected attribute (e.g. gender) is absent."""


# -------------------------------------------------------------------------
# Metrics Exceptions
# -------------------------------------------------------------------------

class MetricsError(Task24Error):
    """Raised when performance metrics cannot be calculated."""


# -------------------------------------------------------------------------
# Model Exceptions
# -------------------------------------------------------------------------

class ModelLoadError(Task24Error):
    """Raised when the recommendation model cannot be loaded."""


class ModelSignOffError(Task24Error):
    """Raised when the model fails launch approval."""


# -------------------------------------------------------------------------
# Launch Exceptions
# -------------------------------------------------------------------------

class LaunchCheckError(Task24Error):
    """Raised when launch readiness checks fail."""