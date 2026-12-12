from supabase import Client


def add_user_login_history(
    client: Client,
    user_id: str,
    hospital_id: str,
    event_type: str,
    display_name: str | None = None,
    session_id: str | None = None,
    ip_address: str | None = None,
    user_agent: str | None = None,
):
    print("insert user_login_history")

    history = {
        "user_id": user_id,
        "hospital_id": hospital_id,
        "display_name": display_name,
        "session_id": session_id,
        "event_type": event_type,
        "ip_address": ip_address,
        "user_agent": user_agent,
    }

    history = {
        k: v
        for k, v in history.items()
        if v is not None
    }

    response = (
        client
        .table("user_login_histories")
        .insert(history)
        .execute()
    )

    return response.data[0]