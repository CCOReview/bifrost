def peak_tokens(counts: list[int]) -> int:
    """Find the highest token usage for one request."""
    return max(0, max(counts, default=0))


def fits_limit(counts: list[int], limit: int) -> bool:
    """Check that all token counts fit a nonnegative limit."""
    return peak_tokens(counts) <= limit
