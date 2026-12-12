import {
    UserLoginHistoryType,
    UserLoginHistoryDBType,
} from "../types/userLoginHistoryTypes"

// DB → UI
export const normalizeUserLoginHistory = (
    d: UserLoginHistoryDBType
): UserLoginHistoryType => ({
    id: d.id,
    userId: d.user_id,
    hospitalId: d.hospital_id,
    displayName: d.display_name ?? null,
    sessionId: d.session_id ?? null,
    eventType: d.event_type,
    ipAddress: d.ip_address ?? null,
    userAgent: d.user_agent ?? null,
    createdAt: d.created_at,
})

// DB[] → UI[]
export const normalizeUserLoginHistories = (
    list: UserLoginHistoryDBType[]
): UserLoginHistoryType[] => list.map(normalizeUserLoginHistory)