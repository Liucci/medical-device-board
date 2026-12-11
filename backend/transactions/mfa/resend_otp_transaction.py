from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from supabase import Client

from schemas.user_schemas import MfaLoginUser
from mfa.fetch_active_otp import fetch_active_otp
from mfa.invalidate_otp import invalidate_otp
from mfa.generate_otp import generate_otp
from mfa.hash_otp import hash_otp
from mfa.add_otp import add_otp
from mfa.update_otp_lock import update_otp_lock
from mfa.send_mfa_otp_mail import send_mfa_otp_mail


def resend_otp_transaction(client: Client, user: MfaLoginUser):
    print("resend_otp_transaction")

    now = datetime.now(timezone.utc)

    # 現在のOTP challengeを取得
    current_otp = fetch_active_otp(client, user.id)
    if not current_otp:
        raise HTTPException(status_code=400, detail="OTP challenge not found")

    # 再送信間隔を確認（2秒未満は拒否）
    created_at = datetime.fromisoformat(
        current_otp["created_at"].replace("Z", "+00:00")
    )

    if now - created_at < timedelta(seconds=2):
        raise HTTPException(status_code=429, detail="Please wait before resending")

    # 再送信上限を確認
    resend_count = current_otp["resend_count"]

    if resend_count >= 3:
        lock_until = now + timedelta(minutes=60)

        invalidate_otp(client, user.id)
        update_otp_lock(
            client,
            user.id,
            lock_until.isoformat(),
        )

        raise HTTPException(
            status_code=403,
            detail="Login is temporarily locked",
        )

    # 新しいOTPを生成
    otp = generate_otp()
    otp_hash = hash_otp(user.id, otp)
    expires_at = now + timedelta(minutes=10)

    # 古いOTPを無効化
    invalidate_otp(client, user.id)

    # 新しいchallengeを登録
    challenge = add_otp(
        client=client,
        user_id=user.id,
        otp_hash=otp_hash,
        expires_at=expires_at.isoformat(),
        resend_count=resend_count + 1,
    )

    try:
        # OTPメール送信
        send_mfa_otp_mail(user.email, otp)
    except Exception:
        invalidate_otp(client, user.id)
        raise

    return challenge