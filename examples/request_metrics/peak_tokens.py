def peak_tokens(counts: list[int]) -> int:
    """Find the highest token usage for one request."""
    return max(0, max(counts, default=0))
