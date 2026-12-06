import {
    CurrentUser,
    CurrentUserDBType
} from "../types/session"


// DB → Frontend
export const normalizeCurrentUser = (
    data: CurrentUserDBType
): CurrentUser => ({
    id: data.id,
    hospitalId: data.hospital_id,
    hospitalName: data.hospital_name,
    //pricePlan: data.price_plan,
    role: data.role,
    email: data.email,
    displayName: data.display_name
})