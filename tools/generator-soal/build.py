"""Merakit bank soal Matematika Kelas V: 25 soal per TP (15 PG, 5 PGK/MCMA, 5 Benar-Salah/KATEGORI)."""
import json
import random
import sys
from util import LEVEL_MAP, unique_options

TP_META = [
    ("MTK.1.1", "Bilangan", "Bab 1 Bilangan Cacah sampai 100.000", "Peserta didik mampu membaca dan menulis bilangan cacah sampai 100.000 serta menentukan nilai tempat tiap angkanya."),
    ("MTK.1.2", "Bilangan", "Bab 1 Bilangan Cacah sampai 100.000", "Peserta didik mampu membandingkan (>, <, =) dan mengurutkan bilangan cacah sampai 100.000."),
    ("MTK.1.3", "Bilangan", "Bab 1 Bilangan Cacah sampai 100.000", "Peserta didik mampu menyusun dan menguraikan bilangan cacah sampai 100.000 berdasarkan nilai tempat."),
    ("MTK.1.4", "Bilangan", "Bab 1 Bilangan Cacah sampai 100.000", "Peserta didik mampu menyelesaikan soal cerita penjumlahan dan pengurangan bilangan cacah sampai 100.000."),
    ("MTK.2.1", "Bilangan", "Bab 2 KPK dan FPB", "Peserta didik mampu menentukan kelipatan suatu bilangan."),
    ("MTK.2.2", "Bilangan", "Bab 2 KPK dan FPB", "Peserta didik mampu menentukan kelipatan persekutuan dan KPK dua bilangan."),
    ("MTK.2.3", "Bilangan", "Bab 2 KPK dan FPB", "Peserta didik mampu menentukan faktor suatu bilangan dan mengenali bilangan prima."),
    ("MTK.2.4", "Bilangan", "Bab 2 KPK dan FPB", "Peserta didik mampu menentukan faktor persekutuan dan FPB dua bilangan."),
    ("MTK.2.5", "Bilangan", "Bab 2 KPK dan FPB", "Peserta didik mampu menentukan KPK dan FPB dengan faktorisasi prima (pohon faktor)."),
    ("MTK.2.6", "Bilangan", "Bab 2 KPK dan FPB", "Peserta didik mampu menyelesaikan masalah sehari-hari yang berkaitan dengan KPK dan FPB."),
    ("MTK.3.1", "Bilangan", "Bab 3 Bilangan Pecahan", "Peserta didik mampu membandingkan dan mengurutkan pecahan, termasuk pecahan berpenyebut berbeda."),
    ("MTK.3.2", "Bilangan", "Bab 3 Bilangan Pecahan", "Peserta didik mampu menjumlahkan pecahan berpenyebut sama dan berbeda."),
    ("MTK.3.3", "Bilangan", "Bab 3 Bilangan Pecahan", "Peserta didik mampu mengurangkan pecahan berpenyebut sama dan berbeda."),
    ("MTK.3.4", "Bilangan", "Bab 3 Bilangan Pecahan", "Peserta didik mampu menyelesaikan soal cerita penjumlahan dan pengurangan pecahan."),
    ("MTK.4.1", "Pengukuran", "Bab 4 Keliling Bangun Datar", "Peserta didik mampu menjelaskan konsep keliling dan situasi yang memerlukannya."),
    ("MTK.4.2", "Pengukuran", "Bab 4 Keliling Bangun Datar", "Peserta didik mampu menghitung keliling segitiga."),
    ("MTK.4.3", "Pengukuran", "Bab 4 Keliling Bangun Datar", "Peserta didik mampu menghitung keliling persegi, persegi panjang, dan segi empat lainnya."),
    ("MTK.4.4", "Pengukuran", "Bab 4 Keliling Bangun Datar", "Peserta didik mampu menghitung keliling segi banyak."),
    ("MTK.4.5", "Pengukuran", "Bab 4 Keliling Bangun Datar", "Peserta didik mampu menghitung keliling bangun gabungan, misalnya pada denah."),
    ("MTK.5.1", "Pengukuran", "Bab 5 Luas Daerah Bangun Datar", "Peserta didik mampu menjelaskan konsep luas dengan satuan persegi pada kertas berpetak."),
    ("MTK.5.2", "Pengukuran", "Bab 5 Luas Daerah Bangun Datar", "Peserta didik mampu menghitung luas persegi, persegi panjang, segitiga, dan bangun datar lain."),
    ("MTK.5.3", "Pengukuran", "Bab 5 Luas Daerah Bangun Datar", "Peserta didik mampu menghitung luas daerah bangun gabungan."),
    ("MTK.5.4", "Pengukuran", "Bab 5 Luas Daerah Bangun Datar", "Peserta didik mampu menjelaskan hubungan keliling dan luas bangun datar."),
    ("MTK.6.1", "Geometri", "Bab 6 Sudut", "Peserta didik mampu menemukan sudut siku-siku di lingkungan sekitar."),
    ("MTK.6.2", "Geometri", "Bab 6 Sudut", "Peserta didik mampu menyebutkan bagian-bagian sudut serta jenis sudut (lancip, siku-siku, tumpul)."),
    ("MTK.6.3", "Geometri", "Bab 6 Sudut", "Peserta didik mampu mengukur besar sudut dengan busur derajat dan membandingkannya."),
    ("MTK.6.4", "Geometri", "Bab 6 Sudut", "Peserta didik mampu menggambar sudut dengan ukuran tertentu."),
    ("MTK.7.1", "Geometri", "Bab 7 Membandingkan Ciri-Ciri Bangun Datar", "Peserta didik mampu membandingkan jenis segitiga berdasarkan panjang sisi dan besar sudutnya."),
    ("MTK.7.2", "Geometri", "Bab 7 Membandingkan Ciri-Ciri Bangun Datar", "Peserta didik mampu membandingkan ciri-ciri persegi, persegi panjang, jajargenjang, belah ketupat, layang-layang, dan trapesium."),
    ("MTK.8.1", "Analisis Data", "Bab 8 Data", "Peserta didik mampu mengumpulkan data sederhana dari lingkungan dan menyajikannya dalam tabel frekuensi."),
    ("MTK.8.2", "Analisis Data", "Bab 8 Data", "Peserta didik mampu membuat, membaca, dan menafsirkan piktogram."),
    ("MTK.8.3", "Analisis Data", "Bab 8 Data", "Peserta didik mampu membuat diagram batang vertikal, horizontal, dan ganda, lalu menganalisis datanya."),
    ("MTK.9.1", "Bilangan", "Bab 9 Bilangan Cacah sampai 1.000.000", "Peserta didik mampu membaca dan menulis bilangan sampai 1.000.000 serta menentukan nilai tempatnya."),
    ("MTK.9.2", "Bilangan", "Bab 9 Bilangan Cacah sampai 1.000.000", "Peserta didik mampu membandingkan dan mengurutkan bilangan sampai 1.000.000."),
    ("MTK.9.3", "Bilangan", "Bab 9 Bilangan Cacah sampai 1.000.000", "Peserta didik mampu menyusun dan menguraikan bilangan sampai 1.000.000."),
]

