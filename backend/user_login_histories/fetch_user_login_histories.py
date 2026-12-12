from supabase import Client


def fetch_user_login_histories(
    client: Client,
    hospital_id: str,
):
    print("fetch_user_login_histories")

    response = (
        client
        .table("user_login_histories")
        .select("*")
        .eq("hospital_id", hospital_id)
        .order("created_at", desc=True)
        .execute()
    )

    return response.data