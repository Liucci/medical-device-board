import { API_BASE_URL } from "../client/apiClient"
import { LoginFrontType } from "../../types/authTypes"
import { toLoginRequest } from "../../mapper/authMapper"
import { ApiError } from "../../types/apiError"

// backendの/loginを呼び出す
export async function login(data: LoginFrontType) {
    console.log("login")

    const response = await fetch(
        `${API_BASE_URL}/login`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            credentials: "include",
            body: JSON.stringify(toLoginRequest(data))
        }
    )

    const result = await response.json()

    // login時のエラーを拾う
if (!response.ok) {
        throw new ApiError(response.status, result.detail ?? "Login failed")
    }

    return result
}