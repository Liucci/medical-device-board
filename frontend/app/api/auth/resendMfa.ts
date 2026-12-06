import { API_BASE_URL } from "../client/apiClient"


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
        throw new Error(result.detail)
    }
}