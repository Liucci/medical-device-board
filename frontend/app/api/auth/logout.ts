import { API_BASE_URL } from "../client/apiClient"
import { ApiError } from "../../types/apiError"
export async function logoutFromBackend(): Promise<void>
{
    console.log("logout")
    const response = await fetch(
                        `${API_BASE_URL}/logout`,
                        {
                        method: "POST",
                        credentials: "include",
                        }
    )

  const result = await response.json().catch(() => ({}))

    if (!response.ok) {
        throw new ApiError(response.status, result.detail ?? "Logout failed")
    }
  }