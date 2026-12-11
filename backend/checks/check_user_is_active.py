from typing import Protocol


class UserActiveCheckTarget(Protocol):
    is_active: bool

#Protocol を使うことで、FetchCurrentUserResponse と MfaLoginUser の両方を受け取れる
def check_user_is_active(user: UserActiveCheckTarget) -> bool:
    print("check_user_is_active")

    return user.is_active is True