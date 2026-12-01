import { useEffect, useMemo, useState } from 'react';
import {
  BarChart3,
  CheckCircle2,
  ClipboardList,
  Copy,
  Eye,
  KeyRound,
  Library,
  Loader2,
  Lock,
  Play,
  X,
} from 'lucide-react';
import { LEVEL_BADGE, StimulusMedia } from '../components/StimulusMedia';
import {
  createBankAssessment,
  fetchBankCatalog,
  fetchBankPreview,
  getKodeAksesGuru,
  saveToVault,
  setKodeAksesGuru,
  vaultEntryFrom,
  type BankCatalogFull,
  type VaultEntry,
} from '../services/bankApi';
import type { BankAssessmentCreated, BankTpSummary, TeacherQuestion } from '../types/assessment';

interface BankSoalPageProps {
  onOpenStudentMode: (code: string) => void;
  onOpenReport: (entry: VaultEntry) => void;
}

const TYPE_NAMA: Record<string, string> = { PG: 'PG', MCMA: 'PG Kompleks', KATEGORI: 'Benar–Salah' };

function CopyButton({ value }: { value: string }) {
  const [done, setDone] = useState(false);
  return (
    <button
      type="button"
      onClick={() => {
        void navigator.clipboard?.writeText(value).then(() => {
          setDone(true);
          window.setTimeout(() => setDone(false), 1500);
        });
      }}
      className="inline-flex items-center gap-1 text-xs font-semibold text-cerulean-600 hover:text-navy-900"
    >
      {done ? <CheckCircle2 className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
      {done ? 'Tersalin' : 'Salin'}
    </button>
  );
}

export function PreviewQuestions({ questions, showKey }: { questions: TeacherQuestion[]; showKey: boolean }) {
  return (
    <ol className="space-y-5">
      {questions.map((q, i) => (
        <li key={q.id} className="border border-slate-200 rounded-2xl p-4 sm:p-5 bg-white space-y-3 break-inside-avoid">
          <div className="flex flex-wrap items-center gap-2 text-xs">
            <span className="font-mono font-bold text-navy-900">No. {i + 1}</span>
            <span className="px-2 py-0.5 rounded-full border border-slate-200 bg-slate-50 font-semibold">{TYPE_NAMA[q.type]}</span>
            {q.levelTka && (
              <span className={`px-2 py-0.5 rounded-full border font-semibold ${LEVEL_BADGE[q.levelTka]}`}>{q.levelTka}</span>
            )}
            <span className="font-mono text-toska-600">{q.tpCode}</span>
            <span className="text-slate-500">{q.indikatorSoal}</span>
          </div>
          <StimulusMedia compact stimulus={q.stimulus} tabel={q.stimulusTabel} gambar={q.stimulusGambar} />
          <p className="text-sm sm:text-[15px] font-semibold text-navy-900">{q.pertanyaan}</p>
          {q.opsi && (
            <ul className="grid sm:grid-cols-2 gap-2 text-sm">
              {q.opsi.map((o) => {
                const isKey = showKey && (q.type === 'PG' ? q.kunciPg === o.label : (q.kunciMcma ?? []).includes(o.label));
                return (
                  <li
                    key={o.label}
                    className={`px-3 py-2 rounded-xl border ${isKey ? 'bg-teal-50 border-teal-300 font-semibold' : 'bg-white border-slate-200'}`}
                  >
                    <strong className="font-mono mr-1.5">{o.label}.</strong>
                    {o.teks}
                  </li>
                );
              })}
            </ul>
          )}
          {q.pernyataan && (
            <table className="w-full text-sm border-collapse">
              <thead>
                <tr className="bg-slate-50">
                  <th className="border border-slate-200 px-2 py-1 text-left">Pernyataan</th>
                  <th className="border border-slate-200 px-2 py-1 w-20">Benar</th>
                  <th className="border border-slate-200 px-2 py-1 w-20">Salah</th>
                </tr>
              </thead>
              <tbody>
                {q.pernyataan.map((p) => {
                  const k = showKey ? q.kunciKategori?.[p.id] : undefined;
                  return (
                    <tr key={p.id}>
                      <td className="border border-slate-200 px-2 py-1">{p.teks}</td>
                      <td className="border border-slate-200 px-2 py-1 text-center">{k === true ? '✔' : '○'}</td>
                      <td className="border border-slate-200 px-2 py-1 text-center">{k === false ? '✔' : '○'}</td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          )}
          {showKey && q.pembahasan && (
            <p className="text-xs text-slate-600 bg-toska-50 border border-teal-100 rounded-lg px-3 py-2">
              <strong className="text-toska-600">Pembahasan:</strong> {q.pembahasan}
            </p>
          )}
        </li>
      ))}
    </ol>
  );
}

export function BankSoalPage({ onOpenStudentMode, onOpenReport }: BankSoalPageProps) {
  const [catalog, setCatalog] = useState<BankCatalogFull | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [mapelId, setMapelId] = useState('MTK');
  const [mode, setMode] = useState<'TP' | 'ASAS'>('TP');
  const [selected, setSelected] = useState<string[]>([]);
  const [judul, setJudul] = useState('');
  const [durasi, setDurasi] = useState<number | ''>('');
  const [acak, setAcak] = useState(true);
  const [namaGuru, setNamaGuru] = useState('');
  const [namaSekolah, setNamaSekolah] = useState('');
  const [rombel, setRombel] = useState('');
  const [kodeAkses, setKodeAkses] = useState(getKodeAksesGuru());
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [created, setCreated] = useState<BankAssessmentCreated | null>(null);
  const [preview, setPreview] = useState<{ title: string; questions: TeacherQuestion[]; hidden: boolean } | null>(null);
  const [previewLoading, setPreviewLoading] = useState<string | null>(null);

  useEffect(() => {
    fetchBankCatalog()
      .then(setCatalog)
      .catch((e: unknown) => setLoadError(e instanceof Error ? e.message : 'Gagal memuat bank soal.'));
  }, []);

  const subject = catalog?.mapel.find((m) => m.id === mapelId) ?? null;

  const grouped = useMemo(() => {
    const g = new Map<string, BankTpSummary[]>();
    for (const tp of subject?.tps ?? []) {
      const arr = g.get(tp.bab) ?? [];
      arr.push(tp);
      g.set(tp.bab, arr);
    }
    return Array.from(g.entries());
  }, [subject]);

  const totalSoal = mode === 'ASAS'
    ? subject?.asas?.jumlahSoal ?? 0
    : (subject?.tps ?? []).filter((t) => selected.includes(t.tpCode)).reduce((a, t) => a + t.jumlah.PG + t.jumlah.MCMA + t.jumlah.KATEGORI, 0);
  const durasiDefault = mode === 'ASAS' ? 90 : Math.min(180, Math.max(30, Math.round(totalSoal * 2.4)));

  const toggle = (code: string) =>
    setSelected((prev) => (prev.includes(code) ? prev.filter((c) => c !== code) : [...prev, code]));

  const openPreview = async (tp: string | null, title: string) => {
    setPreviewLoading(tp ?? 'ASAS');
    setError(null);
    try {
      setKodeAksesGuru(kodeAkses);
      const res = await fetchBankPreview(mapelId, tp);
      setPreview({ title, questions: res.questions, hidden: res.kunciDisembunyikan });
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : 'Gagal memuat pratinjau.');
    } finally {
      setPreviewLoading(null);
    }
  };

  const submit = async () => {
    setError(null);
    if (mode === 'TP' && !selected.length) {
      setError('Pilih minimal satu Tujuan Pembelajaran.');
      return;
    }
    setBusy(true);
    try {
      setKodeAksesGuru(kodeAkses);
      const res = await createBankAssessment({
        mapelId,
        mode,
        tpCodes: selected,
        judul: judul || undefined,
        durasiMenit: typeof durasi === 'number' ? durasi : undefined,
        acakSoal: acak,
        namaGuru,
        namaSekolah,
        rombel,
      });
      saveToVault(vaultEntryFrom(res.assessment, res.teacherToken, res.teacherKey));
      setCreated(res);
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : 'Gagal membuat asesmen.');
    } finally {
      setBusy(false);
    }
  };

  if (loadError) {
    return <div className="bg-red-50 border border-red-200 text-red-800 rounded-2xl p-6">{loadError}</div>;
  }
  if (!catalog) {
    return (
      <div className="flex items-center gap-3 text-slate-600 p-10">
        <Loader2 className="w-5 h-5 animate-spin" /> Memuat bank soal…
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <section className="bg-white border border-slate-200 rounded-2xl p-6 sm:p-8">
        <div className="flex items-start gap-4">
          <div className="w-11 h-11 rounded-2xl bg-sky-50 text-cerulean-600 flex items-center justify-center shrink-0">
            <Library className="w-6 h-6" />
          </div>
          <div className="space-y-1.5">
            <h1 className="text-xl sm:text-2xl font-bold text-navy-900">Bank Soal Kerangka TKA</h1>
            <p className="text-sm text-slate-600 max-w-3xl">
              Setiap Tujuan Pembelajaran berisi 25 soal siap pakai: 15 pilihan ganda, 5 pilihan ganda kompleks, dan 5 benar–salah,
              dengan level kognitif Pemahaman, Aplikasi, dan Penalaran. Stimulus berupa cerita, tabel, dan gambar. Skor dihitung otomatis
              dan pengerjaan memakai timer.
            </p>
            {!catalog.penyimpananPermanen && (
              <p className="text-xs text-amber-700 bg-amber-50 border border-amber-200 rounded-lg px-3 py-2 inline-block">
                Penyimpanan permanen (Supabase) belum aktif di server: hasil murid akan hilang bila server dimulai ulang.
              </p>
            )}
          </div>
        </div>
      </section>

      {created && (
        <section className="bg-teal-50 border border-teal-200 rounded-2xl p-6 space-y-4">
          <div className="flex items-center gap-2 text-toska-600 font-bold">
            <CheckCircle2 className="w-5 h-5" /> Asesmen diterbitkan: {created.assessment.draft.judul}
          </div>
          <div className="grid sm:grid-cols-2 gap-4">
            <div className="bg-white rounded-xl border border-teal-200 p-4">
              <p className="text-xs text-slate-500">Kode asesmen untuk murid</p>
              <p className="text-3xl font-mono font-bold text-navy-900 tracking-wider">{created.assessment.code}</p>
              <CopyButton value={created.assessment.code ?? ''} />
            </div>
            <div className="bg-white rounded-xl border border-teal-200 p-4">
              <p className="text-xs text-slate-500 flex items-center gap-1">
                <KeyRound className="w-3.5 h-3.5" /> Kode guru (simpan, jangan dibagikan ke murid)
              </p>
              <p className="text-3xl font-mono font-bold text-navy-900 tracking-wider">{created.teacherKey}</p>
              <CopyButton value={created.teacherKey} />
              <p className="text-[11px] text-slate-500 mt-1">Dipakai untuk membuka hasil &amp; analisis dari perangkat lain.</p>
            </div>
          </div>
          <p className="text-sm text-slate-700">
            {created.assessment.questions.length} soal · durasi {created.assessment.draft.durasiMenit} menit ·{' '}
            {created.assessment.draft.acakSoal ? 'urutan soal diacak per murid' : 'urutan soal tetap'}.
          </p>
          <div className="flex flex-wrap gap-2">
            <button
              type="button"
              onClick={() => onOpenStudentMode(created.assessment.code ?? '')}
              className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-navy-900 text-white text-sm font-semibold hover:bg-navy-800"
            >
              <Play className="w-4 h-4" /> Coba sebagai murid
            </button>
            <button
              type="button"
              onClick={() => onOpenReport(vaultEntryFrom(created.assessment, created.teacherToken, created.teacherKey))}
              className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-white border border-slate-300 text-navy-900 text-sm font-semibold hover:bg-slate-50"
            >
              <BarChart3 className="w-4 h-4" /> Hasil &amp; analisis
            </button>
            <button
              type="button"
              onClick={() => setCreated(null)}
              className="inline-flex items-center gap-2 px-4 py-2 rounded-xl text-slate-600 text-sm hover:bg-white"
            >
              Buat asesmen lain
            </button>
          </div>
        </section>
      )}

      <section className="bg-white border border-slate-200 rounded-2xl p-6 space-y-5">
        <div className="space-y-2">
          <p className="text-sm font-semibold text-navy-900">1. Mata pelajaran</p>
          <div className="flex flex-wrap gap-2">
            {catalog.mapel.map((m) => (
              <button
                key={m.id}
                type="button"
                disabled={!m.tersedia}
                onClick={() => {
                  setMapelId(m.id);
                  setSelected([]);
                }}
                className={`px-3.5 py-2 rounded-xl border text-sm font-semibold transition-colors ${
                  m.id === mapelId
                    ? 'bg-navy-900 text-white border-navy-900'
                    : m.tersedia
                    ? 'bg-white text-navy-900 border-slate-300 hover:bg-slate-50'
                    : 'bg-slate-50 text-slate-400 border-slate-200 cursor-not-allowed'
                }`}
              >
                {m.nama}
                {!m.tersedia && <span className="ml-1.5 text-[10px] font-normal">(segera)</span>}
              </button>
            ))}
          </div>
        </div>

        <div className="space-y-2">
          <p className="text-sm font-semibold text-navy-900">2. Jenis asesmen</p>
          <div className="inline-flex rounded-xl border border-slate-300 overflow-hidden">
            {(['TP', 'ASAS'] as const).map((m) => (
              <button
                key={m}
                type="button"
                onClick={() => setMode(m)}
                className={`px-4 py-2 text-sm font-semibold ${mode === m ? 'bg-cerulean-600 text-white' : 'bg-white text-navy-900 hover:bg-slate-50'}`}
              >
                {m === 'TP' ? 'Sumatif per TP' : 'ASAS (akhir semester)'}
              </button>
            ))}
          </div>
        </div>

        {mode === 'TP' ? (
          <div className="space-y-2">
            <p className="text-sm font-semibold text-navy-900">
              3. Pilih Tujuan Pembelajaran <span className="font-normal text-slate-500">(boleh lebih dari satu; 25 soal per TP)</span>
            </p>
            <div className="space-y-4">
              {grouped.map(([bab, tps]) => (
                <div key={bab} className="border border-slate-200 rounded-xl overflow-hidden">
                  <div className="bg-slate-50 px-4 py-2 text-sm font-bold text-navy-900">{bab}</div>
                  <ul className="divide-y divide-slate-100">
                    {tps.map((tp) => (
                      <li key={tp.tpCode} className="flex items-start gap-3 px-4 py-3">
                        <input
                          id={`tp-${tp.tpCode}`}
                          type="checkbox"
                          checked={selected.includes(tp.tpCode)}
                          onChange={() => toggle(tp.tpCode)}
                          className="mt-1 w-4 h-4 accent-cerulean-600"
                        />
                        <label htmlFor={`tp-${tp.tpCode}`} className="flex-1 cursor-pointer">
                          <span className="font-mono text-xs font-bold text-toska-600 mr-2">{tp.tpCode}</span>
                          <span className="text-sm text-slate-800">{tp.tpText}</span>
                          <span className="block text-[11px] text-slate-500 mt-0.5">
                            {tp.jumlah.PG} PG · {tp.jumlah.MCMA} PG kompleks · {tp.jumlah.KATEGORI} benar–salah · Pemahaman{' '}
                            {tp.jumlahLevel.Pemahaman} / Aplikasi {tp.jumlahLevel.Aplikasi} / Penalaran {tp.jumlahLevel.Penalaran}
                          </span>
                        </label>
                        <button
                          type="button"
                          onClick={() => void openPreview(tp.tpCode, `${tp.tpCode} — ${tp.tpText}`)}
                          className="inline-flex items-center gap-1 text-xs font-semibold text-cerulean-600 hover:text-navy-900 shrink-0"
                        >
                          {previewLoading === tp.tpCode ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Eye className="w-3.5 h-3.5" />}
                          Pratinjau
                        </button>
                      </li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </div>
        ) : (
          <div className="border border-slate-200 rounded-xl p-4 flex flex-wrap items-center justify-between gap-3">
            <div>
              <p className="text-sm font-bold text-navy-900">Paket ASAS {subject?.nama}</p>
              <p className="text-xs text-slate-600">
                {subject?.asas
                  ? `${subject.asas.jumlahSoal} soal baru (bukan dari latihan per TP) mencakup seluruh TP: ${subject.asas.jumlah.PG} PG, ${subject.asas.jumlah.MCMA} PG kompleks, ${subject.asas.jumlah.KATEGORI} benar–salah.`
                  : 'Paket ASAS belum tersedia.'}
              </p>
            </div>
            {subject?.asas && (
              <button
                type="button"
                onClick={() => void openPreview(null, `Paket ASAS ${subject.nama}`)}
                className="inline-flex items-center gap-1 text-sm font-semibold text-cerulean-600 hover:text-navy-900"
              >
                {previewLoading === 'ASAS' ? <Loader2 className="w-4 h-4 animate-spin" /> : <Eye className="w-4 h-4" />} Pratinjau paket
              </button>
            )}
          </div>
        )}

        <div className="space-y-2">
          <p className="text-sm font-semibold text-navy-900">4. Pengaturan</p>
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-3 text-sm">
            <label className="space-y-1">
              <span className="text-xs text-slate-600">Judul asesmen (opsional)</span>
              <input value={judul} onChange={(e) => setJudul(e.target.value)} placeholder={mode === 'ASAS' ? 'ASAS Matematika Kelas 5' : 'Sumatif Matematika …'}
                className="w-full px-3 py-2 rounded-lg border border-slate-300" />
            </label>
            <label className="space-y-1">
              <span className="text-xs text-slate-600">Durasi (menit)</span>
              <input type="number" min={10} max={240} value={durasi} placeholder={String(durasiDefault)}
                onChange={(e) => setDurasi(e.target.value ? Number(e.target.value) : '')}
                className="w-full px-3 py-2 rounded-lg border border-slate-300" />
            </label>
            <label className="flex items-center gap-2 pt-5">
              <input type="checkbox" checked={acak} onChange={(e) => setAcak(e.target.checked)} className="w-4 h-4 accent-cerulean-600" />
              <span>Acak urutan soal untuk setiap murid</span>
            </label>
            <label className="space-y-1">
              <span className="text-xs text-slate-600">Nama guru (untuk daftar nilai)</span>
              <input value={namaGuru} onChange={(e) => setNamaGuru(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-slate-300" />
            </label>
            <label className="space-y-1">
              <span className="text-xs text-slate-600">Nama sekolah</span>
              <input value={namaSekolah} onChange={(e) => setNamaSekolah(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-slate-300" />
            </label>
            <label className="space-y-1">
              <span className="text-xs text-slate-600">Rombel/kelas (mis. 5A)</span>
              <input value={rombel} onChange={(e) => setRombel(e.target.value)} className="w-full px-3 py-2 rounded-lg border border-slate-300" />
            </label>
            {catalog.wajibKodeAksesGuru && (
              <label className="space-y-1">
                <span className="text-xs text-slate-600 flex items-center gap-1"><Lock className="w-3 h-3" /> Kode akses guru sekolah</span>
                <input type="password" value={kodeAkses} onChange={(e) => setKodeAkses(e.target.value)}
                  className="w-full px-3 py-2 rounded-lg border border-slate-300" />
              </label>
            )}
          </div>
        </div>

        {error && <p className="text-sm text-red-700 bg-red-50 border border-red-200 rounded-lg px-3 py-2">{error}</p>}

        <div className="flex flex-wrap items-center gap-3 pt-2 border-t border-slate-100">
          <button
            type="button"
            disabled={busy || totalSoal === 0}
            onClick={() => void submit()}
            className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-cerulean-600 text-white font-semibold text-sm hover:bg-navy-800 disabled:opacity-50"
          >
            {busy ? <Loader2 className="w-4 h-4 animate-spin" /> : <ClipboardList className="w-4 h-4" />}
            Terbitkan asesmen ({totalSoal} soal)
          </button>
          <span className="text-xs text-slate-500">
            Durasi {typeof durasi === 'number' ? durasi : durasiDefault} menit. Kode murid langsung aktif setelah diterbitkan.
          </span>
        </div>
      </section>

      {preview && (
        <div className="fixed inset-0 z-50 bg-navy-950/50 flex justify-end" role="dialog" aria-modal="true">
          <div className="w-full max-w-3xl h-full bg-slate-50 overflow-y-auto">
            <div className="sticky top-0 bg-white border-b border-slate-200 px-5 py-3 flex items-center justify-between gap-3 z-10">
              <div className="min-w-0">
                <p className="text-sm font-bold text-navy-900 truncate">Pratinjau: {preview.title}</p>
                <p className="text-xs text-slate-500">
                  {preview.questions.length} soal
                  {preview.hidden ? ' · kunci jawaban disembunyikan (atur KODE_AKSES_GURU di server untuk menampilkannya)' : ' · kunci & pembahasan ditampilkan'}
                </p>
              </div>
              <button type="button" onClick={() => setPreview(null)} className="p-2 rounded-lg hover:bg-slate-100" aria-label="Tutup pratinjau">
                <X className="w-5 h-5" />
              </button>
            </div>
            <div className="p-5">
              <PreviewQuestions questions={preview.questions} showKey={!preview.hidden} />
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
