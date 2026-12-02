-- ============================================================================
-- BlockCity RTOS v2 — Supabase PostgreSQL Schema (7 Buildings, DHT11 + MQ-02)
-- Run this script in the Supabase SQL Editor (https://app.supabase.com)
-- NOTE: If upgrading from v1 tables, drop old tables first:
--   drop view if exists public.latest_city_status;
--   drop table if exists public.city_telemetry;
--   drop table if exists public.building_events;
-- ============================================================================

create table if not exists public.city_telemetry (
    id               bigint generated always as identity primary key,
    created_at       timestamptz not null default now(),
    game_month       integer not null default 1,
    game_day         smallint not null default 1,
    game_hour        smallint not null default 8,
    money            integer not null default 1000,
    population       integer not null default 10,
    max_population   integer not null default 10,
    energy_produced  integer not null default 0,
    energy_consumed  integer not null default 0,
    happiness        real not null default 70,
    city_pollution   real not null default 10,
    active_event     text not null default 'Normal',
    block_b_unlocked boolean not null default false,
    block_b_online   boolean not null default false,
    mayor_on_site    boolean not null default false,
    land_a_temp      real,
    land_a_hum       real,
    land_a_mq_raw    integer,
    land_b_temp      real,
    land_b_hum       real,
    land_b_mq_raw    integer,
    cnt_rumah        smallint not null default 0,
    cnt_pltn         smallint not null default 0,
    cnt_sungai       smallint not null default 0,
    cnt_hutan        smallint not null default 0,
    cnt_pabrik       smallint not null default 0,
    cnt_gedung       smallint not null default 0,
    cnt_patung       smallint not null default 0
);

create table if not exists public.building_events (
    id               bigint generated always as identity primary key,
    created_at       timestamptz not null default now(),
    grid_x           smallint not null default 0,
    grid_y           smallint not null default 0,
    land             text not null default 'A',
    building_type    text not null,
    event_type       text not null, -- PERMIT_BOUGHT, VERIFIED_ACTIVE, ILLEGAL_BUILD, SOLD, LAND_B_UNLOCKED
    money_after      integer not null default 0,
    details          text
);

create index if not exists idx_city_telemetry_created_at
    on public.city_telemetry (created_at desc);

create index if not exists idx_building_events_created_at
    on public.building_events (created_at desc);

create or replace view public.latest_city_status as
select
    created_at,
    game_month,
    game_day,
    game_hour,
    money,
    population,
    max_population,
    happiness,
    city_pollution,
    energy_produced,
    energy_consumed,
    active_event,
    land_a_temp,
    land_a_hum,
    land_b_temp,
    land_b_hum,
    block_b_unlocked,
    mayor_on_site
from public.city_telemetry
order by created_at desc
limit 1;

-- Explicit Schema, Table & Sequence Privileges (required for PostgREST anon/publishable access)
grant usage on schema public to anon, authenticated, service_role;
grant select, insert on public.city_telemetry to anon, authenticated, service_role;
grant select, insert on public.building_events to anon, authenticated, service_role;
grant select on public.latest_city_status to anon, authenticated, service_role;
grant usage, select on all sequences in schema public to anon, authenticated, service_role;

-- Row Level Security (RLS)
alter table public.city_telemetry enable row level security;
alter table public.building_events enable row level security;

drop policy if exists "Allow anon insert telemetry" on public.city_telemetry;
create policy "Allow anon insert telemetry"
    on public.city_telemetry for insert
    to anon
    with check (true);

drop policy if exists "Allow anon select telemetry" on public.city_telemetry;
create policy "Allow anon select telemetry"
    on public.city_telemetry for select
    to anon
    using (true);

drop policy if exists "Allow anon insert events" on public.building_events;
create policy "Allow anon insert events"
    on public.building_events for insert
    to anon
    with check (true);

drop policy if exists "Allow anon select events" on public.building_events;
create policy "Allow anon select events"
    on public.building_events for select
    to anon
    using (true);
