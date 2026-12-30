"""Track the latest reading loaded for each measure."""


def next_watermarks(current: dict[str, str], rows: list[dict]) -> dict[str, str]:
    """Return the new watermark for each measure after loading `rows`.

    Times are ISO strings in UTC. A watermark never moves backwards, and a
    measure with no new rows keeps the one it has.
    """
    raise NotImplementedError("Milestone 3")
