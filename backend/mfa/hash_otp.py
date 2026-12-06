
import os
import hmac
import hashlib


def hash_otp(user_id: str, otp: str):
    print("hash_otp")

    secret = os.getenv("MFA_OTP_SECRET")
    if not secret:
        raise RuntimeError("MFA_OTP_SECRET is not configured")

    message = f"{user_id}:{otp}".encode("utf-8")

    return hmac.new(
        secret.encode("utf-8"),
        message,
        hashlib.sha256
    ).hexdigest()
