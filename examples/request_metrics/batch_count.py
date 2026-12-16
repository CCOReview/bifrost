def batch_count(requests: int, size: int) -> int:
    """Count nonempty batches for a request total."""
    if size <= 0 or requests < 0:
        raise ValueError("invalid batch dimensions")
    return (requests + size - 1) // size


def unused_slots(requests: int, size: int) -> int:
    """Count empty slots in the final batch."""
    return batch_count(requests, size) * size - requests
