/**
 * Penyimpanan permanen ke Supabase (opsional).
 *
 * Aktif bila environment variable berikut diisi di server (JANGAN di frontend):
 *   SUPABASE_URL               (boleh memakai VITE_SUPABASE_URL yang sama)
 *   SUPABASE_SERVICE_ROLE_KEY  (kunci service_role, rahasia — hanya di server/Render)
 *
 * Tabel yang dibutuhkan: lihat database/asesmen_records.sql.
 * Tanpa variabel tersebut aplikasi tetap berjalan, tetapi data hanya di memori.
 */
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
  hydrateStore,
  setPersistenceHandlers,
  type StoredAssessment,
  type StoredStudentSession,
} from './assessmentStore';

const TABLE = 'asesmen_records';
let client: SupabaseClient | null = null;
const sessionTimers = new Map<string, ReturnType<typeof setTimeout>>();

async function upsert(kind: 'assessment' | 'session', id: string, assessmentId: string, data: unknown): Promise<void> {
  if (!client) return;
  const { error } = await client
    .from(TABLE)
    .upsert({ kind, id, assessment_id: assessmentId, data, updated_at: new Date().toISOString() }, { onConflict: 'kind,id' });
  if (error) console.error(`[persist] upsert ${kind} ${id} gagal:`, error.message);
}

async function loadAll(kind: 'assessment' | 'session'): Promise<unknown[]> {
  if (!client) return [];
  const out: unknown[] = [];
  const page = 1000;
  for (let from = 0; ; from += page) {
    const { data, error } = await client.from(TABLE).select('data').eq('kind', kind).range(from, from + page - 1);
    if (error) {
      console.error(`[persist] gagal memuat ${kind}:`, error.message);
      break;
    }
    for (const row of data ?? []) out.push((row as { data: unknown }).data);
    if (!data || data.length < page) break;
  }
  return out;
}

export function isPersistenceEnabled(): boolean {
  return client !== null;
}

export async function initPersistence(): Promise<void> {
  const url = process.env.SUPABASE_URL || process.env.VITE_SUPABASE_URL || '';
  const key = process.env.SUPABASE_SERVICE_ROLE_KEY || '';
  if (!url || !key) {
    console.warn('[persist] SUPABASE_URL / SUPABASE_SERVICE_ROLE_KEY belum diisi: data asesmen hanya disimpan di memori server.');
    return;
  }
  client = createClient(url, key, { auth: { persistSession: false, autoRefreshToken: false } });

  const [assessments, sessions] = await Promise.all([loadAll('assessment'), loadAll('session')]);
  hydrateStore(assessments as StoredAssessment[], sessions as StoredStudentSession[]);
  console.log(`[persist] Supabase aktif: ${assessments.length} asesmen dan ${sessions.length} sesi dimuat.`);

  setPersistenceHandlers({
    saveAssessment(record) {
      void upsert('assessment', record.id, record.id, record);
    },
    saveSession(session, immediate) {
      const prev = sessionTimers.get(session.sessionId);
      if (prev) clearTimeout(prev);
      const run = () => {
        sessionTimers.delete(session.sessionId);
        void upsert('session', session.sessionId, session.assessmentId, session);
      };
      if (immediate) run();
      else sessionTimers.set(session.sessionId, setTimeout(run, 3000));
    },
  });
}
