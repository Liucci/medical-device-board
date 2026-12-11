from datetime import datetime, timedelta, timezone
import hmac

from fastapi import HTTPException
from supabase import Client

from schemas.user_schemas import MfaLoginUser
from mfa.fetch_active_otp import fetch_active_otp
from mfa.consume_otp import consume_otp
from mfa.hash_otp import hash_otp
from mfa.update_otp_try_count import update_otp_try_count
from mfa.update_otp_lock import update_otp_lock


def verify_otp_transaction(
    client: Client,
    user: MfaLoginUser,
    otp: str,
):
    print("verify_otp_transaction")

    now = datetime.now(timezone.utc)

    # 未使用のOTP Challengeを取得
    challenge = fetch_active_otp(client, user.id)
    if not challenge:
        raise HTTPException(
            status_code=400,
            detail="OTP challenge not found",
        )



    # 有効期限を確認
    expires_at = datetime.fromisoformat(
        challenge["expires_at"].replace("Z", "+00:00")
    )
    if expires_at <= now:
        raise HTTPException(
            status_code=400,
            detail="OTP expired",
        )

    # OTPをハッシュ化して照合
    input_hash = hash_otp(user.id, otp)
    if not hmac.compare_digest(input_hash, challenge["otp_hash"]):
        # ロック期間終了後の再試行なら 0 から数え直す
        base_try_count = 0 if user.otp_lock_until is not None else user.otp_try_count
        try_count = base_try_count + 1

        update_otp_try_count(client, user.id, try_count)

        if try_count >= 3:
            lock_until = now + timedelta(minutes=60)
            update_otp_lock(client, user.id, lock_until.isoformat())
            raise HTTPException(
                status_code=403,
                detail="Login is temporarily locked",
            )

        raise HTTPException(
            status_code=400,
            detail="Invalid OTP",
        )
    # Challengeを原子的に使用済みにする
    consumed = consume_otp(client, challenge["id"])
    if not consumed:
        raise HTTPException(
            status_code=400,
            detail="OTP challenge already used",
        )