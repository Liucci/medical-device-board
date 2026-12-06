import {
    LoginFrontType,
    LoginBackType,
    MfaVerifyFrontType,
    MfaVerifyBackType
} from "../types/authTypes"


// Login
export const toLoginRequest = (
    data: LoginFrontType
): LoginBackType => ({
    email: data.email,
    password: data.password
})


// MFA Verify
export const toMfaVerifyRequest = (
    data: MfaVerifyFrontType
): MfaVerifyBackType => ({
    otp: data.otp
})