"""
Custom exceptions for better error handling
"""


class CineMatchBaseException(Exception):
    """Base exception for all CineMatch errors"""
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class CineMatchError(CineMatchBaseException):
    """Base exception for CineMatch application (legacy compatibility)"""
    pass


class ValidationError(CineMatchBaseException):
    """Raised when input validation fails"""
    def __init__(self, message: str):
        super().__init__(message, status_code=400)


class DatabaseError(CineMatchBaseException):
    """Database operation errors"""
    def __init__(self, message: str):
        super().__init__(message, status_code=500)


class TMDbAPIError(CineMatchBaseException):
    """TMDb API related errors"""
    def __init__(self, message: str, status_code: int = 503):
        super().__init__(message, status_code)


class RecommenderError(CineMatchBaseException):
    """Raised when recommendation engine fails"""
    def __init__(self, message: str):
        super().__init__(message, status_code=500)


class ResourceNotFoundError(CineMatchBaseException):
    """Raised when requested resource doesn't exist"""
    def __init__(self, resource: str, identifier: str):
        message = f"{resource} with identifier '{identifier}' not found"
        super().__init__(message, status_code=404)


class RateLimitError(CineMatchBaseException):
    """Raised when rate limit is exceeded"""
    def __init__(self, message: str = "Rate limit exceeded. Please try again later."):
        super().__init__(message, status_code=429)


class AuthenticationError(CineMatchBaseException):
    """Raised when authentication fails"""
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, status_code=401)


class ValidationError(CineMatchError):
    """Input validation errors"""
    pass


class RecommenderError(CineMatchError):
    """Recommendation system errors"""
    pass


class ChatServiceError(CineMatchError):
    """Chat service errors"""
    pass
