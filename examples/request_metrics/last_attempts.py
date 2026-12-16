def last_attempts(codes: list[int], count: int) -> list[int]:
    """Select the most recent attempts."""
    return codes[-count:] if count > 0 else []


def latest_status(codes: list[int]) -> int | None:
    """Read the latest available status code."""
    last = last_attempts(codes, 1)
    return last[0] if last else None
