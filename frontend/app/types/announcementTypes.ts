export type AnnouncementFrontType = {
    id: number
    hospitalIds: string[]
    message: string
    title: string | null
    displayType: string
    startAt: string
    endAt: string
    isActive: boolean
    createdAt: string
    updatedAt: string
}

export type AnnouncementBackType = {
    id: number
    hospital_ids: string[]
    message: string
    title: string | null
    display_type: string
    start_at: string
    end_at: string
    is_active: boolean
    created_at: string
    updated_at: string
}

export type CreateAnnouncementFrontType = {
    hospitalIds: string[]
    message: string
    title: string | null
    displayType: string
    startAt: string
    endAt: string
}

export type CreateAnnouncementBackType = {
    hospital_ids: string[]
    message: string
    title: string | null
    display_type: string
    start_at: string
    end_at: string
}

export type UpdateAnnouncementFrontType = {
    id: number
    hospitalIds: string[]
    message: string
    title: string | null
    displayType: string
    startAt: string
    endAt: string
    isActive: boolean
}

export type UpdateAnnouncementBackType = {
    id: number
    hospital_ids: string[]
    message: string
    title: string | null
    display_type: string
    start_at: string
    end_at: string
    is_active: boolean
}

export type CreateAnnouncementCRUDFrontType = {
    message: string
    title: string | null
    displayType: string
    startAt: string
    endAt: string
}

export type CreateAnnouncementCRUDBackType = {
    message: string
    title: string | null
    display_type: string
    start_at: string
    end_at: string
}

export type UpdateAnnouncementCRUDFrontType = {
    id: number
    message: string
    title: string | null
    displayType: string
    startAt: string
    endAt: string
    isActive: boolean
}

export type UpdateAnnouncementCRUDBackType = {
    id: number
    message: string
    title: string | null
    display_type: string
    start_at: string
    end_at: string
    is_active: boolean
}

//dashboard表示用
export type ActiveAnnouncementFrontType = {
    id: number
    message: string
    title: string | null
    displayType: string
    startAt: string
    endAt: string
}

export type ActiveAnnouncementBackType = {
    id: number
    message: string
    title: string | null
    display_type: string
    start_at: string
    end_at: string
}