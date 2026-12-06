from schemas.session_schemas import BackendSession, PendingMfaSession
from session.session import sessions


def update_session(
    session_id: str,
    session: BackendSession | PendingMfaSession,
) -> None:
    """
    Backend Sessionを更新する。
    """
    sessions[session_id] = session