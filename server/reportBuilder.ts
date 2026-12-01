/**
 * Analisis ulangan: daftar nilai, analisis butir (tingkat kesukaran, daya beda,
 * distribusi jawaban), ketercapaian per TP, per level kognitif, dan rekomendasi
 * tindak lanjut (remedial/pengayaan).
 */
import type {
  AssessmentReport,
  ItemAnalysis,
  LevelTka,
  QuestionType,
  StudentReportRow,
  TeacherQuestion,
  TpAnalysis,
} from '../src/types/assessment';
import type { StoredAssessment, StoredStudentSession } from './assessmentStore';
import { getTpBabMap } from './bankSoal';

const LEVELS: LevelTka[] = ['Pemahaman', 'Aplikasi', 'Penalaran'];
const TYPE_LABEL: Record<QuestionType, string> = { PG: 'PG', MCMA: 'PG Kompleks', KATEGORI: 'Benar-Salah' };

function round1(n: number): number {
  return Math.round(n * 10) / 10;
}

function levelOf(q: { levelTka?: LevelTka; cognitiveLevel: string }): LevelTka {
  if (q.levelTka) return q.levelTka;
  if (q.cognitiveLevel === 'C1' || q.cognitiveLevel === 'C2') return 'Pemahaman';
  if (q.cognitiveLevel === 'C3') return 'Aplikasi';
  return 'Penalaran';
}

function keyText(q: TeacherQuestion): string {
  if (q.type === 'PG') return q.kunciPg ?? '-';
  if (q.type === 'MCMA') return (q.kunciMcma ?? []).join(', ');
  const k = q.kunciKategori;
  if (!k) return '-';
  return (['P1', 'P2', 'P3'] as const).map((id) => `${id}: ${k[id] ? 'B' : 'S'}`).join(' · ');
}

function idn(n: number): string {
  return String(n).replace('.', ',');
}

function joinId(xs: string[]): string {
  if (xs.length <= 1) return xs.join('');
  return `${xs.slice(0, -1).join(', ')} dan ${xs[xs.length - 1]}`;
}

function median(xs: number[]): number {
  if (!xs.length) return 0;
  const s = [...xs].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}

