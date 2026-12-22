from functools import wraps
from django.http import JsonResponse
from .models import APIKey


def require_api_key(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        # Expects header: "Authorization: Api-Key <prefix>.<secret>"
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return JsonResponse({"error": "Missing or malformed API key"}, status=401)

        raw_key = auth_header.split(" ", 1)[1].strip()
        if "." not in raw_key:
            return JsonResponse({"error": "Invalid API key format"}, status=401)

        prefix = raw_key.split(".", 1)[0]
        try:
            api_key = APIKey.objects.get(prefix=prefix, active=True)
        except APIKey.DoesNotExist:
            return JsonResponse({"error": "Invalid API key"}, status=401)

        if not api_key.is_valid(raw_key):
            return JsonResponse({"error": "Invalid API key"}, status=401)

        request.api_key = api_key
        return view_func(request, *args, **kwargs)

    return _wrapped_view
