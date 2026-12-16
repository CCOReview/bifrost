def success_streak(codes: list[int]) -> int:
    """Count consecutive successes at the end of a run."""
    count = 0
    for code in reversed(codes):
        if not 200 <= code < 300:
            break
        count += 1
    return count
