from supabase import Client

from schemas.user_schemas import MfaLoginUser


def fetch_user_for_mfa(client: Client, email: str) -> MfaLoginUser | None:
    print("fetch_user_for_mfa")

    response = (
        client
        .table("users")
        .select("id, email, hospital_id, is_active, otp_try_count, otp_lock_until")
        .eq("email", email)
        .execute()
    )

    if not response.data:
        return None

    return MfaLoginUser(**response.data[0])