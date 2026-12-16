def first_success(codes: list[int]) -> int | None:
    """Find the first successful attempt index."""
    return next((i for i, code in enumerate(codes) if 200 <= code < 300), None)
