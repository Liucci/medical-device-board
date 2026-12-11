from supabase import Client


def update_otp_try_count(
    client: Client,
    user_id: str,
    try_count: int,
):
    print("update_otp_try_count")

    response = (
        client
        .table("users")
        .update({
            "otp_try_count": try_count
        })
        .eq("id", user_id)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]