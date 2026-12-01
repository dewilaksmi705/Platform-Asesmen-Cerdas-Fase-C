/**
 * Bank soal bawaan Asesmen Cerdas.
 *
 * Soal disusun mengikuti kerangka TKA SD (level kognitif Pemahaman, Aplikasi,
 * Penalaran; bentuk PG, PG Kompleks MCMA, dan PG Kompleks Kategori Benar/Salah).
 * Setiap TP berisi 25 soal: 15 PG, 5 PG kompleks, 5 Benar–Salah.
 * Kunci jawaban hanya disimpan di server.
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import type {
  AssessmentDraft,
  BankCatalogResponse,
  BankSubjectSummary,
  BankTpSummary,
  CognitiveLevel,
  LevelTka,
  QuestionType,
  TeacherQuestion,
} from '../src/types/assessment';

export interface BankItem extends Omit<TeacherQuestion, 'nomor' | 'approved'> {
  bab: string;
}

interface SubjectConfig {
  id: string;
  nama: string;
  kelas: 5 | 6;
  bankFile?: string;
  asasFile?: string;
}

const SUBJECTS: SubjectConfig[] = [
  { id: 'MTK', nama: 'Matematika', kelas: 5, bankFile: 'bank_mtk_kelas5.json', asasFile: 'asas_mtk_kelas5.json' },
  { id: 'BIN', nama: 'Bahasa Indonesia', kelas: 5 },
  { id: 'BIG', nama: 'Bahasa Inggris', kelas: 5 },
  { id: 'IPAS', nama: 'IPAS', kelas: 5 },
  { id: 'PP', nama: 'Pendidikan Pancasila', kelas: 5 },
  { id: 'PJOK', nama: 'PJOK', kelas: 5 },
  { id: 'KKA', nama: 'Koding dan Kecerdasan Artifisial', kelas: 5 },
  { id: 'SR', nama: 'Seni Rupa', kelas: 5 },
  { id: 'SM', nama: 'Seni Musik', kelas: 5 },
];

function dataDir(): string {
  const candidates: string[] = [];
  try {
    candidates.push(path.join(path.dirname(fileURLToPath(import.meta.url)), 'data'));
  } catch {
    /* lingkungan tanpa import.meta.url */
  }
  candidates.push(path.resolve(process.cwd(), 'server', 'data'));
  for (const dir of candidates) {
    if (fs.existsSync(dir)) return dir;
  }
  return candidates[candidates.length - 1];
}

const banks = new Map<string, BankItem[]>();
const asasPackages = new Map<string, BankItem[]>();

function loadJson(file: string): BankItem[] {
  try {
    const raw = fs.readFileSync(path.join(dataDir(), file), 'utf8');
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? (parsed as BankItem[]) : [];
  } catch (err) {
    console.error(`[bank-soal] gagal memuat ${file}:`, err);
    return [];
  }
}

for (const subj of SUBJECTS) {
  if (subj.bankFile) banks.set(subj.id, loadJson(subj.bankFile));
  if (subj.asasFile) asasPackages.set(subj.id, loadJson(subj.asasFile));
}

const EMPTY_TYPE: Record<QuestionType, number> = { PG: 0, MCMA: 0, KATEGORI: 0 };
const EMPTY_LEVEL: Record<LevelTka, number> = { Pemahaman: 0, Aplikasi: 0, Penalaran: 0 };

export function getBankCatalog(): BankCatalogResponse {
  const mapel: BankSubjectSummary[] = SUBJECTS.map((subj) => {
    const items = banks.get(subj.id) ?? [];
    const tpMap = new Map<string, BankTpSummary>();
    for (const it of items) {
      let tp = tpMap.get(it.tpCode);
      if (!tp) {
        tp = {
          tpCode: it.tpCode,
          tpText: it.tpText,
          tpElement: it.tpElement,
          bab: it.bab,
          jumlah: { ...EMPTY_TYPE },
          jumlahLevel: { ...EMPTY_LEVEL },
        };
        tpMap.set(it.tpCode, tp);
      }
      tp.jumlah[it.type] += 1;
      if (it.levelTka) tp.jumlahLevel[it.levelTka] += 1;
    }
    const asas = asasPackages.get(subj.id) ?? [];
    const asasJumlah = { ...EMPTY_TYPE };
    for (const it of asas) asasJumlah[it.type] += 1;
    return {
      id: subj.id,
      nama: subj.nama,
      kelas: subj.kelas,
      tersedia: items.length > 0,
      tps: Array.from(tpMap.values()),
      asas: asas.length ? { jumlahSoal: asas.length, jumlah: asasJumlah } : null,
    };
  });
  return { mapel };
}

function toTeacherQuestion(it: BankItem, nomor: number): TeacherQuestion {
  // Salin eksplisit agar tidak ada kolom tak dikenal yang ikut terbawa.
  const q: TeacherQuestion = {
    id: it.id,
    nomor,
    type: it.type,
    cognitiveLevel: it.cognitiveLevel as CognitiveLevel,
    levelTka: it.levelTka,
    tpCode: it.tpCode,
    tpGrade: it.tpGrade,
    tpElement: it.tpElement,
    tpText: it.tpText,
    indikatorSoal: it.indikatorSoal,
    stimulus: it.stimulus ?? '',
    pertanyaan: it.pertanyaan,
    pembahasan: it.pembahasan ?? '',
    approved: true,
  };
  if (it.stimulusTabel) q.stimulusTabel = it.stimulusTabel;
  if (it.stimulusGambar) q.stimulusGambar = it.stimulusGambar;
  if (it.opsi) q.opsi = it.opsi;
  if (it.pernyataan) q.pernyataan = it.pernyataan;
  if (it.kunciPg) q.kunciPg = it.kunciPg;
  if (it.kunciMcma) q.kunciMcma = it.kunciMcma;
  if (it.kunciKategori) q.kunciKategori = it.kunciKategori;
  return q;
}

