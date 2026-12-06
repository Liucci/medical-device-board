
from supabase import Client


def fetch_active_otp(client: Client, user_id: str):
    print("fetch_active_otp")

    response = (
        client
        .table("otp_challenges")
        .select("*")
        .eq("user_id", user_id)
        .eq("used", False)
        .maybe_single()
        .execute()
    )

    return response.data
