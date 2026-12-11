import { ApiError } from "../types/apiError"

export function parseMfaError(err: unknown): { message: string; keepModal: boolean } {
    if (err instanceof ApiError) {
        switch (err.detail) {
            case "Invalid OTP":
                return {
                    message: "認証コードが正しくありません。再度入力してください。",
                    keepModal: true,
                }
            case "Please wait before resending":
                return {
                    message: "再送信の間隔が短すぎます。数秒おいてから再度お試しください。",
                    keepModal: true,
                }
            case "Login is temporarily locked":
                return {
                    message: "試行回数の上限に達したため、アカウントが一時ロックされました。60分後に再度お試しください。",
                    keepModal: false,
                }
            case "User is inactive":
            case "Hospital is inactive":
                return {
                    message: "現在このアカウントは利用できません。管理者にお問い合わせください。",
                    keepModal: false,
                }
            case "OTP expired":
                return {
                    message: "認証コードの有効期限が切れました。最初からログインをやり直してください。",
                    keepModal: false,
                }
            case "Authentication failed":
                return {
                    message: "メールアドレスまたはパスワードが正しくありません。",
                    keepModal: false,
                }
            case "Invalid MFA session":
            case "Session not found":
                return {
                    message: "認証セッションの有効期限が切れました。最初からログインをやり直してください。",
                    keepModal: false,
                }
            case "Unable to send verification code":
                return {
                    message: "認証コードの送信に失敗しました。時間をおいて再度お試しください。",
                    keepModal: false,
                }
            default:
                return {
                    message: "認証処理に失敗しました。最初からログインをやり直してください。",
                    keepModal: false,
                }
        }
    }

    return {
        message: "通信エラーが発生しました。ネットワーク状態を確認してください。",
        keepModal: true,
    }
}