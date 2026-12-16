def slowest_ms(samples: list[int]) -> int | None:
    """Find the longest nonnegative latency."""
    return max((ms for ms in samples if ms >= 0), default=None)
