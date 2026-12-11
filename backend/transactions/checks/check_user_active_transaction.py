from fastapi import HTTPException

from schemas.user_schemas import MfaLoginUser
from checks.check_user_is_active import check_user_is_active
from checks.check_user_is_locked import check_user_is_locked
from checks.check_hospital_is_active import check_hospital_is_active


# userとhospital情報から有効性を判定
# 有効時は素通りし何も返さない
def check_user_active_transaction(
    user: MfaLoginUser,
    hospital: dict,
):
    print("check_user_active_transaction")

    # user有効性判定
    if not check_user_is_active(user):
        raise HTTPException(
            status_code=403,
            detail="User is inactive",
        )

    # OTPロック判定
    if check_user_is_locked(user):
        raise HTTPException(
            status_code=403,
            detail="Login is temporarily locked",
        )

    # hospital有効性判定
    if not check_hospital_is_active(hospital):
        raise HTTPException(
            status_code=403,
            detail="Hospital is inactive",
        )