from urllib.parse import parse_qs, urlparse

import pytest

from river_levels.ingest import TruncatedResponseError, parse_readings, readings_url

todo = pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="Milestone 1")

MATLOCK = "4011-level-stage-i-15_min-mASD"


@todo
def test_url_points_at_one_station():
    url = urlparse(readings_url("4011"))
    assert url.netloc == "environment.data.gov.uk"
    assert url.path == "/flood-monitoring/id/stations/4011/readings"


@todo
def test_first_load_has_no_since():
    query = parse_qs(urlparse(readings_url("4011")).query, keep_blank_values=True)
    assert "since" not in query
    assert query["_limit"] == ["10000"]
    assert "_sorted" in query


@todo
def test_later_load_asks_only_for_new_readings():
    query = parse_qs(urlparse(readings_url("4011", since="2026-12-01T09:30:00Z")).query)
    assert query["since"] == ["2026-12-01T09:30:00Z"]


@todo
def test_measure_link_becomes_an_id(payload):
    rows = parse_readings(payload)
    assert len(rows) == 3
    assert rows[0] == {"measure_id": MATLOCK, "reading_at": "2026-12-01T09:30:00Z", "value": 0.52}


@todo
def test_missing_value_is_none_and_zero_stays_zero(payload):
    assert [row["value"] for row in parse_readings(payload)] == [0.52, None, 0.0]


@todo
def test_empty_response_gives_no_rows():
    assert parse_readings({"items": []}) == []


@todo
def test_full_page_stops_the_run(payload):
    with pytest.raises(TruncatedResponseError):
        parse_readings(payload, limit=3)
