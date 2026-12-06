import { verifyMfa } from "../../auth/verifyMfa"
import { fetchCurrentUser } from "../../auth/fetchCurrentUser"
import { normalizeCurrentUser } from "../../../mapper/userMapper"
import { MfaVerifyFrontType } from "../../../types/authTypes"


export const verifyMfaTransaction = async (data: MfaVerifyFrontType) => {
    console.log("verifyMfaTransaction")

    await verifyMfa(data)

    const currentUserDB = await fetchCurrentUser()
    if (!currentUserDB) {
        throw new Error("Failed to fetch current user")
    }

    return normalizeCurrentUser(currentUserDB)
}