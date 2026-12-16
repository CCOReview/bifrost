def failure_rate(failed: int, total: int) -> float | None:
    """Compute the fraction of failed requests."""
    if not 0 <= failed <= total or total == 0:
        return None
    return failed / total
