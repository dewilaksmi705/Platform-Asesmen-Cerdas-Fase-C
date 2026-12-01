import { useCallback, useEffect, useState } from 'react';
import {
  BarChart3,
  Download,
  KeyRound,
  Loader2,
  Printer,
  RefreshCw,
  Trash2,
} from 'lucide-react';
import {
  fetchReport,
  openWithTeacherKey,
  readVault,
  removeFromVault,
  saveToVault,
  vaultEntryFrom,
  type VaultEntry,
} from '../services/bankApi';
import type { AssessmentReport, QuestionType } from '../types/assessment';

interface HasilAnalisisPageProps {
  initialEntry: VaultEntry | null;
  onClearInitial: () => void;
}

type Tab = 'nilai' | 'tp' | 'butir' | 'rekomendasi';
const TABS: { id: Tab; label: string }[] = [
  { id: 'nilai', label: 'Daftar Nilai' },
  { id: 'tp', label: 'Analisis per TP' },
  { id: 'butir', label: 'Analisis Butir Soal' },
  { id: 'rekomendasi', label: 'Rekomendasi Tindak Lanjut' },
];
const TYPE_NAMA: Record<QuestionType, string> = { PG: 'PG', MCMA: 'PG Kompleks', KATEGORI: 'Benar–Salah' };

function id(n: number | null | undefined, digits = 1): string {
  if (n === null || n === undefined || Number.isNaN(n)) return '–';
  return n.toFixed(digits).replace(/\.0$/, '').replace('.', ',');
}

function tanggal(iso?: string | null): string {
  if (!iso) return '–';
  try {
    return new Date(iso).toLocaleString('id-ID', { dateStyle: 'medium', timeStyle: 'short' });
  } catch {
    return iso;
  }
}

function Bar({ value, kktp }: { value: number; kktp: number }) {
  const color = value >= kktp ? 'bg-teal-500' : value >= 60 ? 'bg-amber-400' : 'bg-rose-500';
  return (
    <div className="relative h-3 w-full bg-slate-100 rounded-full overflow-hidden">
      <div className={`h-full ${color}`} style={{ width: `${Math.max(0, Math.min(100, value))}%` }} />
      <div className="absolute top-0 h-full w-px bg-navy-900" style={{ left: `${kktp}%` }} title={`KKTP ${kktp}`} />
    </div>
  );
}

