
from supabase import Client


def add_otp(
                client: Client,
                user_id: str,
                otp_hash: str,
                expires_at: str,
                resend_count: int = 0
            ):
    print("add_otp")

    response = (
        client
        .table("otp_challenges")
        .insert({
            "user_id": user_id,
            "otp_hash": otp_hash,
            "expires_at": expires_at,
            "resend_count": resend_count
        })
        .execute()
    )

    return response.data[0]
