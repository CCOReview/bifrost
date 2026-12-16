def last_attempts(codes: list[int], count: int) -> list[int]:
    """Select the most recent attempts."""
    return codes[-count:] if count > 0 else []
