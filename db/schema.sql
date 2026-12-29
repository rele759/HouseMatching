-- Run once in Supabase: SQL Editor -> New query -> paste -> Run.

create table if not exists users (
    id            bigint generated always as identity primary key,
    full_name     text        not null,
    email         text        not null,
    password_hash text        not null,
    role          text        not null default 'user' check (role in ('user', 'admin')),
    created_at    timestamptz not null default now()
);
create unique index if not exists users_email_key on users (lower(email));

create table if not exists apartments (
    id          bigint generated always as identity primary key,
    owner_id    bigint references users (id) on delete cascade,
    address     text          not null,
    city        text          not null,
    price       integer       not null check (price > 0),
    rooms       numeric(3, 1) not null check (rooms > 0),
    size_sqm    integer       not null check (size_sqm > 0),
    description text          not null default '',
    status      text          not null default 'active' check (status in ('active', 'removed')),
    created_at  timestamptz   not null default now()
);

-- Only the backend talks to the database. Row Level Security with no policies
-- blocks direct access through Supabase's public API.
alter table users enable row level security;
alter table apartments enable row level security;
