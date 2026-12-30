"""Build API requests and read API responses. No network calls here."""

BASE_URL = "https://environment.data.gov.uk/flood-monitoring"
MAX_ROWS = 10_000


class TruncatedResponseError(Exception):
    """The response filled the row limit, so readings may be missing."""


def readings_url(station: str, since: str | None = None, limit: int = MAX_ROWS) -> str:
    """Return the readings URL for one station.

    `since` is an ISO time in UTC. Leave it out for a first, full load.
    """
    raise NotImplementedError("Milestone 1")


def parse_readings(payload: dict, limit: int = MAX_ROWS) -> list[dict]:
    """Turn one API response into rows of measure_id, reading_at and value.

    measure_id is the last part of the measure link. value is None when the
    API leaves it out. Raises TruncatedResponseError if the limit was reached.
    """
    raise NotImplementedError("Milestone 1")
