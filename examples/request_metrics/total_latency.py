def total_latency(samples: list[int]) -> int:
    """Sum valid latency measurements."""
    return sum(ms for ms in samples if ms >= 0)
