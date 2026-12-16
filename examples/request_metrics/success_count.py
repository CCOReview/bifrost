def success_count(codes: list[int]) -> int:
    """Count successful HTTP statuses."""
    return sum(200 <= code < 300 for code in codes)
