import os
from fastapi import Response

APP_ENV = os.getenv("APP_ENV", "development")


def set_session_cookie(response: Response, session_id: str):
    if APP_ENV == "development":
        response.set_cookie(
            key="session_id",
            value=session_id,
            httponly=True,
            secure=False,
            samesite="lax",
            path="/",
        )
    else:
        response.set_cookie(
            key="session_id",
            value=session_id,
            httponly=True,
            secure=True,
            samesite="none",
            path="/",
        )

