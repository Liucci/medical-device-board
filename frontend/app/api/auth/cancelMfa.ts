import { API_BASE_URL } from "../client/apiClient"


// MFAキャンセル
export async function cancelMfa() {
    console.log("cancelMfa")

    const response = await fetch(
        `${API_BASE_URL}/mfa/cancel`,
        {
            method: "POST",
            credentials: "include"
        }
    )

    if (!response.ok) {
        const result = await response.json()
        throw new Error(result.detail)
    }
}