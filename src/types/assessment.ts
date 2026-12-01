export type PageId =
  | 'dashboard'
  | 'buat-asesmen'
  | 'konfigurasi-ai'
  | 'tinjau-soal'
  | 'pengerjaan-murid'
  | 'katalog-tp'
  | 'panduan'
  | 'pengaturan'
  | 'bank-soal'
  | 'hasil-analisis';

/**
 * Ruang lingkup produk terkunci khusus SD Fase C (Kelas 5 dan Kelas 6).
 */
export type JenjangPendidikan = 'SD';
export type FaseKurikulum = 'C';
export type KelasFaseC = 5 | 6;

export type CognitiveLevel = 'C1' | 'C2' | 'C3' | 'C4' | 'C5' | 'C6';
export type CognitiveDistribution = Record<CognitiveLevel, number>;

/**
 * Tiga bentuk soal asesmen sumatif SD Fase C.
 * - PG: Pilihan Ganda Tunggal (A–D, tepat 1 jawaban benar)
 * - MCMA: Pilihan Ganda Kompleks MCMA (beberapa pilihan benar, murid memilih semua yang benar)
 * - KATEGORI: Pilihan Ganda Kompleks Kategori (3 pernyataan dalam 1 stimulus, masing-masing Benar/Salah)
 */
export type QuestionType = 'PG' | 'MCMA' | 'KATEGORI';
export type QuestionTypeDistribution = Record<QuestionType, number>;

export type OptionLabel = 'A' | 'B' | 'C' | 'D';
export type StatementId = 'P1' | 'P2' | 'P3';

/** Level kognitif kerangka TKA (Pemahaman, Aplikasi, Penalaran). */
export type LevelTka = 'Pemahaman' | 'Aplikasi' | 'Penalaran';

/** Stimulus tabel (header + baris) untuk soal bank. */
export interface StimulusTabel {
  judul?: string;
  header: string[];
  rows: string[][];
}

/** Stimulus gambar SVG yang dibuat dari bank soal (bukan unggahan pengguna). */
export interface StimulusGambar {
  svg: string;
  alt: string;
}

/** Media stimulus tambahan yang boleh menyertai sebuah soal. */
export interface StimulusMediaFields {
  levelTka?: LevelTka;
  stimulusTabel?: StimulusTabel;
  stimulusGambar?: StimulusGambar;
}

export interface QuestionOption {
  label: OptionLabel;
  teks: string;
}

export interface CategoryStatement {
  id: StatementId;
  teks: string;
}

export interface SubjectItem {
  id: string;
  nama: string;
  singkatan: string;
  deskripsiSingkat: string;
  fokusFaseC: string;
}

export interface LearningObjective {
  id: string;
  kode: string;
  mataPelajaranId: string;
  mataPelajaranNama: string;
  jenjang: JenjangPendidikan;
  fase: FaseKurikulum;
  kelas: KelasFaseC;
  elemen: string;
  rumusan: string;
  ruangLingkupMateri: string;
  sumberDokumen: string;
  isMockData: true;
}

/**
 * Representasi baris dari view Supabase `public.v_learning_objectives_catalog`.
 */
export interface CatalogLearningObjective {
  id: string;
  subject_name: string;
  phase: FaseKurikulum;
  grade: KelasFaseC;
  element: string;
  tp_code: string;
  tp_text: string;
  material_scope: string;
}

export interface AssessmentDraft {
  judul: string;
  jenjang: JenjangPendidikan;
  fase: FaseKurikulum;
  kelas: KelasFaseC | null;
  mataPelajaranNama: string;
  selectedTps: CatalogLearningObjective[];
  jumlahSoal: number;
  distribusiTipeSoal: QuestionTypeDistribution;
  distribusiKognitif: CognitiveDistribution;
  durasiMenit: number;
  acakSoal: boolean;
  /** Sumber soal: dibuat AI (BYOK) atau diambil dari bank soal bawaan. */
  sumber?: 'ai' | 'bank';
  /** Jenis asesmen bank soal: sumatif per TP atau ASAS. */
  jenisAsesmen?: 'SUMATIF_TP' | 'ASAS';
  /** Nama guru/kelas (opsional) untuk kop daftar nilai. */
  namaGuru?: string;
  namaSekolah?: string;
  rombel?: string;
}

