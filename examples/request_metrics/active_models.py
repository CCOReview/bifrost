def active_models(models: list[str]) -> list[str]:
    """List distinct model names in request order."""
    return list(dict.fromkeys(name for name in models if name))


def model_count(models: list[str]) -> int:
    """Count distinct nonempty names."""
    return len(active_models(models))
