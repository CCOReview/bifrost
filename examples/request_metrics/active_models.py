def active_models(models: list[str]) -> list[str]:
    """List distinct model names in request order."""
    return list(dict.fromkeys(name for name in models if name))
