from datetime import datetime, timezone

from schemas.user_schemas import MfaLoginUser


# userがlock中か判定
# True がロック中、False がロックされていない状態
def check_user_is_locked(user: MfaLoginUser) -> bool:
    print("check_user_is_locked")

    if user.otp_lock_until is None:
        return False

    lock_until = user.otp_lock_until
    if lock_until.tzinfo is None:
        lock_until = lock_until.replace(tzinfo=timezone.utc)

    return lock_until > datetime.now(timezone.utc)