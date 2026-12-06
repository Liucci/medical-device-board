
from datetime import datetime, timedelta, timezone
import hmac

from fastapi import HTTPException
from supabase import Client

from mfa.fetch_active_otp import fetch_active_otp
from mfa.consume_otp import consume_otp
from mfa.hash_otp import hash_otp
from mfa.update_otp_try_count import update_otp_try_count
from mfa.update_otp_lock import update_otp_lock
from auth.fetch_current_user import fetch_current_user


def verify_otp_transaction(
    client: Client,
    user_id: str,
    otp: str,
):
    print("verify_otp_transaction")

    now = datetime.now(timezone.utc)

    # 未使用のOTP Challengeを取得
    challenge = fetch_active_otp(client, user_id)

    if not challenge:
        raise HTTPException(
            status_code=400,
            detail="OTP challenge not found",
        )

    # ユーザー情報を取得
    user = fetch_current_user(client, user_id)

    # Challengeを使用済みにする
    # 既に使用済みの場合は更新結果が空になる
    consumed = consume_otp(
        client,
        challenge["id"],
    )

    if not consumed:
        raise HTTPException(
            status_code=400,
            detail="OTP challenge already used",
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
    input_hash = hash_otp(user_id, otp)

    if not hmac.compare_digest(
        input_hash,
        challenge["otp_hash"],
    ):

        # 認証失敗回数を加算
        try_count = (user["otp_try_count"] or 0) + 1

        update_otp_try_count(
            client,
            user_id,
            try_count,
        )

        # 3回失敗した場合は60分ロック
        if try_count >= 3:
            lock_until = now + timedelta(minutes=60)

            update_otp_lock(
                client,
                user_id,
                lock_until.isoformat(),
            )

            raise HTTPException(
                status_code=403,
                detail="Login is temporarily locked",
            )

        raise HTTPException(
            status_code=400,
            detail="Invalid OTP",
        )

    # OTP認証成功：失敗回数をリセット
    update_otp_try_count(
        client,
        user_id,
        0,
    )

    return user
