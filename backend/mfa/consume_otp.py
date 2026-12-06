from supabase import Client


def consume_otp(client: Client, challenge_id: str):
    print("consume_otp")

    response = (
        client
        .table("otp_challenges")
        .update({
            "used": True
        })
        .eq("id", challenge_id)
        .eq("used", False)
        .execute()
    )

    return response.data