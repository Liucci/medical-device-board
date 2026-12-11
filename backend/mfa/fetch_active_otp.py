from supabase import Client


def fetch_active_otp(client: Client, user_id: str):
    print("fetch_active_otp")

    response = (
        client
        .table("otp_challenges")
        .select("*")
        .eq("user_id", user_id)
        .eq("used", False)
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]