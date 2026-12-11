from supabase import Client

#/login 再試行時に直前の resend_count を引き継ぐため、
# used の状態にかかわらず最新のチャレンジを1件取得
def fetch_latest_otp(client: Client, user_id: str):
    print("fetch_latest_otp")

    response = (
        client
        .table("otp_challenges")
        .select("*")
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]