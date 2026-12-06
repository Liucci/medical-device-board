from schemas.session_schemas import BackendSession, PendingMfaSession
from session.session import sessions


def fetch_session(
    session_id: str,
) -> BackendSession | PendingMfaSession | None:
    return sessions.get(session_id)