"use client"

import { ActiveAnnouncementFrontType } from "../../types/announcementTypes"

type Props = {
  announcements: ActiveAnnouncementFrontType[]
  onClose: () => void
}

export default function AnnouncementPopupModal({
  announcements,
  onClose
}: Props) {
  console.log("AnnouncementPopupModal")
  if (announcements.length === 0) return null
  return (
    <div className="fixed inset-0 z-[2000] flex items-center justify-center bg-slate-900/70 p-4">
      <div className="w-full max-w-lg rounded-2xl border border-slate-200 bg-white shadow-2xl">
        <div className="border-b border-slate-100 px-6 py-4">
          <h2 className="text-base font-bold text-slate-900">重要なお知らせ</h2>
        </div>
        <div className="max-h-[60vh] overflow-y-auto px-6 py-4 space-y-5">
          {announcements.map(announcement => (
            <div key={announcement.id}>
              {announcement.title && (
                <h3 className="mb-1 text-sm font-bold text-slate-900">
                  {announcement.title}
                </h3>
              )}
              <p className="whitespace-pre-wrap text-sm leading-relaxed text-slate-700">
                {announcement.message}
              </p>
            </div>
          ))}
        </div>
        <div className="border-t border-slate-100 px-6 py-4 flex justify-end">
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg bg-teal-700 px-5 py-2 text-sm font-bold text-white hover:bg-teal-800 cursor-pointer"
          >
            確認しました
          </button>
        </div>
      </div>
    </div>
  )
}