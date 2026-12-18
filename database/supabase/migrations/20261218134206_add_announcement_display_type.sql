alter table announcements
  add column if not exists display_type text not null default 'ticker',
  add column if not exists title text;

alter table announcements
  add constraint announcements_display_type_check
  check (display_type in ('ticker', 'popup'));