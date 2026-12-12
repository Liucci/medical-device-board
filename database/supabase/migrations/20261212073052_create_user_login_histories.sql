-- ユーザーログイン履歴テーブルを作成
CREATE TABLE public.user_login_histories (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id uuid NOT NULL REFERENCES public.users(id) ON DELETE CASCADE,
    hospital_id uuid NOT NULL REFERENCES public.hospitals(id) ON DELETE CASCADE,
    session_id text,
    event_type text NOT NULL,
    ip_address text,
    user_agent text,
    created_at timestamptz NOT NULL DEFAULT now(),
    CONSTRAINT user_login_histories_event_type_check
        CHECK (event_type = ANY (ARRAY['login'::text, 'logout'::text, 'session_expired'::text]))
);

-- 病院ごとの新しい順一覧取得用インデックス
CREATE INDEX idx_user_login_histories_hospital_created_at
    ON public.user_login_histories (hospital_id, created_at DESC);

-- ユーザー別検索用インデックス
CREATE INDEX idx_user_login_histories_user_id
    ON public.user_login_histories (user_id, created_at DESC);

-- セッション単位の追跡用インデックス
CREATE INDEX idx_user_login_histories_session_id
    ON public.user_login_histories (session_id);

-- RLSを有効化
ALTER TABLE public.user_login_histories ENABLE ROW LEVEL SECURITY;

-- 同一病院のユーザーによる閲覧・登録を許可
CREATE POLICY "same hospital can select user_login_histories"
    ON public.user_login_histories
    FOR SELECT
    TO authenticated
    USING (
        hospital_id IN (
            SELECT users.hospital_id
            FROM public.users
            WHERE users.id = auth.uid()
        )
    );

CREATE POLICY "same hospital can insert user_login_histories"
    ON public.user_login_histories
    FOR INSERT
    TO authenticated
    WITH CHECK (
        hospital_id IN (
            SELECT users.hospital_id
            FROM public.users
            WHERE users.id = auth.uid()
        )
    );