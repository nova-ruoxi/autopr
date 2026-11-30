def add(a, b):
    """Add two numbers."""
    return a + b


def divide(a, b):
    """Divide a by b, raising on zero rather than returning inf."""
    if b == 0:
        raise ZeroDivisionError("b must be non-zero")
    return a / b
