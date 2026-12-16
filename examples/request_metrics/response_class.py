def response_class(code: int) -> str | None:
    """Group valid HTTP responses by status class."""
    return f"{code // 100}xx" if 100 <= code < 600 else None
