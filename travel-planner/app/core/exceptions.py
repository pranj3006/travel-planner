from http import HTTPStatus
from app.core.error_codes import ErrorCode


class AppException(Exception):
    def __init__(
        self,
        message: str,
        error_code: ErrorCode,
        status_code: int = HTTPStatus.BAD_REQUEST,
        details: dict | None = None,
    ):
        self.message = message
        self.error_code = error_code
        self.status_code = status_code

        super().__init__(message)


class ResourceNotFoundException(AppException):
    def __init__(self, message: str):
        super().__init__(
            message=message,
            error_code=ErrorCode.RESOURCE_NOT_FOUND,
            status_code=HTTPStatus.NOT_FOUND,
        )


class ValidationException(AppException):

    def __init__(self, message: str):
        super().__init__(
            message=message,
            error_code=ErrorCode.VALIDATION_ERROR,
            status_code=HTTPStatus.BAD_REQUEST,
        )


class BusinessRuleException(AppException):

    def __init__(self, message: str):
        super().__init__(
            message=message,
            error_code=ErrorCode.BUSINESS_RULE_ERROR,
            status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
        )


class DatabaseException(AppException):

    def __init__(self, message: str):
        super().__init__(
            message=message,
            error_code=ErrorCode.DATABASE_ERROR,
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )

class LLMServiceError(AppException):
    """Raised when an LLM operation fails."""
    def __init__(self, message: str):
        super().__init__(
            message=message,
            error_code=ErrorCode.LLM_SERVICE_ERROR,
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
        )