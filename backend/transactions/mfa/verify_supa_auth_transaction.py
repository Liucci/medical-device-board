from fastapi import HTTPException

from auth.login import login_user
from schemas.session_schemas import PendingMfaSession

#supa authの認証の合否を判定
def verify_supa_auth_transaction(
    pending_session: PendingMfaSession,
):
    print("verify_supa_auth_transaction")

    try:
        auth_response = login_user(
            email=pending_session.email,
            password=pending_session.password,
        )
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Authentication failed",
        )

    if (
        not auth_response.user
        or not auth_response.session
        or auth_response.user.id != pending_session.user_id
    ):
        raise HTTPException(
            status_code=401,
            detail="Authentication failed",
        )

    return auth_response.session