class LimitExceededError(Exception):
    """Raised when a check-in would reach the blocked threshold."""
    pass   