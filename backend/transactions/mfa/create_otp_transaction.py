from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from supabase import Client

from schemas.user_schemas import MfaLoginUser
from mfa.generate_otp import generate_otp
from mfa.hash_otp import hash_otp
from mfa.fetch_active_otp import fetch_active_otp
from mfa.invalidate_otp import invalidate_otp
from mfa.add_otp import add_otp
from mfa.update_otp_lock import update_otp_lock
from mfa.send_mfa_otp_mail import send_mfa_otp_mail


def create_otp_transaction(client: Client, user: MfaLoginUser):
    print("create_otp_transaction")

    now = datetime.now(timezone.utc)

    # 同一user_idかつused=Falseのチャレンジがあればresend_countを引き継ぐ
    active_otp = fetch_active_otp(client, user.id)
    current_count = active_otp.get("resend_count", 0) if active_otp else 0

    if current_count >= 3:
        lock_until = now + timedelta(minutes=60)
        invalidate_otp(client, user.id)
        update_otp_lock(client, user.id, lock_until.isoformat())
        raise HTTPException(
            status_code=403,
            detail="Login is temporarily locked",
        )

    otp = generate_otp()
    otp_hash = hash_otp(user.id, otp)
    expires_at = now + timedelta(minutes=10)

    # 既存の未使用OTPを無効化
    invalidate_otp(client, user.id)

    # 新しいOTPをDBに登録（resend_countを+1）
    challenge = add_otp(
        client=client,
        user_id=user.id,
        otp_hash=otp_hash,
        expires_at=expires_at.isoformat(),
        resend_count=current_count + 1,
    )

    try:
        # OTPメール送信
        send_mfa_otp_mail(user.email, otp)
    except Exception:
        # メール送信失敗時は発行したOTPを無効化
        invalidate_otp(client, user.id)
        raise

    return challenge