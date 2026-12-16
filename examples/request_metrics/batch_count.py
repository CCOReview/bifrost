def batch_count(requests: int, size: int) -> int:
    """Count nonempty batches for a request total."""
    if size <= 0 or requests < 0:
        raise ValueError("invalid batch dimensions")
    return (requests + size - 1) // size
