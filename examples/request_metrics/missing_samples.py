def missing_samples(samples: list[int | None]) -> int:
    """Count missing measurements while retaining zeroes."""
    return sum(value is None for value in samples)


def recorded_samples(samples: list[int | None]) -> int:
    """Count available samples including zero."""
    return len(samples) - missing_samples(samples)