export function buildAssessmentReport(
  assessment: StoredAssessment,
  sessions: StoredStudentSession[],
  kktpInput?: number
): AssessmentReport {
  const kktp = Math.max(0, Math.min(100, Number.isFinite(kktpInput) ? Number(kktpInput) : 75));
  const babMap = getTpBabMap();
  const questions = assessment.questions;
  const nomorById = new Map(questions.map((q, i) => [q.id, q.nomor || i + 1]));

  const done = sessions.filter((s) => s.status === 'submitted' && s.result);
  const identity = new Map<string, number>();
  for (const s of sessions) {
    const key = `${s.studentName.trim().toLowerCase()}::${s.studentClass}::${s.studentAbsen}`;
    identity.set(key, (identity.get(key) ?? 0) + 1);
  }

  // skor per sesi per soal (0..1)
  const scoreMap = new Map<string, Map<string, number>>();
  for (const s of done) {
    const m = new Map<string, number>();
    for (const r of s.result!.rincianSoal) m.set(r.questionId, r.skorDiperoleh / (r.skorMaksimal || 1));
    scoreMap.set(s.sessionId, m);
  }

  const tpCodes = Array.from(new Set(questions.map((q) => q.tpCode)));
  const tpText = new Map(questions.map((q) => [q.tpCode, q.tpText]));

  // ---------------- per murid
  const siswa: StudentReportRow[] = sessions
    .slice()
    .sort((a, b) => {
      const na = parseInt(a.studentAbsen, 10);
      const nb = parseInt(b.studentAbsen, 10);
      if (!Number.isNaN(na) && !Number.isNaN(nb) && na !== nb) return na - nb;
      return a.studentName.localeCompare(b.studentName, 'id');
    })
    .map((s) => {
      const key = `${s.studentName.trim().toLowerCase()}::${s.studentClass}::${s.studentAbsen}`;
      const base = {
        sessionId: s.sessionId,
        nama: s.studentName,
        absen: s.studentAbsen,
        kelas: s.studentClass,
        duplikat: (identity.get(key) ?? 0) > 1,
      };
      if (s.status !== 'submitted' || !s.result) {
        return {
          ...base,
          status: 'mengerjakan' as const,
          nilai: null,
          totalSkor: null,
          skorMaksimal: null,
          ketuntasan: '-' as const,
          submittedAt: null,
          autoSubmit: false,
          perTp: {},
          perTipe: {},
          perLevel: {},
          tpBelumTuntas: [],
          rekomendasi: 'Belum mengumpulkan jawaban.',
        };
      }
      const sc = scoreMap.get(s.sessionId)!;
      const agg = (filter: (q: TeacherQuestion) => boolean) => {
        const qs = questions.filter(filter);
        if (!qs.length) return null;
        const tot = qs.reduce((a, q) => a + (sc.get(q.id) ?? 0), 0);
        return round1((tot / qs.length) * 100);
      };
      const perTp: Record<string, number> = {};
      for (const c of tpCodes) perTp[c] = agg((q) => q.tpCode === c) ?? 0;
      const perTipe: Partial<Record<QuestionType, number>> = {};
      for (const t of ['PG', 'MCMA', 'KATEGORI'] as QuestionType[]) {
        const v = agg((q) => q.type === t);
        if (v !== null) perTipe[t] = v;
      }
      const perLevel: Partial<Record<LevelTka, number>> = {};
      for (const l of LEVELS) {
        const v = agg((q) => levelOf(q) === l);
        if (v !== null) perLevel[l] = v;
      }
      const tpBelum = tpCodes.filter((c) => perTp[c] < kktp);
      const nilai = s.result.nilaiAkhir;
      const tuntas = nilai >= kktp;
      const lemahLevel = LEVELS.filter((l) => perLevel[l] !== undefined && perLevel[l]! < kktp);
      let rekom: string;
      if (tuntas && !tpBelum.length) {
        rekom = 'Pengayaan: berikan soal penalaran/HOTS dan tugas proyek kontekstual; dapat menjadi tutor sebaya.';
      } else if (tuntas) {
        rekom = `Tuntas secara keseluruhan. Penguatan singkat pada ${tpBelum.join(', ')}.`;
      } else {
        rekom = `Remedial pada ${tpBelum.join(', ') || 'materi yang diujikan'}`;
        if (lemahLevel.length) rekom += `; fokus latihan soal level ${joinId(lemahLevel).toLowerCase()}`;
        rekom += ', lalu ujian ulang dengan soal setara.';
      }
      return {
        ...base,
        status: 'selesai' as const,
        nilai,
        totalSkor: s.result.totalSkorDiperoleh,
        skorMaksimal: s.result.totalSkorMaksimal,
        ketuntasan: tuntas ? ('Tuntas' as const) : ('Belum Tuntas' as const),
        submittedAt: s.submittedAt,
        autoSubmit: s.result.autoSubmittedByTimeout,
        perTp,
        perTipe,
        perLevel,
        tpBelumTuntas: tpBelum,
        rekomendasi: rekom,
      };
    });

  // ---------------- analisis butir
  const totals = done.map((s) => ({ id: s.sessionId, total: s.result!.nilaiAkhir }));
  const sorted = totals.slice().sort((a, b) => b.total - a.total);
  const gSize = done.length >= 6 ? Math.max(1, Math.round(done.length * 0.27)) : 0;
  const upper = new Set(sorted.slice(0, gSize).map((x) => x.id));
  const lower = new Set(sorted.slice(sorted.length - gSize).map((x) => x.id));

  const butir: ItemAnalysis[] = questions.map((q) => {
    const vals = done.map((s) => scoreMap.get(s.sessionId)!.get(q.id) ?? 0);
    const p = vals.length ? vals.reduce((a, b) => a + b, 0) / vals.length : 0;
    let dayaBeda: number | null = null;
    if (gSize) {
      const avg = (set: Set<string>) => {
        const arr = done.filter((s) => set.has(s.sessionId)).map((s) => scoreMap.get(s.sessionId)!.get(q.id) ?? 0);
        return arr.length ? arr.reduce((a, b) => a + b, 0) / arr.length : 0;
      };
      dayaBeda = Math.round((avg(upper) - avg(lower)) * 100) / 100;
    }
    let distribusiOpsi: Record<string, number> | undefined;
    let pengecohDominan: string | null = null;
    if (q.type === 'PG' || q.type === 'MCMA') {
      distribusiOpsi = { A: 0, B: 0, C: 0, D: 0, Kosong: 0 };
      for (const s of done) {
        const a = s.answers[q.id];
        if (q.type === 'PG') {
          if (a?.pg) distribusiOpsi[a.pg] += 1;
          else distribusiOpsi.Kosong += 1;
        } else {
          const arr = a?.mcma ?? [];
          if (!arr.length) distribusiOpsi.Kosong += 1;
          for (const l of arr) distribusiOpsi[l] += 1;
        }
      }
      if (q.type === 'PG' && done.length) {
        const wrong = (['A', 'B', 'C', 'D'] as const).filter((l) => l !== q.kunciPg);
        const top = wrong.sort((a, b) => distribusiOpsi![b] - distribusiOpsi![a])[0];
        if (distribusiOpsi[top] > 0 && distribusiOpsi[top] >= done.length * 0.25) {
          const teks = q.opsi?.find((o) => o.label === top)?.teks ?? '';
          pengecohDominan = `${top}. ${teks}`;
        }
      }
    }
    const persen = round1(p * 100);
    return {
      questionId: q.id,
      nomor: nomorById.get(q.id) ?? 0,
      tpCode: q.tpCode,
      type: q.type,
      levelTka: levelOf(q),
      cognitiveLevel: q.cognitiveLevel,
      indikatorSoal: q.indikatorSoal,
      pertanyaan: q.pertanyaan,
      kunci: keyText(q),
      jumlahMenjawab: done.length,
      persenBenar: persen,
      kategoriKesukaran: p > 0.7 ? 'Mudah' : p >= 0.3 ? 'Sedang' : 'Sukar',
      dayaBeda,
      kategoriDayaBeda: dayaBeda === null ? '-' : dayaBeda >= 0.3 ? 'Baik' : dayaBeda >= 0.2 ? 'Cukup' : 'Perlu Revisi',
      distribusiOpsi,
      pengecohDominan,
    };
  });

  // ---------------- per TP
  const doneRows = siswa.filter((r) => r.status === 'selesai');
  const tp: TpAnalysis[] = tpCodes.map((code) => {
    const scores = doneRows.map((r) => r.perTp[code] ?? 0);
    const rata = scores.length ? round1(scores.reduce((a, b) => a + b, 0) / scores.length) : 0;
    const belum = doneRows.filter((r) => (r.perTp[code] ?? 0) < kktp).map((r) => r.nama);
    const tuntasN = doneRows.length - belum.length;
    const persenTuntas = doneRows.length ? (tuntasN / doneRows.length) * 100 : 0;
    let status: TpAnalysis['status'];
    let rekom: string;
    const lemah = butir.filter((b) => b.tpCode === code && b.persenBenar < 50);
    const lemahLevel = LEVELS.filter((l) => {
      const bs = butir.filter((b) => b.tpCode === code && b.levelTka === l);
      return bs.length && bs.reduce((a, b) => a + b.persenBenar, 0) / bs.length < kktp;
    });
    if (!doneRows.length) {
      status = 'Remedial Kelompok';
      rekom = 'Belum ada data pengerjaan.';
    } else if (persenTuntas >= 85) {
      status = 'Tuntas Klasikal';
      rekom = belum.length
        ? `Lanjutkan ke TP berikutnya. Remedial individual/tutor sebaya untuk: ${belum.join(', ')}. Murid lain mendapat pengayaan.`
        : 'Seluruh murid tuntas. Berikan pengayaan (soal penalaran/proyek) dan lanjut ke TP berikutnya.';
    } else if (rata >= 60) {
      status = 'Remedial Kelompok';
      rekom = `Bentuk kelompok remedial (${belum.length} murid) dengan pembelajaran ulang terfokus` +
        (lemahLevel.length ? ` pada soal level ${joinId(lemahLevel).toLowerCase()}` : '') +
        '; murid yang tuntas menjadi tutor sebaya.';
    } else {
      status = 'Pembelajaran Ulang';
      rekom = 'Rata-rata kelas rendah: lakukan pembelajaran ulang klasikal dengan pendekatan/media berbeda (benda konkret, gambar, contoh kontekstual), lalu asesmen ulang.';
    }
    if (lemah.length) rekom += ` Butir yang banyak salah: nomor ${lemah.map((b) => b.nomor).join(', ')}.`;
    return {
      tpCode: code,
      tpText: tpText.get(code) ?? '',
      bab: babMap.get(code) ?? '',
      jumlahSoal: questions.filter((q) => q.tpCode === code).length,
      rataPersen: rata,
      jumlahTuntas: tuntasN,
      jumlahBelum: belum.length,
      muridBelum: belum,
      status,
      rekomendasi: rekom,
    };
  });

  const level = LEVELS.map((l) => {
    const bs = butir.filter((b) => b.levelTka === l);
    return {
      level: l,
      jumlahSoal: bs.length,
      rataPersen: bs.length ? round1(bs.reduce((a, b) => a + b.persenBenar, 0) / bs.length) : 0,
    };
  }).filter((x) => x.jumlahSoal > 0);

  const nilaiList = doneRows.map((r) => r.nilai ?? 0);
  const statistik = nilaiList.length
    ? {
        rata: round1(nilaiList.reduce((a, b) => a + b, 0) / nilaiList.length),
        tertinggi: Math.max(...nilaiList),
        terendah: Math.min(...nilaiList),
        median: round1(median(nilaiList)),
        persenTuntas: round1((doneRows.filter((r) => r.ketuntasan === 'Tuntas').length / doneRows.length) * 100),
      }
    : null;

  const rekomendasiKelas: string[] = [];
  if (statistik) {
    if (statistik.persenTuntas >= 85) rekomendasiKelas.push(`Ketuntasan klasikal tercapai (${idn(statistik.persenTuntas)}% murid ≥ KKTP ${kktp}).`);
    else rekomendasiKelas.push(`Ketuntasan klasikal belum tercapai (${idn(statistik.persenTuntas)}% murid ≥ KKTP ${kktp}); jadwalkan remedial sebelum melanjutkan materi.`);
    const weakTp = tp.filter((t) => t.status !== 'Tuntas Klasikal').map((t) => t.tpCode);
    if (weakTp.length) rekomendasiKelas.push(`Prioritaskan tindak lanjut untuk TP: ${weakTp.join(', ')}.`);
    const weakLevel = level.filter((l) => l.rataPersen < kktp).sort((a, b) => a.rataPersen - b.rataPersen);
    if (weakLevel.length) {
      const l = weakLevel[0];
      const saran: Record<LevelTka, string> = {
        Pemahaman: 'perkuat konsep dasar dengan benda konkret, gambar, dan contoh sebelum latihan.',
        Aplikasi: 'perbanyak latihan soal cerita/kontekstual dengan langkah penyelesaian yang dimodelkan guru.',
        Penalaran: 'latih soal multi-langkah, menjelaskan alasan jawaban, dan memeriksa kebenaran pernyataan.',
      };
      rekomendasiKelas.push(`Level kognitif terlemah: ${l.level} (rata-rata ${idn(l.rataPersen)}% benar) — ${saran[l.level]}`);
    }
    const sukar = butir.filter((b) => b.kategoriKesukaran === 'Sukar');
    if (sukar.length) rekomendasiKelas.push(`${sukar.length} butir tergolong sukar (< 30% benar): nomor ${sukar.map((b) => b.nomor).join(', ')}. Bahas bersama di kelas dan periksa miskonsepsi pada pengecoh yang dominan.`);
    const revisi = butir.filter((b) => b.kategoriDayaBeda === 'Perlu Revisi');
    if (revisi.length) rekomendasiKelas.push(`${revisi.length} butir memiliki daya beda rendah; tinjau ulang sebelum dipakai lagi.`);
    const tipeLemah = (['PG', 'MCMA', 'KATEGORI'] as QuestionType[])
      .map((t) => {
        const bs = butir.filter((b) => b.type === t);
        return { t, v: bs.length ? bs.reduce((a, b) => a + b.persenBenar, 0) / bs.length : 100 };
      })
      .sort((a, b) => a.v - b.v)[0];
    if (tipeLemah && tipeLemah.v < kktp) rekomendasiKelas.push(`Bentuk soal ${TYPE_LABEL[tipeLemah.t]} paling rendah (${idn(round1(tipeLemah.v))}% benar); latih strategi mengerjakan bentuk soal ini.`);
  } else {
    rekomendasiKelas.push('Belum ada murid yang mengumpulkan jawaban.');
  }

  return {
    info: {
      id: assessment.id,
      code: assessment.code,
      judul: assessment.draft.judul,
      mataPelajaranNama: assessment.draft.mataPelajaranNama,
      kelas: assessment.draft.kelas,
      jenisAsesmen: assessment.draft.jenisAsesmen === 'ASAS' ? 'ASAS' : 'Sumatif Lingkup Materi (per TP)',
      jumlahSoal: questions.length,
      durasiMenit: assessment.draft.durasiMenit,
      createdAt: assessment.createdAt,
      namaGuru: assessment.draft.namaGuru,
      namaSekolah: assessment.draft.namaSekolah,
      rombel: assessment.draft.rombel,
    },
    kktp,
    peserta: { total: sessions.length, selesai: done.length, mengerjakan: sessions.length - done.length },
    statistik,
    siswa,
    butir,
    tp,
    level,
    rekomendasiKelas,
  };
}