function downloadCsv(report: AssessmentReport) {
  const tpCodes = report.tp.map((t) => t.tpCode);
  const head = ['No', 'Absen', 'Nama', 'Kelas', 'Nilai', 'Ketuntasan', 'PG (%)', 'PG Kompleks (%)', 'Benar-Salah (%)',
    'Pemahaman (%)', 'Aplikasi (%)', 'Penalaran (%)', ...tpCodes.map((c) => `${c} (%)`), 'TP Belum Tuntas', 'Rekomendasi'];
  const rows = report.siswa.map((s, i) => [
    i + 1, s.absen, s.nama, s.kelas, s.nilai ?? '', s.ketuntasan,
    s.perTipe.PG ?? '', s.perTipe.MCMA ?? '', s.perTipe.KATEGORI ?? '',
    s.perLevel.Pemahaman ?? '', s.perLevel.Aplikasi ?? '', s.perLevel.Penalaran ?? '',
    ...tpCodes.map((c) => s.perTp[c] ?? ''), s.tpBelumTuntas.join(' '), s.rekomendasi,
  ]);
  const esc = (v: unknown) => {
    const str = typeof v === 'number' ? String(v).replace('.', ',') : String(v);
    return /[;"\n]/.test(str) ? `"${str.replace(/"/g, '""')}"` : str;
  };
  const csv = '﻿' + [head, ...rows].map((r) => r.map(esc).join(';')).join('\n');
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `Daftar_Nilai_${report.info.code ?? 'asesmen'}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}

export function HasilAnalisisPage({ initialEntry, onClearInitial }: HasilAnalisisPageProps) {
  const [vault, setVault] = useState<VaultEntry[]>(readVault());
  const [active, setActive] = useState<VaultEntry | null>(initialEntry);
  const [report, setReport] = useState<AssessmentReport | null>(null);
  const [kktp, setKktp] = useState(75);
  const [tab, setTab] = useState<Tab>('nilai');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [openCode, setOpenCode] = useState('');
  const [openKey, setOpenKey] = useState('');
  const [opening, setOpening] = useState(false);

  useEffect(() => {
    if (initialEntry) {
      setVault(saveToVault(initialEntry));
      onClearInitial();
    }
  }, [initialEntry, onClearInitial]);

  const load = useCallback(async (entry: VaultEntry, k: number) => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetchReport({ assessmentId: entry.id, teacherToken: entry.teacherToken, kktp: k });
      setReport(res.report);
    } catch (e: unknown) {
      setReport(null);
      setError(e instanceof Error ? e.message : 'Gagal memuat laporan.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    if (active) void load(active, kktp);
  }, [active, kktp, load]);

  const handleOpen = async () => {
    setOpening(true);
    setError(null);
    try {
      const res = await openWithTeacherKey(openCode, openKey);
      const entry = vaultEntryFrom(res.assessment, res.teacherToken, openKey.trim().toUpperCase());
      setVault(saveToVault(entry));
      setActive(entry);
      setOpenCode('');
      setOpenKey('');
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : 'Gagal membuka asesmen.');
    } finally {
      setOpening(false);
    }
  };

  const r = report;

  return (
    <div className="space-y-6">
      <section className="bg-white border border-slate-200 rounded-2xl p-6 print:hidden">
        <div className="flex items-start gap-4">
          <div className="w-11 h-11 rounded-2xl bg-sky-50 text-cerulean-600 flex items-center justify-center shrink-0">
            <BarChart3 className="w-6 h-6" />
          </div>
          <div className="space-y-1">
            <h1 className="text-xl sm:text-2xl font-bold text-navy-900">Hasil &amp; Analisis Ulangan</h1>
            <p className="text-sm text-slate-600 max-w-3xl">
              Daftar nilai siap cetak, analisis ketercapaian per TP dan per level kognitif, analisis butir (tingkat kesukaran, daya beda,
              pengecoh), serta rekomendasi remedial dan pengayaan.
            </p>
          </div>
        </div>

        <div className="grid lg:grid-cols-2 gap-5 mt-5">
          <div>
            <p className="text-sm font-semibold text-navy-900 mb-2">Asesmen saya (di perangkat ini)</p>
            {vault.length === 0 ? (
              <p className="text-sm text-slate-500">Belum ada. Buat asesmen di menu Bank Soal, atau buka dengan kode guru.</p>
            ) : (
              <ul className="divide-y divide-slate-100 border border-slate-200 rounded-xl max-h-64 overflow-y-auto">
                {vault.map((v) => (
                  <li key={v.id} className={`flex items-center gap-2 px-3 py-2 ${active?.id === v.id ? 'bg-sky-50' : ''}`}>
                    <button type="button" onClick={() => setActive(v)} className="flex-1 text-left min-w-0">
                      <span className="block text-sm font-semibold text-navy-900 truncate">{v.judul}</span>
                      <span className="block text-[11px] text-slate-500">
                        {v.code} · {v.jenis} · {v.jumlahSoal} soal · {tanggal(v.createdAt)}
                        {v.teacherKey ? ` · kode guru ${v.teacherKey}` : ''}
                      </span>
                    </button>
                    <button type="button" aria-label="Hapus dari daftar" onClick={() => {
                      setVault(removeFromVault(v.id));
                      if (active?.id === v.id) { setActive(null); setReport(null); }
                    }} className="p-1.5 text-slate-400 hover:text-red-600">
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </div>
          <div>
            <p className="text-sm font-semibold text-navy-900 mb-2 flex items-center gap-1"><KeyRound className="w-4 h-4" /> Buka dengan kode guru</p>
            <div className="flex flex-wrap gap-2">
              <input value={openCode} onChange={(e) => setOpenCode(e.target.value)} placeholder="Kode asesmen (AC-…)"
                className="flex-1 min-w-[140px] px-3 py-2 rounded-lg border border-slate-300 text-sm font-mono uppercase" />
              <input value={openKey} onChange={(e) => setOpenKey(e.target.value)} placeholder="Kode guru"
                className="flex-1 min-w-[120px] px-3 py-2 rounded-lg border border-slate-300 text-sm font-mono uppercase" />
              <button type="button" disabled={opening || !openCode || !openKey} onClick={() => void handleOpen()}
                className="px-4 py-2 rounded-lg bg-navy-900 text-white text-sm font-semibold disabled:opacity-50">
                {opening ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Buka'}
              </button>
            </div>
            <p className="text-[11px] text-slate-500 mt-1">Kode guru muncul saat asesmen diterbitkan dari Bank Soal.</p>
          </div>
        </div>
        {error && <p className="mt-4 text-sm text-red-700 bg-red-50 border border-red-200 rounded-lg px-3 py-2">{error}</p>}
      </section>

      {active && (
        <section className="bg-white border border-slate-200 rounded-2xl p-6 space-y-5 print:border-0 print:p-0">
          <div className="flex flex-wrap items-center gap-3 justify-between print:hidden">
            <div className="flex flex-wrap gap-1 bg-slate-100 rounded-xl p-1">
              {TABS.map((t) => (
                <button key={t.id} type="button" onClick={() => setTab(t.id)}
                  className={`px-3 py-1.5 rounded-lg text-sm font-semibold ${tab === t.id ? 'bg-white text-navy-900 shadow-sm' : 'text-slate-600 hover:text-navy-900'}`}>
                  {t.label}
                </button>
              ))}
            </div>
            <div className="flex flex-wrap items-center gap-2 text-sm">
              <label className="flex items-center gap-1.5">
                KKTP
                <input type="number" min={0} max={100} value={kktp}
                  onChange={(e) => setKktp(Math.max(0, Math.min(100, Number(e.target.value) || 0)))}
                  className="w-16 px-2 py-1.5 rounded-lg border border-slate-300" />
              </label>
              <button type="button" onClick={() => void load(active, kktp)} className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg border border-slate-300 hover:bg-slate-50">
                <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} /> Muat ulang
              </button>
              {r && (
                <button type="button" onClick={() => downloadCsv(r)} className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg border border-slate-300 hover:bg-slate-50">
                  <Download className="w-4 h-4" /> Excel (CSV)
                </button>
              )}
              <button type="button" onClick={() => window.print()} className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg bg-navy-900 text-white hover:bg-navy-800">
                <Printer className="w-4 h-4" /> Cetak
              </button>
            </div>
          </div>

          {loading && !r && (
            <div className="flex items-center gap-2 text-slate-600"><Loader2 className="w-4 h-4 animate-spin" /> Menyusun laporan…</div>
          )}

          {r && (
            <>
              {/* Kop laporan (juga tampil saat dicetak) */}
              <header className="border-b-2 border-navy-900 pb-3">
                {r.info.namaSekolah && <p className="text-center text-base font-bold uppercase">{r.info.namaSekolah}</p>}
                <p className="text-center text-lg font-bold text-navy-900">
                  {TABS.find((t) => t.id === tab)?.label.toUpperCase()} — {r.info.jenisAsesmen.toUpperCase()}
                </p>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-x-6 gap-y-1 text-xs mt-3">
                  <p><span className="text-slate-500">Asesmen:</span> {r.info.judul}</p>
                  <p><span className="text-slate-500">Mata pelajaran:</span> {r.info.mataPelajaranNama}</p>
                  <p><span className="text-slate-500">Kelas/Rombel:</span> {r.info.kelas ?? '–'}{r.info.rombel ? ` / ${r.info.rombel}` : ''}</p>
                  <p><span className="text-slate-500">Kode:</span> <span className="font-mono">{r.info.code}</span></p>
                  <p><span className="text-slate-500">Jumlah soal:</span> {r.info.jumlahSoal}</p>
                  <p><span className="text-slate-500">Durasi:</span> {r.info.durasiMenit} menit</p>
                  <p><span className="text-slate-500">KKTP:</span> {r.kktp}</p>
                  <p><span className="text-slate-500">Peserta:</span> {r.peserta.selesai} selesai{r.peserta.mengerjakan ? `, ${r.peserta.mengerjakan} belum` : ''}</p>
                </div>
              </header>

              {r.statistik && (
                <div className="grid grid-cols-2 sm:grid-cols-5 gap-3 break-inside-avoid">
                  {[
                    ['Rata-rata', id(r.statistik.rata)],
                    ['Tertinggi', id(r.statistik.tertinggi)],
                    ['Terendah', id(r.statistik.terendah)],
                    ['Median', id(r.statistik.median)],
                    ['Tuntas', `${id(r.statistik.persenTuntas)}%`],
                  ].map(([k, v]) => (
                    <div key={k} className="border border-slate-200 rounded-xl px-3 py-2">
                      <p className="text-[11px] text-slate-500">{k}</p>
                      <p className="text-xl font-bold text-navy-900 tabular-nums">{v}</p>
                    </div>
                  ))}
                </div>
              )}

              {tab === 'nilai' && (
                <div className="overflow-x-auto">
                  <table className="w-full text-xs sm:text-sm border-collapse">
                    <thead>
                      <tr className="bg-slate-100 text-navy-900">
                        {['No', 'Absen', 'Nama Murid', 'Nilai', 'Ketuntasan', 'PG', 'PG Kompleks', 'B–S', 'Pemahaman', 'Aplikasi', 'Penalaran', 'TP Belum Tuntas'].map((h) => (
                          <th key={h} className="border border-slate-300 px-2 py-1.5 text-left whitespace-nowrap">{h}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {r.siswa.length === 0 && (
                        <tr><td colSpan={12} className="border border-slate-300 px-2 py-4 text-center text-slate-500">Belum ada murid yang mengerjakan.</td></tr>
                      )}
                      {r.siswa.map((s, i) => (
                        <tr key={s.sessionId} className={s.ketuntasan === 'Belum Tuntas' ? 'bg-rose-50/60' : ''}>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{i + 1}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{s.absen}</td>
                          <td className="border border-slate-300 px-2 py-1">
                            {s.nama}
                            {s.duplikat && <span className="ml-1 text-[10px] text-amber-700">(ganda)</span>}
                            {s.autoSubmit && <span className="ml-1 text-[10px] text-slate-500">(waktu habis)</span>}
                          </td>
                          <td className="border border-slate-300 px-2 py-1 font-bold tabular-nums">{s.status === 'selesai' ? id(s.nilai) : 'Belum'}</td>
                          <td className="border border-slate-300 px-2 py-1 whitespace-nowrap">{s.ketuntasan}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{id(s.perTipe.PG)}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{id(s.perTipe.MCMA)}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{id(s.perTipe.KATEGORI)}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{id(s.perLevel.Pemahaman)}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{id(s.perLevel.Aplikasi)}</td>
                          <td className="border border-slate-300 px-2 py-1 tabular-nums">{id(s.perLevel.Penalaran)}</td>
                          <td className="border border-slate-300 px-2 py-1 font-mono text-[11px]">{s.tpBelumTuntas.join(', ') || (s.status === 'selesai' ? '–' : '')}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  <p className="text-[11px] text-slate-500 mt-2">
                    Nilai = skor diperoleh ÷ skor maksimal × 100. PG 1 poin; PG kompleks 1 poin jika semua pilihan tepat; benar–salah 1/3 poin per pernyataan.
                    Kolom tipe dan level berisi persentase skor.
                  </p>
                </div>
              )}

              {tab === 'tp' && (
                <div className="space-y-5">
                  <div className="space-y-3">
                    {r.tp.map((t) => (
                      <div key={t.tpCode} className="border border-slate-200 rounded-xl p-4 break-inside-avoid space-y-2">
                        <div className="flex flex-wrap items-baseline justify-between gap-2">
                          <p className="text-sm"><span className="font-mono font-bold text-toska-600 mr-2">{t.tpCode}</span>{t.tpText}</p>
                          <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${t.status === 'Tuntas Klasikal' ? 'bg-teal-50 text-teal-700' : t.status === 'Remedial Kelompok' ? 'bg-amber-50 text-amber-700' : 'bg-rose-50 text-rose-700'}`}>{t.status}</span>
                        </div>
                        <div className="flex items-center gap-3">
                          <div className="flex-1"><Bar value={t.rataPersen} kktp={r.kktp} /></div>
                          <span className="text-sm font-bold tabular-nums w-16 text-right">{id(t.rataPersen)}%</span>
                        </div>
                        <p className="text-xs text-slate-600">{t.jumlahSoal} soal · {t.jumlahTuntas} murid tuntas · {t.jumlahBelum} belum tuntas{t.muridBelum.length ? `: ${t.muridBelum.join(', ')}` : ''}</p>
                      </div>
                    ))}
                  </div>
                  <div className="border border-slate-200 rounded-xl p-4 break-inside-avoid">
                    <p className="text-sm font-bold text-navy-900 mb-3">Capaian per level kognitif (kerangka TKA)</p>
                    {r.level.map((l) => (
                      <div key={l.level} className="flex items-center gap-3 mb-2">
                        <span className="w-24 text-sm">{l.level}</span>
                        <div className="flex-1"><Bar value={l.rataPersen} kktp={r.kktp} /></div>
                        <span className="w-28 text-right text-sm tabular-nums">{id(l.rataPersen)}% <span className="text-slate-400">({l.jumlahSoal} soal)</span></span>
                      </div>
                    ))}
                    <p className="text-[11px] text-slate-500 mt-2">Garis hitam pada batang menandai KKTP {r.kktp}.</p>
                  </div>
                </div>
              )}

              {tab === 'butir' && (
                <div className="overflow-x-auto">
                  <table className="w-full text-xs border-collapse">
                    <thead>
                      <tr className="bg-slate-100 text-navy-900">
                        {['No', 'TP', 'Bentuk', 'Level', 'Kunci', '% Benar', 'Kesukaran', 'Daya Beda', 'A', 'B', 'C', 'D', 'Kosong', 'Pengecoh dominan'].map((h) => (
                          <th key={h} className="border border-slate-300 px-1.5 py-1.5 text-left whitespace-nowrap">{h}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {r.butir.map((b) => (
                        <tr key={b.questionId} className={b.kategoriKesukaran === 'Sukar' ? 'bg-rose-50/60' : ''}>
                          <td className="border border-slate-300 px-1.5 py-1 tabular-nums">{b.nomor}</td>
                          <td className="border border-slate-300 px-1.5 py-1 font-mono">{b.tpCode}</td>
                          <td className="border border-slate-300 px-1.5 py-1 whitespace-nowrap">{TYPE_NAMA[b.type]}</td>
                          <td className="border border-slate-300 px-1.5 py-1">{b.levelTka}</td>
                          <td className="border border-slate-300 px-1.5 py-1 whitespace-nowrap">{b.kunci}</td>
                          <td className="border border-slate-300 px-1.5 py-1 font-bold tabular-nums">{id(b.persenBenar)}</td>
                          <td className="border border-slate-300 px-1.5 py-1">{b.kategoriKesukaran}</td>
                          <td className="border border-slate-300 px-1.5 py-1 tabular-nums">{b.dayaBeda === null ? '–' : `${id(b.dayaBeda, 2)} (${b.kategoriDayaBeda})`}</td>
                          {(['A', 'B', 'C', 'D', 'Kosong'] as const).map((k) => (
                            <td key={k} className="border border-slate-300 px-1.5 py-1 tabular-nums">{b.distribusiOpsi ? b.distribusiOpsi[k] : '–'}</td>
                          ))}
                          <td className="border border-slate-300 px-1.5 py-1">{b.pengecohDominan ?? '–'}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  <p className="text-[11px] text-slate-500 mt-2">
                    Nomor soal mengikuti nomor di bank (urutan tampil pada murid bisa diacak). Kesukaran: Mudah &gt; 70% benar, Sedang 30–70%, Sukar &lt; 30%.
                    Daya beda dihitung dari 27% kelompok atas dan bawah (minimal 6 peserta): ≥ 0,30 baik, 0,20–0,29 cukup, &lt; 0,20 perlu revisi.
                  </p>
                </div>
              )}

              {tab === 'rekomendasi' && (
                <div className="space-y-5">
                  <div className="border border-slate-200 rounded-xl p-4 break-inside-avoid">
                    <p className="text-sm font-bold text-navy-900 mb-2">Rekomendasi untuk kelas</p>
                    <ul className="list-disc pl-5 space-y-1 text-sm">
                      {r.rekomendasiKelas.map((x, i) => <li key={i}>{x}</li>)}
                    </ul>
                  </div>
                  <div className="border border-slate-200 rounded-xl p-4 break-inside-avoid">
                    <p className="text-sm font-bold text-navy-900 mb-2">Rekomendasi per TP</p>
                    <ul className="space-y-2 text-sm">
                      {r.tp.map((t) => (
                        <li key={t.tpCode}><span className="font-mono font-bold text-toska-600">{t.tpCode}</span> ({t.status}, rata-rata {id(t.rataPersen)}%): {t.rekomendasi}</li>
                      ))}
                    </ul>
                  </div>
                  <div className="overflow-x-auto">
                    <table className="w-full text-xs sm:text-sm border-collapse">
                      <thead>
                        <tr className="bg-slate-100 text-navy-900">
                          {['No', 'Nama', 'Nilai', 'TP belum tuntas', 'Rekomendasi'].map((h) => (
                            <th key={h} className="border border-slate-300 px-2 py-1.5 text-left">{h}</th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {r.siswa.map((s, i) => (
                          <tr key={s.sessionId}>
                            <td className="border border-slate-300 px-2 py-1">{i + 1}</td>
                            <td className="border border-slate-300 px-2 py-1 whitespace-nowrap">{s.nama}</td>
                            <td className="border border-slate-300 px-2 py-1 tabular-nums">{s.status === 'selesai' ? id(s.nilai) : 'Belum'}</td>
                            <td className="border border-slate-300 px-2 py-1 font-mono text-[11px]">{s.tpBelumTuntas.join(', ') || '–'}</td>
                            <td className="border border-slate-300 px-2 py-1">{s.rekomendasi}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              )}

              {/* Tanda tangan (hanya saat dicetak) */}
              <div className="hidden print:flex justify-end pt-10 text-sm break-inside-avoid">
                <div className="text-center w-64">
                  <p>………………, {new Date().toLocaleDateString('id-ID', { day: 'numeric', month: 'long', year: 'numeric' })}</p>
                  <p>Guru Kelas/Mata Pelajaran</p>
                  <div className="h-20" />
                  <p className="font-bold underline">{r.info.namaGuru || '…………………………………'}</p>
                </div>
              </div>
            </>
          )}
        </section>
      )}
    </div>
  );
}
