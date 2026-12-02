-- Paste this into Supabase → SQL Editor → New query → Run (one time)
create table if not exists planner (
  id text primary key,
  data jsonb not null,
  updated_at timestamptz default now()
);
alter table planner enable row level security;
create policy "planner open access" on planner
  for all to anon using (true) with check (true);
