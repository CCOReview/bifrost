def missing_samples(samples: list[int | None]) -> int:
    """Count missing measurements while retaining zeroes."""
    return sum(value is None for value in samples)
