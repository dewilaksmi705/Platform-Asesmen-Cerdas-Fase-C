-- Tabel penyimpanan permanen Asesmen Cerdas (asesmen, sesi murid, jawaban, nilai).
-- Jalankan sekali di Supabase: Dashboard > SQL Editor > New query > Run.

create table if not exists public.asesmen_records (
  kind text not null check (kind in ('assessment', 'session')),
  id text not null,
  assessment_id text,
  data jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (kind, id)
);

create index if not exists asesmen_records_assessment_idx
  on public.asesmen_records (assessment_id);

-- Data berisi kunci jawaban dan nilai murid, jadi tabel dikunci (RLS aktif tanpa policy).
-- Hanya server (memakai SUPABASE_SERVICE_ROLE_KEY) yang bisa membaca/menulis.
alter table public.asesmen_records enable row level security;

-- Hak akses tabel: hanya server (service_role / secret key) yang boleh membaca & menulis.
-- Diperlukan pada proyek Supabase baru yang tidak otomatis memberi akses tabel ke Data API.
grant select, insert, update, delete on table public.asesmen_records to service_role;
revoke all on table public.asesmen_records from anon, authenticated;
