import { API_BASE_URL } from "../client/apiClient"
import { ApiError } from "../../types/apiError"

// OTP再送信
export async function resendMfa() {
    console.log("resendMfa")

    const response = await fetch(
        `${API_BASE_URL}/mfa/resend`,
        {
            method: "POST",
            credentials: "include"
        }
    )

    const result = await response.json()

if (!response.ok) {
    throw new ApiError(response.status, result.detail ?? "Unknown error")
}
}