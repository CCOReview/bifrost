def first_timeout(elapsed: list[int], limit: int) -> int | None:
    """Locate the first request that timed out."""
    return next((i for i, ms in enumerate(elapsed) if ms >= limit), None)
