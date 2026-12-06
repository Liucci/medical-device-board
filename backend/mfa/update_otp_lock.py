
from supabase import Client

#再送信上限を超えた場合、users.otp_lock_until を更新する
def update_otp_lock(client: Client, user_id: str, lock_until: str):
    print("update_otp_lock")

    response = (
        client
        .table("users")
        .update({
            "otp_lock_until": lock_until
        })
        .eq("id", user_id)
        .execute()
    )

    return response.data[0]
