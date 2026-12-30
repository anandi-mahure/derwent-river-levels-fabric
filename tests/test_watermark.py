import pytest

from river_levels.watermark import next_watermarks

todo = pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="Milestone 3")


def row(measure, time):
    return {"measure_id": measure, "reading_at": time, "value": 0.5}


@todo
def test_moves_to_the_latest_reading_in_any_order():
    rows = [row("a", "2026-12-01T09:30:00Z"), row("a", "2026-12-01T09:00:00Z")]
    assert next_watermarks({}, rows) == {"a": "2026-12-01T09:30:00Z"}


@todo
def test_never_moves_backwards():
    current = {"a": "2026-12-01T10:00:00Z"}
    assert next_watermarks(current, [row("a", "2026-12-01T09:00:00Z")]) == current


@todo
def test_quiet_measure_keeps_its_watermark():
    current = {"a": "2026-12-01T09:00:00Z", "b": "2026-11-30T09:00:00Z"}
    result = next_watermarks(current, [row("a", "2026-12-01T09:15:00Z")])
    assert result == {"a": "2026-12-01T09:15:00Z", "b": "2026-11-30T09:00:00Z"}
