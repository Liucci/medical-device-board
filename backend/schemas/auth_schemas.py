from pydantic import BaseModel

class LoginRequest(BaseModel):
    email: str
    password: str

class MfaVerifyRequest(BaseModel):
    otp: str
class RefreshTokenRequest(BaseModel):
    refresh_token: str