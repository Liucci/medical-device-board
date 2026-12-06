
from supabase import Client


def fetch_user_for_mfa(client: Client, email: str):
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

    return response.data[0]
