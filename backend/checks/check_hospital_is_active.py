from typing import Any


# hospital idが有効か判定
def check_hospital_is_active(hospital: dict[str, Any] | None) -> bool:
    print("check_hospital_is_active")

    if not hospital:
        return False

    return hospital.get("is_active") is True