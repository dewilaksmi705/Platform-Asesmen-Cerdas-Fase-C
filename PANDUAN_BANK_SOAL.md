# Bank Soal TKA, Hasil & Analisis — Panduan Pemasangan

Fitur baru di aplikasi Asesmen Cerdas:

- **Bank Soal (TKA)**: Matematika Kelas V, 35 TP × 25 soal (15 PG, 5 PG kompleks, 5 benar–salah) = 875 soal,
  level kognitif Pemahaman/Aplikasi/Penalaran, stimulus teks cerita, tabel, dan gambar (SVG).
- **Paket ASAS Matematika**: 40 soal baru (25 PG, 8 PG kompleks, 7 benar–salah) mencakup seluruh TP.
- Pengerjaan murid memakai fitur yang sudah ada: timer, autosave, skor otomatis.
- **Hasil & Analisis**: daftar nilai siap cetak (A4 lanskap) dan unduh Excel (CSV), analisis per TP,
  per level kognitif, analisis butir (kesukaran, daya beda, distribusi jawaban, pengecoh dominan),
  rekomendasi remedial/pengayaan per kelas, per TP, dan per murid.
- **Kode guru**: setiap asesmen bank soal punya kode guru untuk membuka hasil dari perangkat lain.

## 1. Buat tabel di Supabase (sekali saja)

Supabase Dashboard → **SQL Editor** → New query → tempel isi `database/asesmen_records.sql` → **Run**.

## 2. Isi Environment Variables di Render

| Nama | Isi |
| --- | --- |
| `NODE_ENV` | `production` |
| `VITE_SUPABASE_URL` | Project URL Supabase |
| `VITE_SUPABASE_ANON_KEY` | anon / publishable key |
| `SUPABASE_URL` | Project URL Supabase (sama) |
| `SUPABASE_SERVICE_ROLE_KEY` | service_role key (rahasia, hanya di Render) |
| `KODE_AKSES_GURU` | kode bebas untuk guru, mis. `guru-sdn1-2026` |

Build Command: `npm install --include=dev && npm run build` · Start Command: `npm start`

## 3. Cara pakai

1. Guru: menu **Bank Soal (TKA)** → pilih Matematika → *Sumatif per TP* (centang TP) atau *ASAS* →
   isi pengaturan → **Terbitkan asesmen**. Catat **kode asesmen** (untuk murid) dan **kode guru**.
2. Murid: menu **Pengerjaan Murid** → masukkan kode asesmen, nama, kelas, absen → kerjakan.
3. Guru: menu **Hasil & Analisis** → pilih asesmen → atur KKTP → tab Daftar Nilai / Analisis / Rekomendasi → **Cetak** atau **Excel (CSV)**.

## Catatan keamanan

Repo ini *public*, sehingga file bank soal (berisi kunci jawaban) di `server/data/` dapat dilihat siapa saja
di GitHub. Disarankan mengubah repo menjadi **Private** (Settings → General → Danger Zone → Change visibility).
Render tetap bisa men-deploy repo private.

## Membuat ulang bank soal

Bank soal dibuat dengan generator Python (folder `tools/generator-soal/`):
`cd tools/generator-soal && python3 asas.py` lalu salin `bank_mtk_kelas5.json` dan `asas_mtk_kelas5.json` ke `server/data/`.
