"""
Application-wide custom exceptions and global exception handlers.
"""

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


# =====================================================================
# CUSTOM EXCEPTIONS
# =====================================================================

class CivicAssistException(Exception):
    """
    Base exception for all application-specific exceptions.
    """

    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class ClassificationError(CivicAssistException):
    """
    Raised when the LLM fails to classify or extract complaint details.
    """

    pass


class ImageUploadError(CivicAssistException):
    """
    Raised when an uploaded image cannot be processed.
    """

    pass


class ComplaintCreationError(CivicAssistException):
    """
    Raised when complaint creation fails.
    """

    pass


class DatabaseError(CivicAssistException):
    """
    Raised for database-related failures.
    """

    pass


# =====================================================================
# EXCEPTION HANDLERS
# =====================================================================

def register_exception_handlers(app: FastAPI) -> None:
    """
    Register all application-wide exception handlers.
    """

    @app.exception_handler(CivicAssistException)
    async def civic_assist_exception_handler(
        request: Request,
        exc: CivicAssistException,
    ):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": exc.message,
                "error_type": exc.__class__.__name__,
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "success": False,
                "error": "Request validation failed.",
                "details": exc.errors(),
            },
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request,
        exc: Exception,
    ):
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "success": False,
                "error": "An unexpected internal server error occurred.",
            },
        )