import { API_BASE_URL } from "../client/apiClient"
import { AreaLastUpdatedType, AreaLastUpdatedDBType } from "../../types/areaLastUpdatedTypes"
import { normalizeAreaLastUpdated } from "../../mapper/areaLastUpdatedMapper"

export async function fetchAreaLastUpdated(): Promise<AreaLastUpdatedType> {
    console.log("fetchAreaLastUpdated")
    const response = await fetch(
        `${API_BASE_URL}/area-last-updated`, 
            {
                method: "GET",
                headers: { "Content-Type": "application/json" },
                credentials: "include"
            }
    )
    const data: AreaLastUpdatedDBType = await response.json()
    return normalizeAreaLastUpdated(data)
}