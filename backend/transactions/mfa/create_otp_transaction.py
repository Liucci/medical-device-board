
from datetime import datetime, timedelta, timezone

from mfa.generate_otp import generate_otp
from mfa.hash_otp import hash_otp
from mfa.invalidate_otp import invalidate_otp
from mfa.add_otp import add_otp
from mfa.send_mfa_otp_mail import send_mfa_otp_mail


def create_otp_transaction(client, user):
    print("create_otp_transaction")

    otp = generate_otp()
    otp_hash = hash_otp(user["id"], otp)
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=10)

    # 既存の未使用OTPを無効化
    invalidate_otp(client, user["id"])

    # 新しいOTPをDBに登録
    challenge = add_otp(
        client=client,
        user_id=user["id"],
        otp_hash=otp_hash,
        expires_at=expires_at.isoformat(),
        resend_count=0
    )

    try:
        # OTPメール送信
        send_mfa_otp_mail(user["email"], otp)
    except Exception:
        # メール送信失敗時は発行したOTPを無効化
        invalidate_otp(client, user["id"])
        raise

    return challenge
