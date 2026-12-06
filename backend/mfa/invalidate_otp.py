
from supabase import Client

#未使用のOTP challengeをすべて無効化するCRUD
def invalidate_otp(client: Client, user_id: str):
    print("invalidate_otp")

    response = (
        client
        .table("otp_challenges")
        .update({
            "used": True
        })
        .eq("user_id", user_id)
        .eq("used", False)
        .execute()
    )

    return response.data
