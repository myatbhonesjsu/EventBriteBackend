from __future__ import annotations

from typing import Any

from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


def _first_code(codes: Any) -> str | None:
    if isinstance(codes, str):
        return codes
    if isinstance(codes, list) and codes:
        return _first_code(codes[0])
    if isinstance(codes, dict) and codes:
        return _first_code(next(iter(codes.values())))
    return None


def custom_exception_handler(exc, context):
    """
    Wrap DRF exceptions in a consistent JSON error format:

    {
      "error": {
        "type": "<exception_class_or_code>",
        "message": "<human message>",
        "details": <field errors or extra>
      }
    }
    """
    response = drf_exception_handler(exc, context)
    if response is None:
        return None

    data = response.data
    message = None
    details = None

    # Most DRF exceptions use {"detail": "..."}; validation errors use field dicts/lists.
    if isinstance(data, dict) and "detail" in data and len(data) == 1:
        message = data.get("detail")
    else:
        details = data
        message = "Request failed."

    error_type = exc.__class__.__name__
    if hasattr(exc, "get_codes"):
        try:
            code = _first_code(exc.get_codes())
            if code:
                error_type = code
        except Exception:
            pass

    response.data = {
        "error": {
            "type": str(error_type),
            "message": str(message),
            "details": details,
        }
    }
    if details is None:
        response.data["error"].pop("details", None)

    return response

