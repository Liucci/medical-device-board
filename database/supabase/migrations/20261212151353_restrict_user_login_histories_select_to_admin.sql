-- SELECT: 同一病院の admin のみ閲覧可能に制限
drop policy if exists "same hospital can select user_login_histories" on public.user_login_histories;
drop policy if exists "admin in same hospital can select user_login_histories" on public.user_login_histories;

create policy "admin in same hospital can select user_login_histories"
on public.user_login_histories
for select
to authenticated
using (
  hospital_id in (
    select users.hospital_id
    from public.users
    where users.id = auth.uid()
      and users.role = 'admin'
  )
);