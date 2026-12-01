import type {
  AssessmentReport,
  BankAssessmentCreated,
  BankCatalogResponse,
  TeacherAssessmentRecord,
  TeacherQuestion,
} from '../types/assessment';

const KODE_AKSES_KEY = 'asesmen_cerdas_kode_akses_guru';
const VAULT_KEY = 'asesmen_cerdas_asesmen_saya_v1';

export function getKodeAksesGuru(): string {
  try {
    return window.localStorage.getItem(KODE_AKSES_KEY) ?? '';
  } catch {
    return '';
  }
}

export function setKodeAksesGuru(kode: string): void {
  try {
    window.localStorage.setItem(KODE_AKSES_KEY, kode.trim());
  } catch {
    /* penyimpanan browser tidak tersedia */
  }
}

async function parse<T>(res: Response): Promise<T> {
  const text = await res.text();
  let body: unknown = null;
  try {
    body = text ? JSON.parse(text) : null;
  } catch {
    body = null;
  }
  if (!res.ok) {
    const msg =
      body && typeof body === 'object' && 'error' in body && typeof (body as { error: unknown }).error === 'string'
        ? (body as { error: string }).error
        : `Permintaan gagal (HTTP ${res.status}).`;
    throw new Error(msg);
  }
  return body as T;
}

function guruHeaders(json = false): Record<string, string> {
  const h: Record<string, string> = {};
  const kode = getKodeAksesGuru();
  if (kode) h['X-Kode-Guru'] = kode;
  if (json) h['Content-Type'] = 'application/json';
  return h;
}

export type BankCatalogFull = BankCatalogResponse & {
  penyimpananPermanen: boolean;
  wajibKodeAksesGuru: boolean;
};

export async function fetchBankCatalog(): Promise<BankCatalogFull> {
  return parse<BankCatalogFull>(await fetch('/api/bank/katalog'));
}

export async function fetchBankPreview(
  mapel: string,
  tp: string | null
): Promise<{ questions: TeacherQuestion[]; kunciDisembunyikan: boolean }> {
  const q = new URLSearchParams({ mapel });
  if (tp) q.set('tp', tp);
  return parse(await fetch(`/api/bank/preview?${q.toString()}`, { headers: guruHeaders() }));
}

export async function createBankAssessment(body: {
  mapelId: string;
  mode: 'TP' | 'ASAS';
  tpCodes: string[];
  judul?: string;
  durasiMenit?: number;
  acakSoal?: boolean;
  namaGuru?: string;
  namaSekolah?: string;
  rombel?: string;
}): Promise<BankAssessmentCreated> {
  return parse(
    await fetch('/api/bank/assessments', {
      method: 'POST',
      headers: guruHeaders(true),
      body: JSON.stringify(body),
    })
  );
}

export async function openWithTeacherKey(
  code: string,
  teacherKey: string
): Promise<{ assessment: TeacherAssessmentRecord; teacherToken: string }> {
  return parse(
    await fetch('/api/teacher/open', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code, teacherKey }),
    })
  );
}

export async function fetchReport(params: {
  assessmentId: string;
  teacherToken: string;
  kktp: number;
}): Promise<{ report: AssessmentReport }> {
  return parse(
    await fetch(
      `/api/assessments/${encodeURIComponent(params.assessmentId)}/report?kktp=${encodeURIComponent(String(params.kktp))}`,
      { headers: { Authorization: `Bearer ${params.teacherToken}` } }
    )
  );
}

/* ---------------- Daftar "Asesmen Saya" di browser guru ---------------- */
export interface VaultEntry {
  id: string;
  code: string;
  teacherToken: string;
  teacherKey?: string;
  judul: string;
  mataPelajaranNama: string;
  jenis: string;
  jumlahSoal: number;
  createdAt: string;
}

export function readVault(): VaultEntry[] {
  try {
    const raw = window.localStorage.getItem(VAULT_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? (parsed as VaultEntry[]) : [];
  } catch {
    return [];
  }
}

export function saveToVault(entry: VaultEntry): VaultEntry[] {
  const list = readVault().filter((e) => e.id !== entry.id);
  list.unshift(entry);
  try {
    window.localStorage.setItem(VAULT_KEY, JSON.stringify(list.slice(0, 100)));
  } catch {
    /* abaikan */
  }
  return list;
}

export function removeFromVault(id: string): VaultEntry[] {
  const list = readVault().filter((e) => e.id !== id);
  try {
    window.localStorage.setItem(VAULT_KEY, JSON.stringify(list));
  } catch {
    /* abaikan */
  }
  return list;
}

export function vaultEntryFrom(
  assessment: TeacherAssessmentRecord,
  teacherToken: string,
  teacherKey?: string
): VaultEntry {
  return {
    id: assessment.id,
    code: assessment.code ?? '',
    teacherToken,
    teacherKey,
    judul: assessment.draft.judul,
    mataPelajaranNama: assessment.draft.mataPelajaranNama,
    jenis: assessment.draft.jenisAsesmen === 'ASAS' ? 'ASAS' : 'Sumatif per TP',
    jumlahSoal: assessment.questions.length,
    createdAt: assessment.createdAt,
  };
}
