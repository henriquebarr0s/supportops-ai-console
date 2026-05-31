-- Supabase/Postgres schema for a production version of the SupportOps AI Console.

create type ticket_category as enum ('QUESTION', 'BUG', 'FEATURE', 'URGENT');
create type ticket_severity as enum ('low', 'medium', 'high', 'critical');
create type ticket_status as enum ('RESOLVED', 'ESCALATED', 'IN_REVIEW');

create table customers (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  domain text,
  plan text,
  created_at timestamptz not null default now()
);

create table support_operators (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  role text not null,
  focus_area text,
  created_at timestamptz not null default now()
);

create table support_tickets (
  id uuid primary key default gen_random_uuid(),
  external_id text unique,
  customer_id uuid references customers(id),
  assigned_operator_id uuid references support_operators(id),
  product text not null,
  body text not null,
  category ticket_category,
  severity ticket_severity,
  status ticket_status not null default 'IN_REVIEW',
  customer_response text,
  escalation_briefing text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table agent_traces (
  id uuid primary key default gen_random_uuid(),
  ticket_id uuid references support_tickets(id) on delete cascade,
  agent_name text not null,
  step_order int not null,
  confidence numeric(4, 3) not null,
  next_action text not null,
  output jsonb not null,
  created_at timestamptz not null default now()
);

create table knowledge_sources (
  id text primary key,
  source_type text not null,
  title text not null,
  content text not null,
  approved boolean not null default true,
  updated_at timestamptz not null default now()
);

create table ticket_sources (
  ticket_id uuid references support_tickets(id) on delete cascade,
  source_id text references knowledge_sources(id),
  primary key (ticket_id, source_id)
);

create index support_tickets_status_idx on support_tickets(status);
create index support_tickets_category_idx on support_tickets(category);
create index agent_traces_ticket_idx on agent_traces(ticket_id, step_order);
