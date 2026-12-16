-- user_login_histories に表示名スナップショットカラムを追加
ALTER TABLE public.user_login_histories
ADD COLUMN display_name text;