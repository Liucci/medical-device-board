export type CurrentUser = {
    id: string
    hospitalId: string
    hospitalName: string
    //pricePlan: string
    role: string
    email: string
    displayName: string
}

export type CurrentUserDBType = {
    id: string
    hospital_id: string
    hospital_name: string
    //price_plan: string
    role: string
    email: string
    display_name: string
}