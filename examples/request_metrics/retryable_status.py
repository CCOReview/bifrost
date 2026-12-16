def retryable_status(code: int) -> bool:
    """Recognize throttling and server errors."""
    return code == 429 or 500 <= code < 600
