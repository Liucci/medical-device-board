import { API_BASE_URL } from "../client/apiClient"
import { UserLoginHistoryDBType, UserLoginHistoryType } from "../../types/userLoginHistoryTypes"
import { normalizeUserLoginHistories } from "../../mapper/userLoginHistoryMapper"

export async function fetchUserLoginHistoriesFromApi(): Promise<UserLoginHistoryType[]> {
  console.log("fetchUserLoginHistoriesFromApi")
    const response = await fetch(`${API_BASE_URL}/user-login-histories`, {
    method: "GET",
    headers: {
      "Content-Type": "application/json",
    },
    credentials: "include",
  })

  if (!response.ok) {
    throw new Error(`Failed to fetch user login histories: ${response.status}`)
  }

  const data: UserLoginHistoryDBType[] = await response.json()
  return normalizeUserLoginHistories(data)
}