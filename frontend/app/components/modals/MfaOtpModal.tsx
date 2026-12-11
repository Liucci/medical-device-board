"use client"

import { useEffect, useState } from "react"
import CommonModal from "../common/CommonModal"
import { parseMfaError } from "../../utils/parseMfaError"

type Props = {
    isOpen: boolean
    email: string
    onClose: () => void
    onFatalError: (message: string) => void
    onVerify: (otp: string) => Promise<void>
    onResend: () => Promise<void>
}

export default function MfaOtpModal({
    isOpen,
    email,
    onClose,
    onFatalError,
    onVerify,
    onResend,
}: Props) {
    const [otp, setOtp] = useState("")
    const [error, setError] = useState("")
    const [message, setMessage] = useState("")
    const [isVerifying, setIsVerifying] = useState(false)
    const [isResending, setIsResending] = useState(false)

    useEffect(() => {
        if (isOpen) return
        setOtp("")
        setError("")
        setMessage("")
    }, [isOpen])

    const handleVerify = async (e?: React.FormEvent) => {
        e?.preventDefault()
        if (isVerifying || isResending) return

        setError("")
        setMessage("")

        if (!/^\d{6}$/.test(otp)) {
            setError("6桁の認証コードを入力してください")
            return
        }

        setIsVerifying(true)

        try {
            await onVerify(otp)
        } catch (err) {
            setOtp("")
            const parsed = parseMfaError(err)
            if (parsed.keepModal) {
                setError(parsed.message)
            } else {
                onFatalError(parsed.message)
            }
        } finally {
            setIsVerifying(false)
        }
    }

    const handleResend = async () => {
        if (isVerifying || isResending) return

        setError("")
        setMessage("")
        setIsResending(true)

        try {
            await onResend()
            setOtp("")
            setMessage("新しい認証コードを再送信しました")
        } catch (err) {
            const parsed = parseMfaError(err)
            if (parsed.keepModal) {
                setError(parsed.message)
            } else {
                onFatalError(parsed.message)
            }
        } finally {
            setIsResending(false)
        }
    }

    return (
        <CommonModal
            open={isOpen}
            onClose={onClose}
            title="メール認証"
            closeOnBackdrop={false}
            closeOnEscape={false}
            maxWidth="max-w-md"
        >
            <form onSubmit={handleVerify} className="space-y-5 p-5 sm:p-6">
                <div className="text-center">
                    <p className="text-sm text-slate-700">
                        登録メールアドレスに送信した
                        <br />
                        6桁の認証コードを入力してください。
                    </p>
                    <p className="mt-2 text-sm font-bold text-slate-900">
                        {email}
                    </p>
                </div>

                <input
                    type="text"
                    inputMode="numeric"
                    autoComplete="one-time-code"
                    maxLength={6}
                    value={otp}
                    onChange={(e) => {
                        setOtp(e.target.value.replace(/\D/g, "").slice(0, 6))
                        setError("")
                    }}
                    placeholder="6桁の認証コード"
                    className="w-full rounded-lg border border-slate-300 bg-white px-4 py-3 text-center text-2xl font-bold tracking-[0.5em] text-slate-900 outline-none focus:border-teal-600 focus:ring-2 focus:ring-teal-100"
                />

                {error && (
                    <div className="rounded-lg border border-rose-200 bg-rose-50 px-3 py-2 text-sm text-rose-700">
                        {error}
                    </div>
                )}

                {message && (
                    <div className="rounded-lg border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm text-emerald-700">
                        {message}
                    </div>
                )}

                <button
                    type="submit"
                    disabled={isVerifying || isResending || otp.length !== 6}
                    className="h-12 w-full rounded-xl bg-teal-700 text-sm font-bold text-white transition-colors hover:bg-teal-800 disabled:cursor-not-allowed disabled:opacity-50"
                >
                    {isVerifying ? "認証中..." : "認証する"}
                </button>

                <div className="text-center">
                    <button
                        type="button"
                        onClick={handleResend}
                        disabled={isVerifying || isResending}
                        className="text-sm font-medium text-teal-700 hover:text-teal-800 disabled:opacity-50"
                    >
                        {isResending ? "再送信中..." : "認証コードを再送信"}
                    </button>
                </div>
            </form>
        </CommonModal>
    )
}