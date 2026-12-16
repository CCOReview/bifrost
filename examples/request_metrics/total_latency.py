def total_latency(samples: list[int]) -> int:
    """Sum valid latency measurements."""
    return sum(ms for ms in samples if ms >= 0)


def total_seconds(samples: list[int]) -> float:
    """Sum valid latencies in seconds."""
    return total_latency(samples) / 1000
