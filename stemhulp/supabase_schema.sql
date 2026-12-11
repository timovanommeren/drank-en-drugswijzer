-- Drank-en-drugswijzer: tabel voor ingevulde antwoorden (Supabase, EU-regio).
-- Plak dit in de SQL Editor van het Supabase-project en voer het één keer uit.
-- De website mag alleen rijen toevoegen; lezen kan alleen met de service-key of in het dashboard.

create table public.responses (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  session_id  uuid        not null,           -- willekeurige id per invulsessie; bij opnieuw invullen dezelfde id, neem de laatste rij
  version     text        not null,           -- stand van de stemhulp (bv. '9 november 2026')
  answers     jsonb       not null,           -- {"T01": "E"|"N"|"O"|"S", ...}  S = overgeslagen
  important   text[]      not null default '{}', -- stellingen die dubbel tellen
  vote_2025   text,                           -- stemgedrag TK2025 (partij-id of niet/blanco/...)
  vote_now    text,                           -- stemintentie nu
  n_answered  int         not null
);

alter table public.responses enable row level security;

-- Alleen invoegen, met eenvoudige controles tegen rommel; geen select-policy, dus de website kan niets teruglezen.
create policy "website mag alleen invoegen" on public.responses
  for insert to anon
  with check (
    jsonb_typeof(answers) = 'object'
    and octet_length(answers::text) < 2000
    and n_answered between 0 and 30
    and cardinality(important) <= 30
    and coalesce(length(vote_2025), 0) <= 40
    and coalesce(length(vote_now), 0) <= 40
  );

-- Rechten: de website (rol anon) mag alleen invoegen, niets lezen, wijzigen of verwijderen.
revoke all on public.responses from anon, authenticated;
grant insert on public.responses to anon;

-- Handig voor de analyse: één rij per sessie (de laatste).
create view public.responses_latest with (security_invoker = true) as
  select distinct on (session_id) * from public.responses order by session_id, created_at desc;
revoke all on public.responses_latest from anon, authenticated;
