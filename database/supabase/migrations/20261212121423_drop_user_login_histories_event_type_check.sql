-- 今後のイベント種別追加に備えて event_type の CHECK 制約を削除
ALTER TABLE public.user_login_histories
DROP CONSTRAINT IF EXISTS user_login_histories_event_type_check;