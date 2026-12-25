"""Project-wide exception types."""


class UAIError(Exception):
    """Base exception for expected UAI runtime errors."""


class ConfigurationError(UAIError):
    """Raised when runtime configuration is invalid."""


class ModuleUnavailableError(UAIError):
    """Raised when a requested module has not been implemented."""