PG_LEVELS = ["P"] * 5 + ["A"] * 6 + ["N"] * 4
MCMA_LEVELS = ["P", "A", "A", "N", "N"]
KAT_LEVELS = ["P", "A", "A", "N", "N"]


def load_templates():
    T = {}
    import bab_bilangan
    T.update(bab_bilangan.templates())
    for mod in ["bab2", "bab3", "bab45", "bab678"]:
        try:
            m = __import__(mod)
            T.update(m.templates())
        except ModuleNotFoundError:
            pass
    return T


def pick(templates, level, i):
    same = [f for (lv, f) in templates if lv == level]
    if not same:
        order = {"P": ["A", "N"], "A": ["P", "N"], "N": ["A", "P"]}[level]
        for alt in order:
            same = [f for (lv, f) in templates if lv == alt]
            if same:
                break
    return same[i % len(same)]


def media(d):
    out = {}
    if d.get("tabel"):
        out["stimulusTabel"] = d["tabel"]
    if d.get("gambar"):
        out["stimulusGambar"] = {"svg": d["gambar"], "alt": d.get("alt", "Gambar stimulus soal")}
    return out


def build_tp(code, elemen, bab, tptext, tmpl, seed, prefix=None, counts=(15, 5, 5)):
    rng = random.Random(seed)
    items = []
    seen = set()
    meta = dict(tpCode=code, tpGrade=5, tpElement=elemen, tpText=tptext, bab=bab)

    def fresh(fn, tries=60):
        for _ in range(tries):
            d = fn(rng)
            key = (d.get("stim", ""), d.get("q", ""), str(d.get("tabel")), (d.get("gambar") or "")[:4000], str(d.get("ans")), str(d.get("T")))
            if key not in seen:
                seen.add(key)
                return d
        raise RuntimeError(f"Tidak bisa membuat variasi unik untuk {code} {fn.__name__}")

    n_pg, n_mc, n_kat = counts
    pg_levels = PG_LEVELS if n_pg == 15 else (PG_LEVELS * 3)[:n_pg]
    lvcount = {}
    for k, lv in enumerate(pg_levels):
        idx = lvcount.get(lv, 0)
        lvcount[lv] = idx + 1
        fn = pick(tmpl["pg"], lv, idx)
        d = fresh(fn)
        opts, key = unique_options(d["ans"], d["dis"], rng, d.get("extra"))
        lvname, cog = LEVEL_MAP[lv]
        items.append(dict(type="PG", levelTka=lvname, cognitiveLevel=cog, indikatorSoal=d["ind"],
                          stimulus=d.get("stim", ""), pertanyaan=d["q"],
                          opsi=[{"label": l, "teks": t} for l, t in zip("ABCD", opts)],
                          kunciPg=key, pembahasan=d["pemb"], **media(d), **meta))
    for kind, levels, n in (("MCMA", MCMA_LEVELS, n_mc), ("KATEGORI", KAT_LEVELS, n_kat)):
        lvcount = {}
        for lv in levels[:n]:
            idx = lvcount.get(lv, 0)
            lvcount[lv] = idx + 1
            fn = pick(tmpl["st"], lv, idx + (1 if kind == "KATEGORI" else 0))
            for attempt in range(40):
                d = fresh(fn)
                Tt = list(dict.fromkeys(d["T"]))
                Ff = [f for f in dict.fromkeys(d["F"]) if f not in Tt]
                if kind == "MCMA":
                    nt = rng.choice([2, 3]) if len(Tt) >= 3 else 2
                    if len(Tt) >= nt and len(Ff) >= 4 - nt:
                        break
                else:
                    if len(Tt) >= 1 and len(Ff) >= 1 and len(Tt) + len(Ff) >= 3:
                        break
            else:
                raise RuntimeError(f"Pernyataan kurang untuk {code}")
            lvname, cog = LEVEL_MAP[lv]
            base = dict(levelTka=lvname, cognitiveLevel=cog, indikatorSoal=d["ind"], stimulus=d.get("stim", ""),
                        pembahasan=d["pemb"], **media(d), **meta)
            if kind == "MCMA":
                chosen = [(s, True) for s in rng.sample(Tt, nt)] + [(s, False) for s in rng.sample(Ff, 4 - nt)]
                rng.shuffle(chosen)
                items.append(dict(type="MCMA", pertanyaan="Pilihlah semua pernyataan yang benar. (Jawaban benar lebih dari satu)",
                                  opsi=[{"label": l, "teks": s} for l, (s, _) in zip("ABCD", chosen)],
                                  kunciMcma=[l for l, (_, ok) in zip("ABCD", chosen) if ok], **base))
            else:
                nt = rng.choice([1, 2]) if len(Tt) >= 2 and len(Ff) >= 2 else (1 if len(Ff) >= 2 else 2)
                nt = min(nt, len(Tt))
                if 3 - nt > len(Ff):
                    nt = 3 - len(Ff)
                chosen = [(s, True) for s in rng.sample(Tt, nt)] + [(s, False) for s in rng.sample(Ff, 3 - nt)]
                rng.shuffle(chosen)
                items.append(dict(type="KATEGORI",
                                  pertanyaan="Tentukan apakah setiap pernyataan berikut Benar atau Salah.",
                                  pernyataan=[{"id": f"P{i + 1}", "teks": s} for i, (s, _) in enumerate(chosen)],
                                  kunciKategori={f"P{i + 1}": ok for i, (_, ok) in enumerate(chosen)}, **base))
    for i, it in enumerate(items, 1):
        it["id"] = f"{prefix or code}-{i:02d}"
    return items


def main(only=None):
    T = load_templates()
    bank = []
    missing = []
    for n, (code, el, bab, txt) in enumerate(TP_META):
        if only and code not in only:
            continue
        if code not in T:
            missing.append(code)
            continue
        bank += build_tp(code, el, bab, txt, T[code], seed=1000 + n)
    return bank, missing


if __name__ == "__main__":
    only = sys.argv[1:] or None
    bank, missing = main(only)
    print("items", len(bank), "missing", missing)
    json.dump(bank, open("bank_preview.json", "w"), ensure_ascii=False, indent=1)
