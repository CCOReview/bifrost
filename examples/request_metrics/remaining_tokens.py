def remaining_tokens(budget: int, used: int) -> int:
    """Clamp the available token count at zero."""
    return max(0, budget - max(used, 0))
