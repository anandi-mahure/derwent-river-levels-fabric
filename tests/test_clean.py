from datetime import datetime

import pytest

from river_levels.clean import deduplicate, split_valid

todo = pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="Milestone 2")

SCHEMA = "measure_id string, reading_at timestamp, value double, loaded_at timestamp"
NINE = datetime(2026, 12, 1, 9, 0)
TEN = datetime(2026, 12, 1, 10, 0)
ELEVEN = datetime(2026, 12, 1, 11, 0)


@todo
def test_latest_load_wins(spark):
    rows = [("a", NINE, 0.5, TEN), ("a", NINE, 0.6, ELEVEN)]
    result = deduplicate(spark.createDataFrame(rows, SCHEMA)).collect()
    assert [row.value for row in result] == [0.6]


@todo
def test_two_measures_at_the_same_time_are_both_kept(spark):
    rows = [("level", NINE, 0.5, TEN), ("flow", NINE, 900.0, TEN)]
    assert deduplicate(spark.createDataFrame(rows, SCHEMA)).count() == 2


@todo
def test_each_bad_row_has_a_reason(spark):
    rows = [("a", NINE, None, TEN), ("a", ELEVEN, 0.5, TEN), ("a", NINE, 0.5, TEN)]
    valid, rejected = split_valid(spark.createDataFrame(rows, SCHEMA), run_at=TEN)
    assert valid.count() == 1
    assert {row.reason for row in rejected.collect()} == {"missing_value", "future_reading"}


@todo
def test_zero_and_negative_levels_are_valid(spark):
    rows = [("a", NINE, 0.0, TEN), ("b", NINE, -0.1, TEN)]
    valid, rejected = split_valid(spark.createDataFrame(rows, SCHEMA), run_at=TEN)
    assert (valid.count(), rejected.count()) == (2, 0)


@todo
def test_no_row_is_lost_when_two_rules_fail(spark):
    rows = [("a", ELEVEN, None, TEN), ("a", NINE, 0.5, TEN)]
    valid, rejected = split_valid(spark.createDataFrame(rows, SCHEMA), run_at=TEN)
    assert (valid.count(), rejected.count()) == (1, 1)
