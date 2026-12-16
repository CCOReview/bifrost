def response_class(code: int) -> str | None:
    """Group valid HTTP responses by status class."""
    return f"{code // 100}xx" if 100 <= code < 600 else None


def status_counts(codes: list[int]) -> dict[str, int]:
    """Summarize recognized response classes."""
    counts: dict[str, int] = {}
    for code in codes:
        group = response_class(code)
        if group is not None:
            counts[group] = counts.get(group, 0) + 1
    return counts