/**
 * Soal lengkap milik guru (disimpan aman di server bersama kunci jawaban).
 */
export interface TeacherQuestion extends StimulusMediaFields {
  id: string;
  nomor: number;
  type: QuestionType;
  cognitiveLevel: CognitiveLevel;
  tpCode: string;
  tpGrade: KelasFaseC;
  tpElement: string;
  tpText: string;
  indikatorSoal: string;
  stimulus: string;
  pertanyaan: string;
  opsi?: QuestionOption[];
  pernyataan?: CategoryStatement[];
  kunciPg?: OptionLabel;
  kunciMcma?: OptionLabel[];
  kunciKategori?: Record<StatementId, boolean>;
  pembahasan: string;
  approved: boolean;
}

/**
 * Soal publik yang dikirim ke browser murid sebelum selesai.
 * TIDAK PERNAH memuat kunci jawaban maupun pembahasan.
 */
export interface PublicStudentQuestion extends StimulusMediaFields {
  id: string;
  nomorUrut: number;
  type: QuestionType;
  cognitiveLevel: CognitiveLevel;
  tpCode: string;
  tpGrade: KelasFaseC;
  stimulus: string;
  pertanyaan: string;
  opsi?: QuestionOption[];
  pernyataan?: CategoryStatement[];
}

export interface TeacherAssessmentRecord {
  id: string;
  code: string | null;
  status: 'draft_review' | 'published';
  createdAt: string;
  publishedAt: string | null;
  providerName: string;
  draft: AssessmentDraft;
  questions: TeacherQuestion[];
}

export interface StudentAnswerPayload {
  pg?: OptionLabel | null;
  mcma?: OptionLabel[];
  kategori?: Partial<Record<StatementId, boolean>>;
}

export type StudentAnswersMap = Record<string, StudentAnswerPayload>;

export interface ActiveStudentSession {
  sessionId: string;
  sessionToken: string;
  assessmentId: string;
  assessmentCode: string;
  judul: string;
  mataPelajaranNama: string;
  jenjang: JenjangPendidikan;
  fase: FaseKurikulum;
  kelasPeserta: KelasFaseC;
  durasiMenit: number;
  acakSoal: boolean;
  studentName: string;
  studentClass: KelasFaseC;
  studentAbsen: string;
  startedAt: string;
  expiresAt: string;
  questions: PublicStudentQuestion[];
  savedAnswers: StudentAnswersMap;
  lastSavedAt: string | null;
}

export interface GradedStatementDetail {
  id: StatementId;
  teks: string;
  jawabanMurid: boolean | null;
  kunciJawaban: boolean;
  benar: boolean;
}

export interface GradedQuestionResult extends StimulusMediaFields {
  questionId: string;
  nomorUrut: number;
  type: QuestionType;
  cognitiveLevel: CognitiveLevel;
  tpCode: string;
  tpGrade: KelasFaseC;
  indikatorSoal: string;
  stimulus: string;
  pertanyaan: string;
  opsi?: QuestionOption[];
  pernyataan?: GradedStatementDetail[];
  jawabanMurid: StudentAnswerPayload;
  kunciPg?: OptionLabel;
  kunciMcma?: OptionLabel[];
  kunciKategori?: Record<StatementId, boolean>;
  pembahasan: string;
  skorDiperoleh: number;
  skorMaksimal: number;
  statusJawaban: 'benar' | 'sebagian' | 'salah' | 'kosong';
  keteranganPenilaian: string;
}

export interface TypeScoreSummary {
  type: QuestionType;
  jumlahSoal: number;
  skorDiperoleh: number;
  skorMaksimal: number;
  persentase: number;
}

export interface TpScoreSummary {
  tpCode: string;
  tpGrade: KelasFaseC;
  jumlahSoal: number;
  skorDiperoleh: number;
  skorMaksimal: number;
  persentase: number;
}

export interface AssessmentSubmissionResult {
  sessionId: string;
  assessmentCode: string;
  judul: string;
  mataPelajaranNama: string;
  studentName: string;
  studentClass: KelasFaseC;
  studentAbsen: string;
  submittedAt: string;
  autoSubmittedByTimeout: boolean;
  totalSkorDiperoleh: number;
  totalSkorMaksimal: number;
  nilaiAkhir: number;
  ringkasanTipe: TypeScoreSummary[];
  ringkasanTp: TpScoreSummary[];
  rincianSoal: GradedQuestionResult[];
}

