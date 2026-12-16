def timeout_count(elapsed: list[int], limit: int) -> int:
    """Count requests at or above a timeout."""
    return sum(value >= limit for value in elapsed)
