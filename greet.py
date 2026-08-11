def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    name = name.strip()
    if not name:
        return "Hello, there!"
    return f"Hello, {name}!"
