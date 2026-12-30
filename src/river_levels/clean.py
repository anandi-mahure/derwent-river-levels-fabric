"""Cleaning rules for readings, as PySpark DataFrame functions."""

from datetime import datetime

from pyspark.sql import DataFrame


def deduplicate(readings: DataFrame) -> DataFrame:
    """Keep one row per measure and time: the one with the latest loaded_at."""
    raise NotImplementedError("Milestone 2")


def split_valid(readings: DataFrame, run_at: datetime) -> tuple[DataFrame, DataFrame]:
    """Return (valid, rejected). Rejected rows gain a `reason` column.

    The rules are in docs/data-model.md.
    """
    raise NotImplementedError("Milestone 2")
