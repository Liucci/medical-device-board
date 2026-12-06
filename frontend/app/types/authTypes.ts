// Login
export type LoginFrontType = {
    email: string
    password: string
}

export type LoginBackType = {
    email: string
    password: string
}

// MFA Verify
export type MfaVerifyFrontType = {
    otp: string
}

export type MfaVerifyBackType = {
    otp: string
}