export interface TeacherSessionSummary {
  sessionId: string;
  studentName: string;
  studentClass: KelasFaseC;
  studentAbsen: string;
  status: 'in_progress' | 'submitted';
  startedAt: string;
  submittedAt: string | null;
  nilaiAkhir: number | null;
  totalSkorDiperoleh: number | null;
  totalSkorMaksimal: number | null;
  duplicateWarning: boolean;
}

export interface GuideStep {
  judul: string;
  uraian: string;
}

export interface GuideSection {
  id: string;
  urutan: string;
  judul: string;
  ringkasan: string;
  langkah: GuideStep[];
  catatanPenting?: string;
}

export interface AiProviderOption {
  id: string;
  nama: string;
  penyedia: string;
  modelRencana: string;
  deskripsi: string;
}

/* ------------------------------------------------------------------ */
/* Bank soal & laporan analisis                                         */
/* ------------------------------------------------------------------ */

export interface BankTpSummary {
  tpCode: string;
  tpText: string;
  tpElement: string;
  bab: string;
  jumlah: Record<QuestionType, number>;
  jumlahLevel: Record<LevelTka, number>;
}

export interface BankSubjectSummary {
  id: string;
  nama: string;
  kelas: KelasFaseC;
  tersedia: boolean;
  tps: BankTpSummary[];
  asas: { jumlahSoal: number; jumlah: Record<QuestionType, number> } | null;
}

export interface BankCatalogResponse {
  mapel: BankSubjectSummary[];
}

export interface BankAssessmentCreated {
  assessment: TeacherAssessmentRecord;
  teacherToken: string;
  teacherKey: string;
}

export interface ItemAnalysis {
  questionId: string;
  nomor: number;
  tpCode: string;
  type: QuestionType;
  levelTka?: LevelTka;
  cognitiveLevel: CognitiveLevel;
  indikatorSoal: string;
  pertanyaan: string;
  kunci: string;
  jumlahMenjawab: number;
  persenBenar: number;
  kategoriKesukaran: 'Mudah' | 'Sedang' | 'Sukar';
  dayaBeda: number | null;
  kategoriDayaBeda: 'Baik' | 'Cukup' | 'Perlu Revisi' | '-';
  distribusiOpsi?: Record<string, number>;
  pengecohDominan?: string | null;
}

export interface TpAnalysis {
  tpCode: string;
  tpText: string;
  bab: string;
  jumlahSoal: number;
  rataPersen: number;
  jumlahTuntas: number;
  jumlahBelum: number;
  muridBelum: string[];
  status: 'Tuntas Klasikal' | 'Remedial Kelompok' | 'Pembelajaran Ulang';
  rekomendasi: string;
}

export interface StudentReportRow {
  sessionId: string;
  nama: string;
  absen: string;
  kelas: KelasFaseC;
  status: 'selesai' | 'mengerjakan';
  nilai: number | null;
  totalSkor: number | null;
  skorMaksimal: number | null;
  ketuntasan: 'Tuntas' | 'Belum Tuntas' | '-';
  submittedAt: string | null;
  autoSubmit: boolean;
  perTp: Record<string, number>;
  perTipe: Partial<Record<QuestionType, number>>;
  perLevel: Partial<Record<LevelTka, number>>;
  tpBelumTuntas: string[];
  rekomendasi: string;
  duplikat: boolean;
}

export interface AssessmentReport {
  info: {
    id: string;
    code: string | null;
    judul: string;
    mataPelajaranNama: string;
    kelas: KelasFaseC | null;
    jenisAsesmen: string;
    jumlahSoal: number;
    durasiMenit: number;
    createdAt: string;
    namaGuru?: string;
    namaSekolah?: string;
    rombel?: string;
  };
  kktp: number;
  peserta: { total: number; selesai: number; mengerjakan: number };
  statistik: {
    rata: number;
    tertinggi: number;
    terendah: number;
    median: number;
    persenTuntas: number;
  } | null;
  siswa: StudentReportRow[];
  butir: ItemAnalysis[];
  tp: TpAnalysis[];
  level: { level: LevelTka; rataPersen: number; jumlahSoal: number }[];
  rekomendasiKelas: string[];
}
