
-- usersにOTP認証関連カラムを追加
ALTER TABLE public.users
ADD COLUMN otp_try_count integer NOT NULL DEFAULT 0,
ADD COLUMN otp_lock_until timestamptz;


-- OTP challenge管理テーブルを作成
CREATE TABLE public.otp_challenges (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id uuid NOT NULL REFERENCES public.users(id) ON DELETE CASCADE,
    otp_hash text NOT NULL,
    used boolean NOT NULL DEFAULT false,
    expires_at timestamptz NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now(),
    resend_count integer NOT NULL DEFAULT 0
);


-- 同一ユーザーの未使用challengeを1件に制限
CREATE UNIQUE INDEX idx_otp_challenges_user_id_unused
ON public.otp_challenges (user_id)
WHERE used = false;


-- RLSを有効化（Backendからのみ操作する想定）
ALTER TABLE public.otp_challenges ENABLE ROW LEVEL SECURITY;
