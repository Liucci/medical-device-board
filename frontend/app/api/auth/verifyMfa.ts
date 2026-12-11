
import { API_BASE_URL } from "../client/apiClient"
import { MfaVerifyFrontType } from "../../types/authTypes"
import { toMfaVerifyRequest } from "../../mapper/authMapper"
import { ApiError } from "../../types/apiError"

// OTP認証
export async function verifyMfa(data: MfaVerifyFrontType) {
    console.log("verifyMfa")

    const response = await fetch(
        `${API_BASE_URL}/mfa/verify`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            credentials: "include",
            body: JSON.stringify(toMfaVerifyRequest(data))
        }
    )

    const result = await response.json()

if (!response.ok) {
    throw new ApiError(response.status, result.detail ?? "Unknown error")
}


}
