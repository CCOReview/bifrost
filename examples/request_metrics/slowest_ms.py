def slowest_ms(samples: list[int]) -> int | None:
    """Find the longest nonnegative latency."""
    return max((ms for ms in samples if ms >= 0), default=None)


def is_slow(samples: list[int], threshold: int) -> bool:
    """Check whether the longest latency exceeds a threshold."""
    peak = slowest_ms(samples)
    return peak is not None and peak > threshold
