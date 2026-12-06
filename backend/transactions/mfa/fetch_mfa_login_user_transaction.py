
from datetime import datetime, timezone

from users.fetch_user_for_mfa import fetch_user_for_mfa
from hospitals.fetch_hospital import fetch_hospital
from supabase import Client

#mfa login時にuser statusとhospital statusをチェックしuser情報が無効か停止かなどをチェックする
def fetch_mfa_login_user_transaction(client: Client, email: str):
    print("fetch_mfa_login_user_transaction")

    user = fetch_user_for_mfa(client, email)
    if not user:
        return None

    if not user["is_active"]:
        return None

    if user["otp_try_count"] >= 3:
        return None

    otp_lock_until = user["otp_lock_until"]
    if otp_lock_until:
        lock_until = datetime.fromisoformat(
            otp_lock_until.replace("Z", "+00:00")
        )
        if lock_until > datetime.now(timezone.utc):
            return None

    hospital = fetch_hospital(client, user["hospital_id"])
    if not hospital["is_active"]:
        return None

    return user
