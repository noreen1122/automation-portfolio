"""API-key check for our own endpoints and HMAC check for incoming webhooks."""
import hashlib
import hmac
import os
from fastapi import Header, HTTPException, status


def require_api_key(x_api_key: str = Header(default="")):
    expected = os.getenv("API_KEY", "")
    if not expected or not hmac.compare_digest(x_api_key, expected):
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED, "Invalid or missing API key"
        )


def verify_signature(raw_body: bytes, signature_header: str) -> bool:
    """Verify HMAC-SHA256 webhook signature (used in Day 5)."""
    secret = os.getenv("WEBHOOK_SECRET", "")
    if not secret or not signature_header:
        return False
    expected = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    provided = signature_header.removeprefix("sha256=").strip()
    return hmac.compare_digest(expected, provided)
