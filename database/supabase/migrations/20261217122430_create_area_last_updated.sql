-- エリア最終更新日時テーブル（1病院1レコード）
create table if not exists area_last_updated (
  hospital_id       uuid primary key references hospitals(id) on delete cascade,
  stock_updated_at  timestamptz,
  ward_updated_at   timestamptz,
  created_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now()
);

-- 既存病院分の初期レコード投入
-- 初期値は履歴の最大 created_at、履歴がなければNULL
insert into area_last_updated (hospital_id, stock_updated_at, ward_updated_at)
select
  h.id,
  (select max(dh.created_at) from device_histories dh where dh.hospital_id = h.id),
  (select max(dh.created_at) from device_histories dh where dh.hospital_id = h.id)
from hospitals h
on conflict (hospital_id) do nothing;

-- RLS有効化
alter table area_last_updated enable row level security;

-- 同じ病院のユーザーは参照可
create policy "users can select own hospital area last updated"
on public.area_last_updated
for select
to public
using (
  exists (
    select 1 from users
    where users.id = auth.uid()
      and users.hospital_id = area_last_updated.hospital_id
  )
);

-- 同じ病院のユーザーは登録・更新可（UPSERT用にinsertとupdate両方）
create policy "users can insert own hospital area last updated"
on public.area_last_updated
for insert
to public
with check (
  exists (
    select 1 from users
    where users.id = auth.uid()
      and users.hospital_id = area_last_updated.hospital_id
  )
);

create policy "users can update own hospital area last updated"
on public.area_last_updated
for update
to public
using (
  exists (
    select 1 from users
    where users.id = auth.uid()
      and users.hospital_id = area_last_updated.hospital_id
  )
)
with check (
  exists (
    select 1 from users
    where users.id = auth.uid()
      and users.hospital_id = area_last_updated.hospital_id
  )
);