/** Pratinjau soal untuk guru (lengkap dengan kunci & pembahasan). */
export function getBankPreview(mapelId: string, tpCode: string | null): TeacherQuestion[] {
  const items = tpCode
    ? (banks.get(mapelId) ?? []).filter((it) => it.tpCode === tpCode)
    : asasPackages.get(mapelId) ?? [];
  return items.map((it, i) => toTeacherQuestion(it, i + 1));
}

export interface BankAssessmentRequest {
  mapelId: string;
  mode: 'TP' | 'ASAS';
  tpCodes: string[];
  judul?: string;
  durasiMenit?: number;
  acakSoal?: boolean;
  namaGuru?: string;
  namaSekolah?: string;
  rombel?: string;
}

export function buildBankAssessment(
  req: BankAssessmentRequest
): { draft: AssessmentDraft; questions: TeacherQuestion[] } | { error: string } {
  const subj = SUBJECTS.find((s) => s.id === req.mapelId);
  if (!subj) return { error: 'Mata pelajaran tidak dikenal.' };
  const bank = banks.get(subj.id) ?? [];
  if (!bank.length) {
    return { error: `Bank soal ${subj.nama} belum tersedia. Saat ini tersedia: Matematika.` };
  }

  let picked: BankItem[] = [];
  let jenis: 'SUMATIF_TP' | 'ASAS';
  if (req.mode === 'ASAS') {
    picked = asasPackages.get(subj.id) ?? [];
    jenis = 'ASAS';
    if (!picked.length) return { error: 'Paket ASAS untuk mata pelajaran ini belum tersedia.' };
  } else {
    const codes = Array.from(new Set((req.tpCodes ?? []).map(String))).slice(0, 12);
    if (!codes.length) return { error: 'Pilih minimal satu Tujuan Pembelajaran.' };
    const order = new Map(codes.map((c, i) => [c, i]));
    picked = bank
      .filter((it) => order.has(it.tpCode))
      .sort((a, b) => (order.get(a.tpCode)! - order.get(b.tpCode)!) || a.id.localeCompare(b.id));
    if (!picked.length) return { error: 'TP yang dipilih tidak ditemukan di bank soal.' };
    jenis = 'SUMATIF_TP';
  }

  const questions = picked.map((it, i) => toTeacherQuestion(it, i + 1));
  const defaultDurasi = jenis === 'ASAS' ? 90 : Math.min(180, Math.max(30, Math.round(questions.length * 2.4)));
  const durasi = typeof req.durasiMenit === 'number' && !Number.isNaN(req.durasiMenit)
    ? Math.max(10, Math.min(240, Math.round(req.durasiMenit)))
    : defaultDurasi;

  const tpCodes = Array.from(new Set(questions.map((q) => q.tpCode)));
  const judulDefault = jenis === 'ASAS'
    ? `ASAS ${subj.nama} Kelas ${subj.kelas}`
    : `Sumatif ${subj.nama} ${tpCodes.join(', ')}`;

  const countType = (t: QuestionType) => questions.filter((q) => q.type === t).length;
  const countCog = (c: CognitiveLevel) => questions.filter((q) => q.cognitiveLevel === c).length;

  const draft: AssessmentDraft = {
    judul: (req.judul ?? '').trim().slice(0, 160) || judulDefault,
    jenjang: 'SD',
    fase: 'C',
    kelas: subj.kelas,
    mataPelajaranNama: subj.nama,
    selectedTps: tpCodes.map((code) => {
      const q = questions.find((x) => x.tpCode === code)!;
      return {
        id: code,
        subject_name: subj.nama,
        phase: 'C',
        grade: subj.kelas,
        element: q.tpElement,
        tp_code: code,
        tp_text: q.tpText,
        material_scope: picked.find((x) => x.tpCode === code)?.bab ?? '',
      };
    }),
    jumlahSoal: questions.length,
    distribusiTipeSoal: { PG: countType('PG'), MCMA: countType('MCMA'), KATEGORI: countType('KATEGORI') },
    distribusiKognitif: { C1: countCog('C1'), C2: countCog('C2'), C3: countCog('C3'), C4: countCog('C4'), C5: countCog('C5'), C6: countCog('C6') },
    durasiMenit: durasi,
    acakSoal: req.acakSoal !== false,
    sumber: 'bank',
    jenisAsesmen: jenis,
    namaGuru: (req.namaGuru ?? '').trim().slice(0, 100) || undefined,
    namaSekolah: (req.namaSekolah ?? '').trim().slice(0, 120) || undefined,
    rombel: (req.rombel ?? '').trim().slice(0, 30) || undefined,
  };
  return { draft, questions };
}

/** Peta kode TP -> bab (untuk laporan). */
export function getTpBabMap(): Map<string, string> {
  const m = new Map<string, string>();
  for (const items of banks.values()) {
    for (const it of items) m.set(it.tpCode, it.bab);
  }
  return m;
}
