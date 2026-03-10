import json

from django.utils.deprecation import MiddlewareMixin

from .models import AuditLog


class AuditEventMiddleware(MiddlewareMixin):
    """
    Captures security-relevant request activity for compliance visibility.

    Design notes:
    - Only API traffic is captured to avoid noise from admin/static traffic.
    - By default, safe methods (GET/HEAD/OPTIONS) are excluded.
    - Sensitive payload values are not persisted; only metadata is stored.
    """

    SAFE_METHODS = {"GET", "HEAD", "OPTIONS"}

    def process_response(self, request, response):
        path = getattr(request, "path", "")
        method = getattr(request, "method", "")

        if not path.startswith("/api/"):
            return response

        if method in self.SAFE_METHODS and not path.startswith("/api/v1/auth/"):
            return response

        actor = request.user if getattr(request, "user", None) and request.user.is_authenticated else None
        ip_address = self._extract_ip(request)

        metadata = {
            "method": method,
            "path": path,
            "status_code": response.status_code,
            "query": dict(request.GET),
        }

        # Parse a minimal and redacted body summary where possible.
        body_summary = self._extract_body_summary(request)
        if body_summary:
            metadata["body_summary"] = body_summary

        AuditLog.objects.create(
            actor=actor,
            action=f"HTTP_{method}",
            resource_type="api_endpoint",
            resource_id=path,
            metadata_json=metadata,
            ip_address=ip_address,
        )
        return response

    @staticmethod
    def _extract_ip(request):
        forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        return request.META.get("REMOTE_ADDR")

    @staticmethod
    def _extract_body_summary(request):
        if request.method in {"GET", "HEAD", "OPTIONS"}:
            return {}
        content_type = request.META.get("CONTENT_TYPE", "")
        if "application/json" not in content_type:
            return {"content_type": content_type, "note": "non-json body omitted"}

        try:
            payload = json.loads(request.body.decode("utf-8") or "{}")
        except (UnicodeDecodeError, json.JSONDecodeError):
            return {"note": "unparsable json body"}

        redacted = {}
        for key, value in payload.items():
            lowered = str(key).lower()
            if any(secret_word in lowered for secret_word in ["password", "token", "secret", "code"]):
                redacted[key] = "***redacted***"
            elif isinstance(value, (str, int, float, bool)):
                redacted[key] = value
            else:
                redacted[key] = f"<{type(value).__name__}>"
        return redacted
