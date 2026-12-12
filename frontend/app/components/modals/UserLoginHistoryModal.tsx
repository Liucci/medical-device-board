"use client"

import { useMemo, useState } from "react"
import { createPortal } from "react-dom"
import { ChevronDown, ChevronUp, X } from "lucide-react"
import { UserLoginHistoryType } from "../../types/userLoginHistoryTypes"

type Props = {
  isOpen: boolean
  onClose: () => void
  histories: UserLoginHistoryType[]
}

const EVENT_TYPE_LABELS: Record<string, string> = {
  login: "ログイン",
  logout: "ログアウト",
  session_expired: "セッション期限切れ",
}

const getEventBadgeStyle = (eventType: string): string => {
  switch (eventType) {
    case "login":
      return "border-emerald-200 bg-emerald-50 text-emerald-700"
    case "logout":
      return "border-slate-200 bg-slate-100 text-slate-700"
    case "session_expired":
      return "border-amber-200 bg-amber-50 text-amber-700"
    default:
      return "border-sky-200 bg-sky-50 text-sky-700"
  }
}

export default function UserLoginHistoryModal({
  isOpen,
  onClose,
  histories,
}: Props) {
  const [searchOpen, setSearchOpen] = useState(false)

  const [startDate, setStartDate] = useState("")
  const [endDate, setEndDate] = useState("")
  const [userNameKeyword, setUserNameKeyword] = useState("")
  const [ipKeyword, setIpKeyword] = useState("")
  const [selectedEventTypes, setSelectedEventTypes] = useState<string[]>([])

  const toggleSelection = (
    value: string,
    list: string[],
    setList: (v: string[]) => void
  ) => {
    if (list.includes(value)) {
      setList(list.filter(v => v !== value))
      return
    }
    setList([...list, value])
  }

  const clearSearchConditions = () => {
    setStartDate("")
    setEndDate("")
    setUserNameKeyword("")
    setIpKeyword("")
    setSelectedEventTypes([])
  }

  // 基本の3種別に加え、データ内に未知のeventTypeがあれば自動追加
  const eventTypeOptions = useMemo(() => {
    const base = ["login", "logout", "session_expired"]
    const fromData = histories.map(h => h.eventType).filter(Boolean)
    return Array.from(new Set([...base, ...fromData]))
  }, [histories])

  const filteredHistories = useMemo(() => {
    return histories.filter(history => {
      const created = new Date(history.createdAt ?? "")

      if (startDate) {
        const start = new Date(startDate)
        if (created < start) return false
      }

      if (endDate) {
        const end = new Date(endDate)
        end.setHours(23, 59, 59, 999)
        if (created > end) return false
      }

      if (
        userNameKeyword &&
        !(history.displayName ?? "")
          .toLowerCase()
          .includes(userNameKeyword.toLowerCase())
      ) {
        return false
      }

      if (
        ipKeyword &&
        !(history.ipAddress ?? "")
          .toLowerCase()
          .includes(ipKeyword.toLowerCase())
      ) {
        return false
      }

      if (
        selectedEventTypes.length > 0 &&
        !selectedEventTypes.includes(history.eventType)
      ) {
        return false
      }

      return true
    })
  }, [
    histories,
    startDate,
    endDate,
    userNameKeyword,
    ipKeyword,
    selectedEventTypes,
  ])

  if (!isOpen) return null

  return createPortal(
    <div
      className="fixed inset-0 z-9999 flex items-center justify-center bg-slate-950/65 p-0 backdrop-blur-sm sm:p-4"
      onMouseDown={e => {
        if (e.target === e.currentTarget) {
          onClose()
        }
      }}
    >
      <div
        className="
          flex h-full w-full flex-col overflow-hidden
          bg-slate-50 text-slate-900
          sm:h-[92vh] sm:max-h-[94vh] sm:max-w-[1500px]
          sm:rounded-2xl sm:border sm:border-slate-300 sm:shadow-2xl
        "
        onMouseDown={e => e.stopPropagation()}
      >
        {/* ===== header ===== */}
        <div className="flex h-14 shrink-0 items-center justify-between border-b border-slate-700 bg-slate-900 px-4 text-white sm:px-5">
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={onClose}
              className="
                flex h-8 w-8 items-center justify-center
                rounded-lg text-slate-300
                transition hover:bg-slate-700 hover:text-white
              "
              aria-label="閉じる"
            >
              <X className="h-4 w-4" />
            </button>

            <h2 className="text-base font-bold tracking-wide sm:text-lg">
              ログイン履歴
            </h2>
          </div>
        </div>

        {/* ===== main ===== */}
        <div className="flex min-h-0 flex-1 flex-col gap-3 p-3 sm:gap-4 sm:p-4">
          {/* ===== search section ===== */}
          <section className="shrink-0 overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
            <button
              type="button"
              onClick={() => setSearchOpen(prev => !prev)}
              className="
                flex w-full items-center justify-between
                border-b border-slate-100 px-4 py-3
                text-left transition hover:bg-slate-50
                sm:px-5
              "
            >
              <div>
                <div className="text-xs font-bold tracking-wide text-slate-700">
                  検索条件
                </div>

                {!searchOpen && (
                  <div className="mt-0.5 text-[11px] text-slate-400">
                    条件を指定してログイン履歴を絞り込みます
                  </div>
                )}
              </div>

              {searchOpen ? (
                <ChevronUp className="h-4 w-4 text-slate-500" />
              ) : (
                <ChevronDown className="h-4 w-4 text-slate-500" />
              )}
            </button>

            {searchOpen && (
              <div className="max-h-[55vh] overflow-y-auto p-4 sm:max-h-none sm:overflow-visible sm:p-5">
                <div className="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-4">
                  {/* ===== date ===== */}
                  <div className="space-y-3">
                    <div>
                      <label className="mb-1.5 block text-xs font-medium text-slate-500">
                        検索開始日
                      </label>

                      <input
                        type="date"
                        value={startDate}
                        onChange={e => setStartDate(e.target.value)}
                        className="
                          box-border h-10 min-w-0 w-full
                          appearance-none rounded-lg
                          border border-slate-300 bg-white
                          px-3 text-base text-slate-800
                          outline-none transition
                          focus:border-teal-600 focus:ring-2 focus:ring-teal-100
                        "
                      />
                    </div>

                    <div>
                      <label className="mb-1.5 block text-xs font-medium text-slate-500">
                        検索終了日
                      </label>

                      <input
                        type="date"
                        value={endDate}
                        onChange={e => setEndDate(e.target.value)}
                        className="
                          box-border h-10 min-w-0 w-full
                          appearance-none rounded-lg
                          border border-slate-300 bg-white
                          px-3 text-base text-slate-800
                          outline-none transition
                          focus:border-teal-600 focus:ring-2 focus:ring-teal-100
                        "
                      />
                    </div>
                  </div>

                  {/* ===== keyword ===== */}
                  <div className="space-y-3">
                    <div>
                      <label className="mb-1.5 block text-xs font-medium text-slate-500">
                        ユーザー名
                      </label>

                      <input
                        type="text"
                        placeholder="ユーザー名を入力"
                        value={userNameKeyword}
                        onChange={e => setUserNameKeyword(e.target.value)}
                        className="
                          h-10 w-full rounded-lg
                          border border-slate-300 bg-white
                          px-3 text-sm text-slate-800
                          outline-none transition
                          placeholder:text-slate-400
                          focus:border-teal-600 focus:ring-2 focus:ring-teal-100
                        "
                      />
                    </div>

                    <div>
                      <label className="mb-1.5 block text-xs font-medium text-slate-500">
                        IPアドレス
                      </label>

                      <input
                        type="text"
                        placeholder="IPアドレスを入力"
                        value={ipKeyword}
                        onChange={e => setIpKeyword(e.target.value)}
                        className="
                          h-10 w-full rounded-lg
                          border border-slate-300 bg-white
                          px-3 text-sm text-slate-800
                          outline-none transition
                          placeholder:text-slate-400
                          focus:border-teal-600 focus:ring-2 focus:ring-teal-100
                        "
                      />
                    </div>
                  </div>

                  {/* ===== event type ===== */}
                  <div>
                    <label className="mb-1.5 block text-xs font-medium text-slate-500">
                      イベント種別
                    </label>

                    <div className="max-h-36 overflow-y-auto rounded-lg border border-slate-200 bg-slate-50 p-2">
                      {eventTypeOptions.map(eventType => (
                        <label
                          key={eventType}
                          className="
                            flex cursor-pointer items-center gap-2
                            rounded-md px-2 py-1.5
                            text-sm text-slate-700
                            hover:bg-white
                          "
                        >
                          <input
                            type="checkbox"
                            checked={selectedEventTypes.includes(eventType)}
                            onChange={() =>
                              toggleSelection(
                                eventType,
                                selectedEventTypes,
                                setSelectedEventTypes
                              )
                            }
                            className="h-4 w-4 rounded border-slate-300 text-teal-700 focus:ring-teal-600"
                          />

                          <span>
                            {EVENT_TYPE_LABELS[eventType] ?? eventType}
                          </span>
                        </label>
                      ))}
                    </div>
                  </div>

                  {/* ===== clear ===== */}
                  <div className="flex items-end">
                    <button
                      type="button"
                      onClick={clearSearchConditions}
                      className="
                        h-10 w-full rounded-lg
                        border border-slate-300
                        bg-slate-50 px-4
                        text-xs font-bold text-slate-700
                        transition hover:bg-slate-100
                        xl:w-auto xl:min-w-32
                      "
                    >
                      条件をクリア
                    </button>
                  </div>
                </div>
              </div>
            )}
          </section>

          {/* ===== history table section ===== */}
          <section className="flex min-h-0 flex-1 flex-col overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
            <div className="flex shrink-0 items-center justify-between border-b border-slate-100 px-4 py-3 sm:px-5">
              <div className="text-xs font-bold tracking-wide text-slate-700">
                履歴一覧
              </div>

              <div className="text-xs font-medium text-slate-500">
                検索結果：{filteredHistories.length}件
              </div>
            </div>

            <div className="min-h-0 flex-1 overflow-auto">
              <table className="w-full min-w-[900px] border-collapse text-xs">
                <thead className="sticky top-0 z-10 bg-slate-100">
                  <tr>
                    <th className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 text-left font-bold text-slate-600">
                      日時
                    </th>

                    <th className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 text-left font-bold text-slate-600">
                      ユーザー名
                    </th>

                    <th className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 text-center font-bold text-slate-600">
                      イベント
                    </th>

                    <th className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 text-left font-bold text-slate-600">
                      IPアドレス
                    </th>

                    <th className="whitespace-nowrap border-b border-slate-200 px-3 py-2 text-left font-bold text-slate-600">
                      端末・ブラウザ情報
                    </th>
                  </tr>
                </thead>

                <tbody>
                  {filteredHistories.length === 0 && (
                    <tr>
                      <td
                        colSpan={5}
                        className="border-b border-slate-200 px-4 py-10 text-center text-sm text-slate-400"
                      >
                        ログイン履歴がありません
                      </td>
                    </tr>
                  )}

                  {filteredHistories.map(history => (
                    <tr
                      key={history.id}
                      className="transition hover:bg-slate-50"
                    >
                      <td className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 text-slate-700">
                        {history.createdAt
                          ? new Date(history.createdAt).toLocaleString("ja-JP")
                          : "-"}
                      </td>

                      <td className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 font-medium text-slate-800">
                        {history.displayName ?? "-"}
                      </td>

                      <td className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 text-center">
                        <span
                          className={`inline-block rounded-full border px-2.5 py-0.5 text-[11px] font-bold ${getEventBadgeStyle(
                            history.eventType
                          )}`}
                        >
                          {EVENT_TYPE_LABELS[history.eventType] ??
                            history.eventType}
                        </span>
                      </td>

                      <td className="whitespace-nowrap border-b border-r border-slate-200 px-3 py-2 font-mono text-slate-700">
                        {history.ipAddress ?? "-"}
                      </td>

                      <td className="max-w-[460px] border-b border-slate-200 px-3 py-2 text-slate-600">
                        <div className="break-all">
                          {history.userAgent ?? "-"}
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </div>
      </div>
    </div>,
    document.body
  )
}