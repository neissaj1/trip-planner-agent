-- Creates the trips table. Run once on a new database.

create table public.trips (
    id bigint generated always as identity primary key,
    city text not null check (trim(city) <> ''),
    days integer not null check (days between 1 and 14),
    start_date date,  -- optional
    interests text[] not null check (cardinality(interests) >= 1),
    budget text not null check (budget in ('low', 'medium', 'high')),
    pace text not null check (pace in ('relaxed', 'balanced', 'packed')),
    created_at timestamptz not null default now()
);

-- Block access through Supabase's public API. The backend connects directly.
alter table public.trips enable row level security;
