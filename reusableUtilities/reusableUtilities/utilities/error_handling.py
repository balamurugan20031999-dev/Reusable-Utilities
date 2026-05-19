# core/utils/error_handler.py

from django.core.exceptions import ValidationError
from rest_framework.views import exception_handler
from rest_framework import status

from .responses import error_response
from .exception import APIException


def custom_exception_handler(exc, context):
    """
    Centralized exception handler for all APIs.
    """
    # Custom API exception
    if isinstance(exc, APIException):
        return error_response(
            message=exc.message,
            errors=exc.errors,
            status_code=exc.status_code,
        )

    # Django validation error
    if isinstance(exc, ValidationError):
        return error_response(
            message="Validation error",
            errors=exc.message_dict if hasattr(exc, "message_dict") else exc.messages,
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    # Default DRF handler
    response = exception_handler(exc, context)
    if response:
        return error_response(
            message="Request failed",
            errors=response.data,
            status_code=response.status_code,
        )

    # Unhandled exception
    return error_response(
        message="Internal server error",
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
