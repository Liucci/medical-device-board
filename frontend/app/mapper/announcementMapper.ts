import {
        AnnouncementFrontType,
        AnnouncementBackType,
        CreateAnnouncementFrontType,
        CreateAnnouncementBackType,
        UpdateAnnouncementFrontType,
        UpdateAnnouncementBackType,
        CreateAnnouncementCRUDFrontType,
        CreateAnnouncementCRUDBackType,
        UpdateAnnouncementCRUDFrontType,
        UpdateAnnouncementCRUDBackType,
        ActiveAnnouncementBackType,
        ActiveAnnouncementFrontType
} from "../types/announcementTypes"

export const normalizeAnnouncement = (
            announcement: AnnouncementBackType
                        ): AnnouncementFrontType => ({
                            id: announcement.id,
                            hospitalIds: announcement.hospital_ids,
                            message: announcement.message,
                            title: announcement.title,
                            displayType: announcement.display_type,
                            startAt: announcement.start_at,
                            endAt: announcement.end_at,
                            isActive: announcement.is_active,
                            createdAt: announcement.created_at,
                            updatedAt: announcement.updated_at
})

//dashboard表示用
export function normalizeActiveAnnouncement(
    announcement: ActiveAnnouncementBackType
): ActiveAnnouncementFrontType
{
    return {
        id: announcement.id,
        message: announcement.message,
        title: announcement.title,
        displayType: announcement.display_type,
        startAt: announcement.start_at,
        endAt: announcement.end_at
    }
}

export const toCreateAnnouncementRequest = (
                announcement: CreateAnnouncementFrontType
                            ): CreateAnnouncementBackType => ({
                                hospital_ids: announcement.hospitalIds,
                                message: announcement.message,
                                title: announcement.title,
                                display_type: announcement.displayType,
                                start_at: announcement.startAt,
                                end_at: announcement.endAt
})

export const toUpdateAnnouncementRequest = (
                announcement: UpdateAnnouncementFrontType
                            ): UpdateAnnouncementBackType => ({
                                id: announcement.id,
                                hospital_ids: announcement.hospitalIds,
                                message: announcement.message,
                                title: announcement.title,
                                display_type: announcement.displayType,
                                start_at: announcement.startAt,
                                end_at: announcement.endAt,
                                is_active: announcement.isActive
})


export const toCreateAnnouncementCRUDRequest = (
                    announcement: CreateAnnouncementCRUDFrontType
                                ): CreateAnnouncementCRUDBackType => ({
                                    message: announcement.message,
                                    title: announcement.title,
                                    display_type: announcement.displayType,
                                    start_at: announcement.startAt,
                                    end_at: announcement.endAt
})

export const toUpdateAnnouncementCRUDRequest = (
                announcement: UpdateAnnouncementCRUDFrontType
                            ): UpdateAnnouncementCRUDBackType => ({
                                id: announcement.id,
                                message: announcement.message,
                                title: announcement.title,
                                display_type: announcement.displayType,
                                start_at: announcement.startAt,
                                end_at: announcement.endAt,
                                is_active: announcement.isActive
})