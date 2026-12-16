def retryable_status(code: int) -> bool:
    """Recognize throttling and server errors."""
    return code == 429 or 500 <= code < 600


def retry_count(codes: list[int]) -> int:
    """Count throttling and server errors."""
    return sum(retryable_status(code) for code in codes)
