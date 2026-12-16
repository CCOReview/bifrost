def median_ms(samples: list[int]) -> float | None:
    """Compute median latency without mutating samples."""
    if not samples:
        return None
    values = sorted(samples)
    mid = len(values) // 2
    return (values[mid] + values[(len(values) - 1) // 2]) / 2
