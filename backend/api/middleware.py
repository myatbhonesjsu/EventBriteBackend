from __future__ import annotations

import logging
import time

from django.http import JsonResponse

logger = logging.getLogger("api")


class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.perf_counter()
        response = self.get_response(request)
        duration_ms = (time.perf_counter() - start) * 1000

        if request.path.startswith("/api/"):
            logger.info(
                "%s %s %s %.1fms",
                request.method,
                request.path,
                getattr(response, "status_code", "-"),
                duration_ms,
            )

        return response


class ApiExceptionMiddleware:
    """
    Ensure unhandled exceptions under /api/ return JSON instead of HTML.
    (Django's DEBUG pages are HTML; this keeps the API contract consistent.)
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            response = self.get_response(request)
        except Exception as exc:
            if not request.path.startswith("/api/"):
                raise

            logger.exception("Unhandled API exception")
            return JsonResponse(
                {
                    "error": {
                        "type": exc.__class__.__name__,
                        "message": "Internal server error.",
                    }
                },
                status=500,
            )

        if request.path.startswith("/api/") and getattr(response, "status_code", None) == 404:
            return JsonResponse(
                {
                    "error": {
                        "type": "not_found",
                        "message": "Not found.",
                    }
                },
                status=404,
            )

        return response

