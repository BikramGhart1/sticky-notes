from django.core.exceptions import PermissionDenied as DjangoPermissionDenied
from django.http import Http404
from rest_framework import exceptions
from rest_framework.views import exception_handler


def api_exception_handler(exc, context):
    if isinstance(exc, Http404):
        exc = exceptions.NotFound()
    elif isinstance(exc, DjangoPermissionDenied):
        exc = exceptions.PermissionDenied()

    response = exception_handler(exc, context)
    if response is None:
        return None

    codes = exc.get_codes() if hasattr(exc, "get_codes") else None
    code = codes if isinstance(codes, str) else "validation_error"
    if isinstance(exc, exceptions.AuthenticationFailed):
        code = "invalid_credentials"

    error = {"code": code, "message": ""}

    if isinstance(exc, exceptions.ValidationError):
        data = response.data
        if isinstance(data, dict):
            non_field = data.pop("non_field_errors", [])
            error["fields"] = {
                k: [str(m) for m in v] if isinstance(v, list) else [str(v)]
                for k, v in data.items()
            }
            error["message"] = str(non_field[0]) if non_field else "Please fix the highlighted fields."
        else:
            error["message"] = str(data[0])
    else:
        error["message"] = str(exc.detail)
        if isinstance(exc, exceptions.Throttled) and exc.wait is not None:
            error["retry_after"] = int(exc.wait) + 1

    response.data = {"error": error}
    return response