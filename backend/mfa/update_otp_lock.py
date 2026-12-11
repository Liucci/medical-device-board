from supabase import Client


# 再送信上限・認証失敗上限を超えた場合、またはロック解除時に users.otp_lock_until を更新する
def update_otp_lock(
    client: Client,
    user_id: str,
    lock_until: str | None,
):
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

    if not response.data:
        return None

    return response.data[0]