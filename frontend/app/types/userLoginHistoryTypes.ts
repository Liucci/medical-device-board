// Frontend標準型
export type UserLoginHistoryType = {
    id: string
    userId: string
    hospitalId: string
    displayName: string | null
    sessionId: string | null
    eventType: string
    ipAddress: string | null
    userAgent: string | null
    createdAt: string
}

// Backend Response型
export type UserLoginHistoryDBType = {
    id: string
    user_id: string
    hospital_id: string
    display_name: string | null
    session_id: string | null
    event_type: string
    ip_address: string | null
    user_agent: string | null
    created_at: string
}