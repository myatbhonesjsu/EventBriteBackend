from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def health(request):
    return Response(
        {
            "status": "ok",
            "env": getattr(settings, "ENVIRONMENT", "unknown"),
            "version": getattr(settings, "API_VERSION", "unknown"),
        }
    )


def _error_payload(*, error_type: str, message: str, details=None):
    payload = {
        "error": {
            "type": error_type,
            "message": message,
            "details": details,
        }
    }
    if details is None:
        payload["error"].pop("details", None)
    return payload


@csrf_exempt
def api_404(request, exception):
    if not request.path.startswith("/api/"):
        return JsonResponse({"detail": "Not found."}, status=404)
    return JsonResponse(
        _error_payload(
            error_type="not_found",
            message="Not found.",
        ),
        status=404,
    )


@csrf_exempt
def api_500(request):
    if not request.path.startswith("/api/"):
        return JsonResponse({"detail": "Server error."}, status=500)
    return JsonResponse(
        _error_payload(
            error_type="server_error",
            message="Internal server error.",
        ),
        status=500,
    )
