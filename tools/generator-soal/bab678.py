"""Bab 6 Sudut, Bab 7 Ciri Bangun Datar, Bab 8 Data."""
import math
from collections import Counter
from util import *


def jenis(d):
    return "lancip" if d < 90 else "siku-siku" if d == 90 else "tumpul" if d < 180 else "lurus"


def clock_angle(h, m=0):
    a = abs(30 * h - 5.5 * m) % 360
    return min(a, 360 - a)


def clock_svg(h, m=0):
    w = 200
    c = 100
    r = 80
    body = f'<circle cx="{c}" cy="{c}" r="{r}" fill="#f8fafc" stroke="#1e293b" stroke-width="3"/>'
    for i in range(1, 13):
        a = math.radians(i * 30 - 90)
        body += txt(c + 64 * math.cos(a), c + 64 * math.sin(a) + 5, str(i), 13, weight="bold")
    am = math.radians(m * 6 - 90)
    ah = math.radians((h % 12) * 30 + m * 0.5 - 90)
    body += f'<line x1="{c}" y1="{c}" x2="{c + 45 * math.cos(ah):.1f}" y2="{c + 45 * math.sin(ah):.1f}" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>'
    body += f'<line x1="{c}" y1="{c}" x2="{c + 66 * math.cos(am):.1f}" y2="{c + 66 * math.sin(am):.1f}" stroke="#dc2626" stroke-width="3" stroke-linecap="round"/>'
    body += f'<circle cx="{c}" cy="{c}" r="4" fill="#1e293b"/>'
    return svg_wrap(w, w, body, f"Jam menunjukkan pukul {h:02d}.{m:02d}")


def templates():
    T = {}

    # 6.1 sudut siku-siku
    def p_jam(rng):
        right = rng.choice([3, 9])
        wrong = rng.sample([1, 2, 4, 5, 7, 8, 10, 11], 3)
        return dict(stim="Jarum pendek dan jarum panjang jam membentuk sudut.", q="Pada pukul berapa kedua jarum jam membentuk sudut siku-siku?",
                    ans=f"{right:02d}.00", dis=[f"{w:02d}.00" for w in wrong],
                    pemb=f"Pukul {right:02d}.00 jarum panjang di angka 12 dan jarum pendek di angka {right}, membentuk sudut 90°.",
                    ind="Menemukan sudut siku-siku pada jam")

    def p_benda(rng):
        siku = rng.choice(["pojok buku tulis", "sudut ubin persegi", "pojok papan tulis", "sudut bingkai foto persegi panjang", "pojok pintu kelas"])
        bukan = rng.sample(["ujung potongan pizza", "jarum jam pukul 01.00", "ujung atap rumah yang lancip", "gunting yang sedikit terbuka",
                            "kipas tangan yang terbuka lebar", "jarum jam pukul 05.00"], 3)
        return dict(stim="", q="Benda berikut yang memiliki sudut siku-siku adalah ....", ans=siku.capitalize(), dis=[b.capitalize() for b in bukan],
                    pemb=f"{siku.capitalize()} membentuk sudut 90° (siku-siku).", ind="Mengidentifikasi sudut siku-siku pada benda")

    def a_jam_gambar(rng):
        h = rng.choice([3, 9, 1, 2, 4, 5, 7, 8, 10, 11])
        d = clock_angle(h)
        return dict(stim="Perhatikan gambar jam berikut.", gambar=clock_svg(h), q="Jenis sudut terkecil yang dibentuk kedua jarum jam adalah ....",
                    ans=f"Sudut {jenis(d)}", dis=[f"Sudut {j}" for j in ["lancip", "siku-siku", "tumpul", "lurus"] if j != jenis(d)],
                    pemb=f"Pukul {h:02d}.00 sudut antarjarum {d:g}°, termasuk sudut {jenis(d)}.", ind="Menentukan jenis sudut pada gambar jam")

    def a_hitung(rng):
        shape = rng.choice([("persegi", 4), ("persegi panjang", 4), ("segitiga siku-siku", 1), ("trapesium siku-siku", 2)])
        others = [str(x) for x in [0, 1, 2, 3, 4] if x != shape[1]]
        return dict(stim="", q=f"Banyak sudut siku-siku pada bangun {shape[0]} adalah ....", ans=str(shape[1]), dis=others,
                    pemb=f"Bangun {shape[0]} memiliki {shape[1]} sudut siku-siku.", ind="Menentukan banyak sudut siku-siku pada bangun")

    def n_jam_menit(rng):
        h = rng.randint(1, 11)
        ok = (h + 3) % 12 or 12
        return dict(stim=f"Pada pukul {h:02d}.00, Dayu memutar jarum pendek jam searah jarum jam sedangkan jarum panjang tetap di angka 12.",
                    q="Jarum pendek harus menunjuk angka berapa agar sudut antarjarum menjadi siku-siku (90°)?", ans=f"Angka 3 atau angka 9",
                    dis=[f"Angka {ok} saja", "Angka 6", "Angka 12"],
                    pemb="Jarum panjang di angka 12. Sudut 90° terbentuk jika jarum pendek di angka 3 atau angka 9 (masing-masing 3 × 30°).",
                    ind="Menalar posisi jarum jam yang membentuk sudut siku-siku")

    def n_berbalik(rng):
        arah = rng.choice(["utara", "timur", "selatan", "barat"])
        urut = ["utara", "timur", "selatan", "barat"]
        k = rng.choice([1, 2, 3])
        hasil = urut[(urut.index(arah) + k) % 4]
        return dict(stim=f"{rng.choice(NAMA)} berdiri menghadap ke {arah}. Ia berputar searah jarum jam sebanyak {k} kali seperempat putaran (setiap seperempat putaran = 1 sudut siku-siku).",
                    q="Sekarang ia menghadap ke arah ....", ans=hasil, dis=[u for u in urut if u != hasil],
                    pemb=f"Setiap seperempat putaran searah jarum jam: {arah} → ... sebanyak {k} kali menjadi {hasil}.",
                    ind="Menalar putaran siku-siku")

    def s_siku(rng):
        Tt = ["Pada pukul 03.00 kedua jarum jam membentuk sudut siku-siku.", "Pojok buku tulis membentuk sudut siku-siku.",
              "Sudut siku-siku besarnya 90°.", "Persegi panjang memiliki 4 sudut siku-siku.", "Pada pukul 09.00 kedua jarum jam membentuk sudut siku-siku."]
        Ff = ["Pada pukul 02.00 kedua jarum jam membentuk sudut siku-siku.", "Sudut siku-siku besarnya 180°.",
              "Segitiga sama sisi memiliki satu sudut siku-siku.", "Pada pukul 06.00 kedua jarum jam membentuk sudut siku-siku.", "Persegi memiliki 2 sudut siku-siku."]
        rng.shuffle(Tt)
        rng.shuffle(Ff)
        return dict(stim="Perhatikan pernyataan tentang sudut siku-siku di sekitar kita.", T=Tt, F=Ff,
                    pemb="Sudut siku-siku = 90°, misalnya pojok buku dan jam pukul 03.00/09.00.", ind="Menentukan kebenaran pernyataan sudut siku-siku")

    def s_jam(rng):
        hs = rng.sample(range(1, 12), 3)
        Tt, Ff = [], []
        for h in hs:
            d = clock_angle(h)
            Tt.append(f"Pukul {h:02d}.00 jarum jam membentuk sudut {jenis(d)}.")
            Ff.append(f"Pukul {h:02d}.00 jarum jam membentuk sudut {rng.choice([j for j in ['lancip', 'siku-siku', 'tumpul'] if j != jenis(d)])}.")
        return dict(stim="Perhatikan posisi jarum jam pada beberapa waktu (sudut terkecil di antara kedua jarum).", T=Tt, F=Ff,
                    pemb="Setiap selisih 1 angka pada jam = 30°. Bandingkan dengan 90°.", ind="Menentukan jenis sudut pada jam")

    T["MTK.6.1"] = dict(pg=[("P", p_jam), ("P", p_benda), ("P", a_hitung), ("A", a_jam_gambar), ("N", n_jam_menit), ("N", n_berbalik)],
                        st=[("P", s_siku), ("A", s_jam), ("N", s_jam)])

    # 6.2 bagian & jenis sudut
    def p_jenis(rng):
        d = rng.choice([25, 35, 45, 60, 70, 90, 110, 120, 135, 150, 160])
        return dict(stim="Perhatikan gambar sudut berikut.", gambar=angle_svg(d, f"Sudut {jenis(d)}"),
                    q="Jenis sudut pada gambar adalah ....", ans=f"Sudut {jenis(d)}", dis=[f"Sudut {j}" for j in ["lancip", "siku-siku", "tumpul", "lurus"] if j != jenis(d)],
                    pemb=f"Sudut tersebut {'kurang dari' if d < 90 else 'sama dengan' if d == 90 else 'lebih dari'} 90°, jadi termasuk sudut {jenis(d)}.",
                    ind="Menentukan jenis sudut dari gambar")

    def p_bagian(rng):
        nm = rng.sample(["A", "B", "C", "D", "E", "K", "L", "M", "P", "Q", "R", "S"], 3)
        d = rng.choice([40, 65, 110, 130])
        return dict(stim="Perhatikan gambar sudut berikut.", gambar=angle_svg(d, "Sudut dengan titik sudut", name=tuple(nm)),
                    q="Titik sudut pada gambar tersebut adalah ....", ans=f"Titik {nm[1]}", dis=[f"Titik {nm[0]}", f"Titik {nm[2]}", f"Garis {nm[0]}{nm[2]}"],
                    pemb=f"Titik sudut adalah titik pertemuan kedua kaki sudut, yaitu titik {nm[1]}. Sudut ditulis \u2220{nm[0]}{nm[1]}{nm[2]}.",
                    ind="Menentukan titik sudut")

    def p_derajat(rng):
        d = rng.choice([15, 30, 45, 60, 75, 89, 91, 100, 120, 145, 170])
        return dict(stim="", q=f"Sudut yang besarnya {d}° termasuk jenis sudut ....", ans=jenis(d), dis=[j for j in ["lancip", "siku-siku", "tumpul", "lurus"] if j != jenis(d)],
                    pemb=f"Lancip < 90°, siku-siku = 90°, tumpul antara 90° dan 180°. Jadi {d}° adalah sudut {jenis(d)}.", ind="Mengklasifikasikan sudut berdasarkan besarnya")

    def a_kelompok(rng):
        ds = rng.sample([20, 35, 50, 70, 90, 100, 115, 130, 150, 170], 5)
        tump = [d for d in ds if 90 < d < 180]
        return dict(stim="Diketahui besar beberapa sudut: " + ", ".join(f"{d}°" for d in ds) + ".",
                    q="Banyak sudut tumpul pada data tersebut adalah ....", ans=str(len(tump)), dis=[str(x) for x in range(0, 6) if x != len(tump)][:3],
                    pemb=f"Sudut tumpul (lebih dari 90° dan kurang dari 180°): {', '.join(f'{d}°' for d in tump) or 'tidak ada'}.", ind="Mengelompokkan sudut berdasarkan jenis")

    def n_sisa(rng):
        d = rng.randint(20, 80)
        return dict(stim=f"Sebuah sudut siku-siku dibagi menjadi dua sudut oleh sebuah garis. Salah satu sudut besarnya {d}°.",
                    q="Besar sudut yang lain dan jenisnya adalah ....", ans=f"{90 - d}°, sudut lancip",
                    dis=[f"{180 - d}°, sudut tumpul", f"{90 - d}°, sudut tumpul", f"{90 + d}°, sudut tumpul"],
                    pemb=f"90° \u2212 {d}° = {90 - d}° (kurang dari 90°, jadi lancip).", ind="Menalar besar sudut dari sudut siku-siku")

    def n_lurus(rng):
        d = rng.randint(30, 150)
        if d == 90:
            d = 100
        return dict(stim=f"Dua sudut bersebelahan membentuk garis lurus (180°). Salah satu sudut besarnya {d}°.",
                    q="Pernyataan yang tepat tentang sudut yang lain adalah ....", ans=f"Besarnya {180 - d}° dan termasuk sudut {jenis(180 - d)}",
                    dis=[f"Besarnya {180 - d}° dan termasuk sudut {'tumpul' if jenis(180 - d) == 'lancip' else 'lancip'}", f"Besarnya {abs(90 - d)}° dan termasuk sudut lancip",
                         f"Besarnya {360 - d}° dan termasuk sudut tumpul"],
                    pemb=f"180° \u2212 {d}° = {180 - d}°, termasuk sudut {jenis(180 - d)}.", ind="Menalar sudut pada garis lurus")

    def s_jenis(rng):
        ds = rng.sample([20, 35, 45, 60, 80, 90, 100, 120, 140, 160], 4)
        Tt, Ff = [], []
        for d in ds:
            Tt.append(f"Sudut {d}° termasuk sudut {jenis(d)}.")
            Ff.append(f"Sudut {d}° termasuk sudut {rng.choice([j for j in ['lancip', 'siku-siku', 'tumpul'] if j != jenis(d)])}.")
        return dict(stim="Perhatikan pernyataan tentang jenis sudut.", T=Tt, F=Ff,
                    pemb="Lancip < 90°, siku-siku = 90°, 90° < tumpul < 180°.", ind="Menentukan kebenaran jenis sudut")

    def s_bagian(rng):
        nm = rng.sample(["A", "B", "C", "P", "Q", "R", "K", "L", "M"], 3)
        d = rng.choice([40, 55, 120, 140])
        Tt = [f"Titik sudutnya adalah titik {nm[1]}.", f"Kaki-kaki sudutnya adalah {nm[1]}{nm[0]} dan {nm[1]}{nm[2]}.", f"Sudut tersebut dapat ditulis \u2220{nm[0]}{nm[1]}{nm[2]}.",
              f"Sudut tersebut termasuk sudut {jenis(d)}."]
        Ff = [f"Titik sudutnya adalah titik {nm[0]}.", f"Sudut tersebut dapat ditulis \u2220{nm[1]}{nm[0]}{nm[2]}.", f"Kaki-kaki sudutnya adalah {nm[0]}{nm[2]} dan {nm[1]}{nm[2]}.",
              f"Sudut tersebut termasuk sudut {'tumpul' if jenis(d) == 'lancip' else 'lancip'}."]
        return dict(stim="Perhatikan gambar sudut berikut.", gambar=angle_svg(d, "Sudut", name=tuple(nm)), T=Tt, F=Ff,
                    pemb=f"Titik sudut {nm[1]}, kaki sudut {nm[1]}{nm[0]} dan {nm[1]}{nm[2]}.", ind="Menganalisis bagian-bagian sudut")

    T["MTK.6.2"] = dict(pg=[("P", p_jenis), ("P", p_bagian), ("P", p_derajat), ("A", a_kelompok), ("A", p_jenis), ("N", n_sisa), ("N", n_lurus)],
                        st=[("P", s_jenis), ("A", s_bagian), ("N", s_bagian)])

    # 6.3 mengukur & membandingkan
    def p_ukur(rng):
        d = rng.choice(list(range(20, 171, 10)))
        return dict(stim="Sebuah sudut diukur menggunakan busur derajat seperti gambar berikut (kaki sudut mendatar berimpit dengan garis 0°).",
                    gambar=angle_svg(d, f"Sudut {d} derajat pada busur", protractor=True), q="Besar sudut tersebut adalah ....",
                    ans=f"{d}°", dis=[f"{180 - d}°" if 180 - d != d else f"{d + 20}°", f"{d + 10}°", f"{d - 10}°"],
                    pemb=f"Baca skala yang dimulai dari 0° pada kaki mendatar: {d}°.", ind="Membaca besar sudut pada busur derajat")

    LANGKAH_UKUR = [
        ("Saat mengukur sudut dengan busur derajat, langkah pertama yang tepat adalah ....", "Meletakkan titik pusat busur tepat pada titik sudut",
         ["Membaca angka terbesar pada busur", "Meletakkan busur di ujung kaki sudut", "Memutar kertas hingga sudut terlihat lurus"]),
        ("Setelah titik pusat busur tepat di titik sudut, langkah berikutnya adalah ....", "Mengimpitkan garis 0° busur dengan salah satu kaki sudut",
         ["Langsung membaca angka 90", "Menarik garis baru dari ujung busur", "Membalik busur derajat"]),
        ("Skala yang dibaca saat mengukur sudut adalah skala yang ....", "Dimulai dari angka 0 pada kaki sudut yang berimpit",
         ["Selalu skala bagian luar", "Selalu skala bagian dalam", "Memiliki angka paling besar"]),
        ("Satuan besar sudut yang diukur dengan busur derajat adalah ....", "derajat (°)", ["sentimeter (cm)", "meter persegi (m²)", "detik (s)"]),
        ("Jika kaki sudut terlalu pendek sehingga tidak mencapai skala busur, yang sebaiknya dilakukan adalah ....", "Memperpanjang kaki sudut dengan penggaris",
         ["Menebak besar sudutnya", "Menggeser titik pusat busur", "Mengukur dengan meteran"]),
    ]

    def p_langkah(rng):
        q, a, d = rng.choice(LANGKAH_UKUR)
        return dict(stim="", q=q, ans=a, dis=d,
                    pemb="Prosedur mengukur sudut: pusat busur di titik sudut, garis 0° berimpit kaki sudut, baca skala yang dimulai dari 0°.",
                    ind="Memahami prosedur mengukur sudut")

    def a_banding(rng):
        ds = rng.sample(list(range(25, 166, 5)), 4)
        nm = ["\u2220A", "\u2220B", "\u2220C", "\u2220D"]
        mode = rng.choice(["terbesar", "terkecil"])
        idx = ds.index(max(ds) if mode == "terbesar" else min(ds))
        return dict(stim="Murid mengukur empat sudut dengan busur derajat. Hasilnya ditulis pada tabel.",
                    tabel={"header": ["Sudut", "Besar"], "rows": [[n, f"{d}°"] for n, d in zip(nm, ds)]},
                    q=f"Sudut yang {mode} adalah ....", ans=nm[idx], dis=[n for i, n in enumerate(nm) if i != idx],
                    pemb=f"Bandingkan besar sudut: {nm[idx]} = {ds[idx]}° adalah yang {mode}.", ind="Membandingkan besar sudut")

    def a_selisih(rng):
        a, b = rng.sample(list(range(30, 171, 10)), 2)
        return dict(stim="Perhatikan dua sudut hasil pengukuran berikut.", tabel={"header": ["Sudut", "Besar"], "rows": [["\u2220P", f"{a}°"], ["\u2220Q", f"{b}°"]]},
                    q="Selisih besar kedua sudut adalah ....", ans=f"{abs(a - b)}°", dis=[f"{a + b}°", f"{abs(a - b) + 10}°", f"{180 - abs(a - b)}°"],
                    pemb=f"|{a}° \u2212 {b}°| = {abs(a - b)}°.", ind="Menghitung selisih besar sudut")

    def n_salah_baca(rng):
        d = rng.choice(list(range(20, 80, 5)) + list(range(100, 165, 5)))
        return dict(stim=f"{rng.choice(NAMA)} mengukur sebuah sudut dan menuliskan hasilnya {180 - d}°. Ternyata ia membaca skala busur yang salah (skala luar, bukan skala dalam).",
                    q="Besar sudut yang sebenarnya adalah ....", ans=f"{d}°", dis=[f"{180 - d}°", f"{90 - d if d < 90 else d - 90}°", f"{360 - d}°"],
                    pemb=f"Skala dalam dan luar busur saling melengkapi 180°. Jadi besar sudut sebenarnya 180° \u2212 {180 - d}° = {d}°.",
                    ind="Menalar kesalahan membaca busur derajat")

    def s_ukur(rng):
        d = rng.choice(list(range(30, 161, 10)))
        Tt = [f"Besar sudut pada gambar adalah {d}°.", f"Sudut tersebut termasuk sudut {jenis(d)}.", f"Sudut tersebut {'lebih kecil' if d < 90 else 'lebih besar'} daripada sudut siku-siku."]
        Ff = [f"Besar sudut pada gambar adalah {180 - d}°." if d != 90 else "Besar sudut pada gambar adalah 80°.", f"Sudut tersebut termasuk sudut {'tumpul' if d < 90 else 'lancip'}.",
              f"Sudut tersebut {'lebih besar' if d < 90 else 'lebih kecil'} daripada sudut siku-siku."]
        return dict(stim="Perhatikan pengukuran sudut dengan busur derajat berikut.", gambar=angle_svg(d, f"Sudut {d} derajat", protractor=True), T=Tt, F=Ff,
                    pemb=f"Besar sudut {d}°, termasuk {jenis(d)}.", ind="Menganalisis hasil pengukuran sudut")

    T["MTK.6.3"] = dict(pg=[("P", p_ukur), ("P", p_langkah), ("A", a_banding), ("A", a_selisih), ("A", p_ukur), ("N", n_salah_baca)],
                        st=[("P", s_ukur), ("A", s_ukur), ("N", s_ukur)])

    # 6.4 melukis sudut
    LANGKAH = ["Buat sebuah garis lurus sebagai kaki sudut pertama.", "Letakkan titik pusat busur pada salah satu ujung garis (titik sudut).",
               "Beri tanda titik pada angka besar sudut yang diinginkan di skala busur.", "Tarik garis dari titik sudut melalui tanda titik tersebut."]

    def p_urutan(rng):
        d = rng.choice([35, 50, 65, 75, 110, 125, 140])
        lab = ["1", "2", "3", "4"]
        corr = "1 \u2013 2 \u2013 3 \u2013 4"
        order = list(range(4))
        rng.shuffle(order)
        shown = [LANGKAH[i] for i in order]
        corr_seq = " \u2013 ".join(str(order.index(i) + 1) for i in range(4))
        alts = []
        while len(alts) < 3:
            p = list(range(1, 5))
            rng.shuffle(p)
            s = " \u2013 ".join(map(str, p))
            if s != corr_seq and s not in alts:
                alts.append(s)
        return dict(stim=f"Langkah-langkah melukis sudut {d}° (belum berurutan):\n" + "\n".join(f"({i + 1}) {s}" for i, s in enumerate(shown)),
                    q="Urutan langkah yang benar adalah ....", ans=corr_seq, dis=list(alts),
                    pemb="Urutan: buat kaki sudut \u2192 letakkan pusat busur \u2192 tandai besar sudut \u2192 tarik garis.", ind="Mengurutkan langkah melukis sudut")

    ALAT = [("Alat yang digunakan untuk melukis sudut dengan besar tertentu adalah ....", "Busur derajat dan penggaris", ["Jangka dan meteran kain", "Kalkulator dan penggaris", "Timbangan dan busur"]),
            ("Fungsi penggaris saat melukis sudut adalah ....", "Menarik garis lurus untuk kaki sudut", ["Menentukan besar sudut", "Mengukur luas sudut", "Menentukan titik pusat busur"]),
            ("Fungsi busur derajat saat melukis sudut adalah ....", "Menentukan letak tanda sesuai besar sudut", ["Menarik garis panjang", "Mengukur panjang kaki sudut", "Menghapus garis bantu"]),
            ("Sebelum meletakkan busur, yang harus dibuat terlebih dahulu adalah ....", "Sebuah garis lurus sebagai kaki sudut pertama", ["Tanda besar sudut", "Kaki sudut kedua", "Busur lingkaran penuh"]),
            ("Titik yang menjadi tempat meletakkan pusat busur saat melukis sudut disebut ....", "Titik sudut", ["Titik ujung kaki", "Titik tengah garis", "Titik skala"])]

    def p_alat(rng):
        q, a, d = rng.choice(ALAT)
        return dict(stim="", q=q, ans=a, dis=d, pemb="Melukis sudut memakai penggaris (garis) dan busur derajat (besar sudut); pusat busur di titik sudut.",
                    ind="Mengenali alat dan istilah melukis sudut")

    def a_tanda(rng):
        d = rng.choice([30, 40, 55, 70, 80, 100, 115, 130, 150])
        return dict(stim=f"{rng.choice(NAMA)} akan melukis sudut {d}°. Kaki sudut pertama mendatar ke kanan dan berimpit dengan garis 0° pada skala dalam busur.",
                    q="Tanda titik harus dibuat pada angka ... di skala dalam busur.", ans=f"{d}", dis=[f"{180 - d}", f"{d + 10}", f"{90 + d if d < 90 else d - 90}"],
                    pemb=f"Jika kaki sudut berimpit dengan 0° skala dalam, tandai angka {d} pada skala yang sama.", ind="Menerapkan cara menandai sudut pada busur")

    def n_hasil(rng):
        d = rng.choice([x for x in range(25, 160, 5) if x != 90])
        return dict(stim=f"Dewi ingin melukis sudut {d}°, tetapi ia menandai angka {180 - d} karena membaca skala yang tidak dimulai dari 0° pada kaki sudutnya.",
                    q="Sudut yang terlukis oleh Dewi adalah ....", ans=f"{180 - d}°, sehingga harus diperbaiki", dis=[f"{d}°, sudah benar", f"{d + 10}°, hampir benar", "90°, sudut siku-siku"],
                    pemb=f"Ia menandai {180 - d}° sehingga sudut yang terbentuk {180 - d}°, bukan {d}°.", ind="Menalar kesalahan melukis sudut")

    def s_lukis(rng):
        d = rng.choice([x for x in range(25, 160, 5) if x != 90])
        Tt = ["Titik pusat busur diletakkan tepat pada titik sudut.", f"Untuk melukis sudut {d}°, tanda dibuat pada angka {d} dari skala yang dimulai dari 0° pada kaki sudut.",
              "Penggaris digunakan untuk menarik kaki sudut kedua.", f"Sudut {d}° yang terlukis termasuk sudut {jenis(d)}."]
        Ff = ["Titik pusat busur diletakkan di ujung kaki sudut yang jauh dari titik sudut.", f"Untuk melukis sudut {d}°, tanda dibuat pada angka {180 - d} dari skala yang dimulai dari 0° pada kaki sudut.",
              "Melukis sudut cukup menggunakan penggaris tanpa busur.", f"Sudut {d}° yang terlukis termasuk sudut {'tumpul' if d < 90 else 'lancip'}."]
        return dict(stim=f"Perhatikan pernyataan tentang cara melukis sudut {d}°.", T=Tt, F=Ff,
                    pemb="Pusat busur di titik sudut, garis 0° berimpit kaki sudut, tandai besar sudut, lalu tarik garis.", ind="Menganalisis prosedur melukis sudut")

    T["MTK.6.4"] = dict(pg=[("P", p_urutan), ("P", p_alat), ("A", a_tanda), ("A", p_urutan), ("N", n_hasil)],
                        st=[("P", s_lukis), ("A", s_lukis), ("N", s_lukis)])

    # 7.1 jenis segitiga
    def p_jenis_sisi(rng):
        kind = rng.choice(["sama sisi", "sama kaki", "sembarang"])
        if kind == "sama sisi":
            s = rng.randint(4, 12)
            a, b, c = s, s, s
        elif kind == "sama kaki":
            s, t = rng.randint(6, 12), rng.randint(4, 10)
            if t == s:
                t += 1
            a, b, c = t, s, s
        else:
            while True:
                a, b, c = rng.sample(range(4, 14), 3)
                if max(a, b, c) < a + b + c - max(a, b, c):
                    break
        return dict(stim="Perhatikan segitiga berikut.", gambar=tri_svg_local(a, b, c),
                    q="Berdasarkan panjang sisinya, segitiga tersebut termasuk segitiga ....", ans=kind,
                    dis=[k for k in ["sama sisi", "sama kaki", "sembarang", "siku-siku"] if k != kind],
                    pemb={"sama sisi": "Ketiga sisi sama panjang.", "sama kaki": "Dua sisinya sama panjang.", "sembarang": "Ketiga sisinya berbeda panjang."}[kind],
                    ind="Mengklasifikasikan segitiga berdasarkan sisi")

    def p_jenis_sudut(rng):
        while True:
            A = rng.randint(20, 120)
            B = rng.randint(20, 160 - A)
            C = 180 - A - B
            if C >= 15:
                break
        mx = max(A, B, C)
        kind = "lancip" if mx < 90 else "siku-siku" if mx == 90 else "tumpul"
        return dict(stim=f"Sebuah segitiga memiliki besar sudut {A}°, {B}°, dan {C}°.", q="Berdasarkan besar sudutnya, segitiga tersebut termasuk segitiga ....",
                    ans=kind, dis=[k for k in ["lancip", "siku-siku", "tumpul", "sama sisi"] if k != kind],
                    pemb=f"Sudut terbesar {mx}°, sehingga termasuk segitiga {kind}.", ind="Mengklasifikasikan segitiga berdasarkan sudut")

    def a_sudut3(rng):
        A, B = rng.randint(30, 80), rng.randint(30, 80)
        C = 180 - A - B
        return dict(stim=f"Pada segitiga PQR, besar \u2220P = {A}° dan \u2220Q = {B}°.", q="Besar \u2220R adalah ....", ans=f"{C}°",
                    dis=[f"{360 - A - B}°", f"{90 - (A + B) % 90}°" if 90 - (A + B) % 90 != C else f"{C + 10}°", f"{A + B}°"],
                    pemb=f"Jumlah sudut segitiga 180°. \u2220R = 180° \u2212 {A}° \u2212 {B}° = {C}°.", ind="Menentukan besar sudut ketiga segitiga")

    def a_atap(rng):
        A = rng.choice([30, 35, 40, 45, 50])
        return dict(stim=f"Atap rumah berbentuk segitiga sama kaki. Kedua sudut alasnya masing-masing {A}°.", q="Besar sudut puncak atap adalah ....",
                    ans=f"{180 - 2 * A}°", dis=[f"{180 - A}°", f"{90 - A}°", f"{2 * A}°"],
                    pemb=f"180° \u2212 2 × {A}° = {180 - 2 * A}°.", ind="Menerapkan jumlah sudut segitiga sama kaki")

    def n_mungkin(rng):
        bad = rng.choice([(90, 60, 40), (100, 50, 40), (70, 70, 50), (60, 60, 70)])
        goods = [(60, 60, 60), (90, 45, 45), (100, 40, 40), (50, 60, 70), (30, 60, 90), (120, 30, 30), (80, 50, 50)]
        g = rng.sample(goods, 3)
        return dict(stim="", q="Tiga besar sudut berikut yang TIDAK mungkin menjadi sudut-sudut sebuah segitiga adalah ....",
                    ans=", ".join(f"{x}°" for x in bad), dis=[", ".join(f"{x}°" for x in t) for t in g],
                    pemb=f"Jumlah {', '.join(f'{x}°' for x in bad)} = {sum(bad)}°, bukan 180°.", ind="Menalar syarat sudut segitiga")

    def n_sama_kaki_siku(rng):
        kasus = rng.choice([
            ("Sebuah segitiga memiliki dua sisi sama panjang dan satu sudut siku-siku.", "Besar kedua sudut lainnya adalah ....", "45° dan 45°", ["60° dan 30°", "90° dan 0°", "60° dan 60°"],
             "Segitiga siku-siku sama kaki: (180° − 90°) : 2 = 45°."),
            ("Ketiga sisi sebuah segitiga sama panjang.", "Besar setiap sudutnya adalah ....", "60°", ["45°", "90°", "30°"], "Segitiga sama sisi: 180° : 3 = 60°."),
            ("Sebuah segitiga sama kaki memiliki sudut puncak 40°.", "Besar setiap sudut alasnya adalah ....", "70°", ["140°", "40°", "50°"], "(180° − 40°) : 2 = 70°."),
            ("Sebuah segitiga sama kaki memiliki sudut puncak 100°.", "Jenis segitiga tersebut berdasarkan sudutnya adalah ....", "Tumpul", ["Lancip", "Siku-siku", "Sama sisi"], "Ada sudut 100° > 90°, jadi segitiga tumpul."),
            ("Sebuah segitiga siku-siku memiliki satu sudut lancip 35°.", "Besar sudut lancip yang lain adalah ....", "55°", ["35°", "145°", "65°"], "180° − 90° − 35° = 55°."),
        ])
        return dict(stim=kasus[0], q=kasus[1], ans=kasus[2], dis=kasus[3], pemb=kasus[4], ind="Menalar sudut berdasarkan jenis segitiga")

    def s_segitiga(rng):
        A, B = rng.randint(30, 70), rng.randint(30, 70)
        C = 180 - A - B
        kind = "lancip" if max(A, B, C) < 90 else "siku-siku" if max(A, B, C) == 90 else "tumpul"
        Tt = [f"Besar sudut ketiga adalah {C}°.", f"Segitiga tersebut termasuk segitiga {kind}.", "Jumlah ketiga sudut segitiga adalah 180°."]
        Ff = [f"Besar sudut ketiga adalah {C + 10}°.", f"Segitiga tersebut termasuk segitiga {'tumpul' if kind != 'tumpul' else 'lancip'}.", "Jumlah ketiga sudut segitiga adalah 360°."]
        if A == B:
            Tt.append("Segitiga tersebut termasuk segitiga sama kaki.")
        return dict(stim=f"Sebuah segitiga memiliki dua sudut berukuran {A}° dan {B}°.", T=Tt, F=Ff,
                    pemb=f"Sudut ketiga = 180° \u2212 {A}° \u2212 {B}° = {C}°.", ind="Menganalisis ciri segitiga")

    T["MTK.7.1"] = dict(pg=[("P", p_jenis_sisi), ("P", p_jenis_sudut), ("A", a_sudut3), ("A", a_atap), ("N", n_mungkin), ("N", n_sama_kaki_siku)],
                        st=[("P", s_segitiga), ("A", s_segitiga), ("N", s_segitiga)])

    # 7.2 segi empat
    CIRI = {
        "persegi": ["4 sisi sama panjang", "4 sudut siku-siku", "2 pasang sisi sejajar", "diagonal sama panjang"],
        "persegi panjang": ["2 pasang sisi berhadapan sama panjang", "4 sudut siku-siku", "2 pasang sisi sejajar", "diagonal sama panjang"],
        "jajargenjang": ["2 pasang sisi berhadapan sama panjang", "2 pasang sisi sejajar", "sudut berhadapan sama besar", "tidak memiliki sudut siku-siku"],
        "belah ketupat": ["4 sisi sama panjang", "2 pasang sisi sejajar", "diagonal saling tegak lurus", "sudut berhadapan sama besar"],
        "layang-layang": ["2 pasang sisi berdekatan sama panjang", "diagonal saling tegak lurus", "sepasang sudut berhadapan sama besar"],
        "trapesium": ["tepat sepasang sisi sejajar"],
    }
    SHAPE_PTS = {
        "persegi": [(0, 0), (4, 0), (4, 4), (0, 4)], "persegi panjang": [(0, 0), (7, 0), (7, 3.5), (0, 3.5)],
        "jajargenjang": [(0, 0), (5, 0), (6.5, 3), (1.5, 3)], "belah ketupat": [(0, 2), (3, 0), (6, 2), (3, 4)],
        "layang-layang": [(0, 3), (2, 0), (4, 3), (2, 7)], "trapesium": [(0, 0), (7, 0), (5, 3), (1.5, 3)],
    }

    def p_nama(rng):
        sh = rng.choice(list(SHAPE_PTS))
        return dict(stim="Perhatikan bangun berikut.", gambar=polygon_svg(SHAPE_PTS[sh], ["", "", "", ""], f"Bangun {sh}", fill="#c7d2fe"),
                    q="Nama bangun tersebut adalah ....", ans=sh, dis=rng.sample([s for s in SHAPE_PTS if s != sh], 3),
                    pemb=f"Bangun tersebut adalah {sh} karena memiliki ciri: {', '.join(CIRI[sh])}.", ind="Mengenali jenis segi empat dari gambar")

    def p_ciri(rng):
        sh = rng.choice(["persegi", "persegi panjang", "belah ketupat", "jajargenjang", "trapesium", "layang-layang"])
        c = rng.choice(CIRI[sh])
        others = [s for s in CIRI if c not in CIRI[s]]
        if len(others) < 3:
            return p_ciri(rng)
        return dict(stim="", q=f"Bangun datar yang memiliki ciri \u201c{c}\u201d adalah ....", ans=sh, dis=rng.sample(others, 3),
                    pemb=f"{sh.capitalize()} memiliki ciri {c}.", ind="Mengenali segi empat berdasarkan ciri")

    def a_benda(rng):
        pairs = [("layang-layang yang diterbangkan anak-anak", "layang-layang"), ("ubin lantai kelas", "persegi"), ("papan tulis", "persegi panjang"),
                 ("permukaan atas meja belajar", "persegi panjang"), ("ketupat lebaran (tampak depan)", "belah ketupat"), ("sisi samping atap rumah limas", "trapesium")]
        b, sh = rng.choice(pairs)
        return dict(stim="", q=f"Bentuk {b} paling mirip dengan bangun ....", ans=sh, dis=rng.sample([s for s in CIRI if s != sh], 3),
                    pemb=f"{b.capitalize()} berbentuk {sh}.", ind="Mengaitkan benda sekitar dengan segi empat")

    def n_beda(rng):
        a, b = rng.sample([("persegi", "persegi panjang"), ("persegi", "belah ketupat"), ("jajargenjang", "persegi panjang"), ("belah ketupat", "layang-layang")], 1)[0]
        beda = {("persegi", "persegi panjang"): "Semua sisi persegi sama panjang, sedangkan persegi panjang hanya sisi berhadapan yang sama panjang",
                ("persegi", "belah ketupat"): "Semua sudut persegi siku-siku, sedangkan sudut belah ketupat tidak harus siku-siku",
                ("jajargenjang", "persegi panjang"): "Persegi panjang memiliki 4 sudut siku-siku, sedangkan jajargenjang tidak",
                ("belah ketupat", "layang-layang"): "Keempat sisi belah ketupat sama panjang, sedangkan layang-layang hanya sisi yang berdekatan berpasangan sama panjang"}[(a, b)]
        wrong = ["Keduanya tidak memiliki sisi sejajar", f"{a.capitalize()} memiliki 5 sisi", f"{b.capitalize()} memiliki 3 sudut"]
        return dict(stim=f"Perhatikan bangun {a} dan {b}.", q=f"Perbedaan {a} dan {b} yang tepat adalah ....", ans=beda, dis=wrong,
                    pemb=beda + ".", ind="Menalar perbedaan ciri segi empat")

    def n_tebak(rng):
        sh = rng.choice(["belah ketupat", "persegi panjang", "trapesium", "layang-layang"])
        clue = {"belah ketupat": "Aku memiliki 4 sisi sama panjang, tetapi sudutku tidak siku-siku.",
                "persegi panjang": "Aku memiliki 4 sudut siku-siku, tetapi sisiku tidak semuanya sama panjang.",
                "trapesium": "Aku hanya memiliki sepasang sisi yang sejajar.",
                "layang-layang": "Dua pasang sisiku yang berdekatan sama panjang dan diagonalku saling tegak lurus, tetapi sisi-sisiku tidak sejajar."}[sh]
        return dict(stim=f"Tebak bangun: \u201c{clue}\u201d", q="Bangun yang dimaksud adalah ....", ans=sh, dis=rng.sample([s for s in CIRI if s != sh], 3),
                    pemb=f"Ciri tersebut dimiliki {sh}.", ind="Menalar bangun dari kumpulan ciri")

    def s_ciri(rng):
        sh = rng.choice(list(CIRI))
        Tt = [f"{sh.capitalize()} memiliki ciri {c}." for c in CIRI[sh]]
        allc = sorted({c for v in CIRI.values() for c in v} - set(CIRI[sh]))
        Ff = [f"{sh.capitalize()} memiliki ciri {c}." for c in rng.sample(allc, 3)]
        return dict(stim=f"Perhatikan bangun {sh} berikut.", gambar=polygon_svg(SHAPE_PTS[sh], ["", "", "", ""], f"Bangun {sh}", fill="#c7d2fe"), T=Tt, F=Ff,
                    pemb=f"Ciri {sh}: {', '.join(CIRI[sh])}.", ind="Menganalisis ciri-ciri segi empat")

    def s_dua(rng):
        while True:
            a, b = rng.sample(list(CIRI), 2)
            sama = sorted(set(CIRI[a]) & set(CIRI[b]))
            hanya_a = sorted(set(CIRI[a]) - set(CIRI[b]))
            hanya_b = sorted(set(CIRI[b]) - set(CIRI[a]))
            if sama and (hanya_a or hanya_b):
                break
        Tt = [f"{a.capitalize()} dan {b} sama-sama memiliki ciri {c}." for c in sama]
        Tt += [f"{a.capitalize()} memiliki ciri {c}, sedangkan {b} tidak." for c in hanya_a]
        Ff = [f"{b.capitalize()} memiliki ciri {c}, sedangkan {a} tidak." for c in sama]
        Ff += [f"{a.capitalize()} dan {b} sama-sama memiliki ciri {c}." for c in hanya_a + hanya_b]
        return dict(stim=f"Perhatikan dua bangun berikut: {a} dan {b}.", T=Tt, F=Ff,
                    pemb=f"Ciri {a}: {', '.join(CIRI[a])}. Ciri {b}: {', '.join(CIRI[b])}.", ind="Membandingkan ciri dua segi empat")

    T["MTK.7.2"] = dict(pg=[("P", p_nama), ("P", p_ciri), ("A", a_benda), ("A", p_ciri), ("N", n_beda), ("N", n_tebak)],
                        st=[("P", s_ciri), ("A", s_dua), ("N", s_dua)])

    # 8.1 tabel frekuensi
    KATS = [("buah kesukaan", ["Apel", "Jeruk", "Mangga", "Pisang", "Rambutan"]), ("olahraga kesukaan", ["Sepak bola", "Bulu tangkis", "Renang", "Voli", "Lari"]),
            ("transportasi ke sekolah", ["Jalan kaki", "Sepeda", "Motor", "Angkot", "Mobil"]), ("warna kesukaan", ["Merah", "Biru", "Hijau", "Kuning", "Ungu"])]

    def raw_data(rng):
        topik, cats = rng.choice(KATS)
        cats = rng.sample(cats, 4)
        while True:
            counts = [rng.randint(2, 9) for _ in cats]
            if len(set(counts)) == 4:
                break
        data = [c for c, n in zip(cats, counts) for _ in range(n)]
        rng.shuffle(data)
        return topik, cats, counts, data

    def p_frek(rng):
        topik, cats, counts, data = raw_data(rng)
        i = rng.randrange(4)
        return dict(stim=f"Data {topik} murid kelas V:\n" + ", ".join(data) + ".", q=f"Frekuensi untuk \u201c{cats[i]}\u201d adalah ....",
                    ans=str(counts[i]), dis=[str(counts[i] + 1), str(counts[i] - 1), str(len(data))],
                    pemb=f"Hitung kemunculan \u201c{cats[i]}\u201d pada data: {counts[i]} kali.", ind="Menentukan frekuensi dari data mentah")

    def p_turus(rng):
        n = rng.randint(6, 14)
        turus = ("||||/ " * (n // 5) + "|" * (n % 5)).strip()
        return dict(stim=f"Pada tabel turus, sebuah kategori ditulis: {turus}  (||||/ melambangkan 5).", q="Frekuensi kategori tersebut adalah ....",
                    ans=str(n), dis=[str(n - 1), str(n + 5), str(n // 5 + n % 5)],
                    pemb=f"{n // 5} kelompok lima dan {n % 5} turus: {n // 5} × 5 + {n % 5} = {n}.", ind="Membaca turus pada tabel frekuensi")

    def a_tabel(rng):
        topik, cats, counts, data = raw_data(rng)
        mode = rng.choice(["paling banyak", "paling sedikit"])
        idx = counts.index(max(counts) if mode == "paling banyak" else min(counts))
        return dict(stim=f"Tabel frekuensi {topik} murid kelas V.", tabel={"header": ["Kategori", "Frekuensi"], "rows": [[c, str(n)] for c, n in zip(cats, counts)]},
                    q=f"Kategori yang dipilih murid {mode} adalah ....", ans=cats[idx], dis=[c for i, c in enumerate(cats) if i != idx],
                    pemb=f"Frekuensi {mode.split()[1]}: {cats[idx]} ({counts[idx]} murid).", ind="Membaca tabel frekuensi")

    def a_total(rng):
        topik, cats, counts, data = raw_data(rng)
        return dict(stim=f"Tabel frekuensi {topik} murid kelas V.", tabel={"header": ["Kategori", "Frekuensi"], "rows": [[c, str(n)] for c, n in zip(cats, counts)]},
                    q="Banyak murid yang didata seluruhnya adalah ....", ans=str(sum(counts)), dis=[str(sum(counts) - counts[0]), str(max(counts) * 4), str(len(cats))],
                    pemb=f"{' + '.join(map(str, counts))} = {sum(counts)} murid.", ind="Menentukan total data dari tabel frekuensi")

    def n_selisih(rng):
        topik, cats, counts, data = raw_data(rng)
        i, j = rng.sample(range(4), 2)
        miss = rng.randrange(4)
        tot = sum(counts)
        rows = [[c, "?" if k == miss else str(n)] for k, (c, n) in enumerate(zip(cats, counts))]
        return dict(stim=f"Sebanyak {tot} murid didata {topik}nya. Sebagian frekuensi tertutup tinta.", tabel={"header": ["Kategori", "Frekuensi"], "rows": rows},
                    q=f"Frekuensi untuk \u201c{cats[miss]}\u201d adalah ....", ans=str(counts[miss]), dis=[str(tot - max(counts)), str(counts[miss] + 2), str(tot // 4)],
                    pemb=f"{tot} \u2212 ({' + '.join(str(n) for k, n in enumerate(counts) if k != miss)}) = {counts[miss]}.", ind="Menalar frekuensi yang hilang")

    def s_frek(rng):
        topik, cats, counts, data = raw_data(rng)
        srt = sorted(zip(counts, cats))
        Tt = [f"Kategori {srt[-1][1]} paling banyak dipilih.", f"Banyak murid seluruhnya {sum(counts)} orang.",
              f"Selisih pemilih {srt[-1][1]} dan {srt[0][1]} adalah {srt[-1][0] - srt[0][0]} orang.", f"Frekuensi {cats[0]} adalah {counts[0]}."]
        Ff = [f"Kategori {srt[0][1]} paling banyak dipilih.", f"Banyak murid seluruhnya {sum(counts) + 3} orang.",
              f"Selisih pemilih {srt[-1][1]} dan {srt[0][1]} adalah {srt[-1][0] + srt[0][0]} orang.", f"Frekuensi {cats[0]} adalah {counts[0] + 2}."]
        return dict(stim=f"Tabel frekuensi {topik} murid kelas V.", tabel={"header": ["Kategori", "Frekuensi"], "rows": [[c, str(n)] for c, n in zip(cats, counts)]},
                    T=Tt, F=Ff, pemb="Baca frekuensi setiap kategori dan bandingkan.", ind="Menganalisis tabel frekuensi")

    T["MTK.8.1"] = dict(pg=[("P", p_frek), ("P", p_turus), ("A", a_tabel), ("A", a_total), ("N", n_selisih)],
                        st=[("P", s_frek), ("A", s_frek), ("N", s_frek)])

    # 8.2 piktogram
    PIK = [("Hasil panen buah", ["Mangga", "Jeruk", "Apel", "Salak"], "\U0001F34E", "kg"), ("Buku yang dipinjam", ["Senin", "Selasa", "Rabu", "Kamis"], "\U0001F4D8", "buku"),
           ("Botol plastik terkumpul", ["Kelas 5A", "Kelas 5B", "Kelas 5C", "Kelas 5D"], "\u267B\uFE0F", "botol"), ("Telur terjual", ["Senin", "Selasa", "Rabu", "Kamis"], "\U0001F95A", "butir")]

    def pik(rng, half=True):
        title, cats, icon, unit = rng.choice(PIK)
        per = rng.choice([2, 4, 5, 10])
        while True:
            ic = [rng.randint(1, 7) + (0.5 if half and per % 2 == 0 and rng.random() < .35 else 0) for _ in cats]
            if len(set(ic)) == 4:
                break
        vals = [int(x * per) for x in ic]
        return title, cats, icon, unit, per, ic, vals, pictogram_svg(cats, ic, per, icon, title)

    def p_baca(rng):
        title, cats, icon, unit, per, ic, vals, g = pik(rng)
        i = rng.randrange(4)
        return dict(stim="Perhatikan piktogram berikut.", gambar=g, q=f"Banyak {unit} pada \u201c{cats[i]}\u201d adalah ....", ans=f"{vals[i]} {unit}",
                    dis=[f"{ic[i]:g} {unit}".replace(".", ","), f"{vals[i] + per} {unit}", f"{vals[i] - per if vals[i] > per else vals[i] + 2 * per} {unit}"],
                    pemb=f"{ic[i]:g} simbol × {per} = {vals[i]} {unit}.".replace(".5 ", ",5 "), ind="Membaca piktogram")

    def p_ket(rng):
        per = rng.choice([3, 4, 5, 10])
        n = rng.randint(3, 8)
        return dict(stim=f"Pada sebuah piktogram, satu simbol \U0001F31F mewakili {per} bintang prestasi.", q=f"Jika sebuah kelas memiliki {n} simbol, banyak bintang prestasinya adalah ....",
                    ans=str(n * per), dis=[str(n), str(n + per), str(n * per + per)],
                    pemb=f"{n} × {per} = {n * per}.", ind="Memahami arti keterangan piktogram")

    def a_selisih(rng):
        title, cats, icon, unit, per, ic, vals, g = pik(rng)
        i, j = vals.index(max(vals)), vals.index(min(vals))
        return dict(stim="Perhatikan piktogram berikut.", gambar=g, q=f"Selisih {unit} terbanyak dan paling sedikit adalah ....",
                    ans=f"{vals[i] - vals[j]} {unit}", dis=[f"{(ic[i] - ic[j]):g} {unit}".replace(".", ","), f"{vals[i] + vals[j]} {unit}", f"{vals[i] - vals[j] + per} {unit}"],
                    pemb=f"{cats[i]} = {vals[i]}, {cats[j]} = {vals[j]}; selisih {vals[i] - vals[j]} {unit}.", ind="Menghitung selisih data piktogram")

    def a_buat(rng):
        per = rng.choice([2, 5, 10])
        v = per * rng.randint(2, 8) + (per // 2 if per % 2 == 0 and rng.random() < .5 else 0)
        n = v / per
        return dict(stim=f"{rng.choice(NAMA)} akan membuat piktogram. Satu simbol mewakili {per} buah.", q=f"Banyak simbol untuk menggambarkan {v} buah adalah ....",
                    ans=f"{n:g} simbol".replace(".", ","), dis=[f"{v} simbol", f"{int(n) + 1} simbol", f"{v * per} simbol"],
                    pemb=f"{v} : {per} = {n:g} simbol.".replace(".", ","), ind="Menentukan banyak simbol saat membuat piktogram")

    def n_rata(rng):
        title, cats, icon, unit, per, ic, vals, g = pik(rng, half=False)
        tot = sum(vals)
        target = rng.randint(tot // per + 1, tot // per + 6) * per
        return dict(stim=f"Perhatikan piktogram berikut. Target keseluruhan adalah {target} {unit}.", gambar=g,
                    q="Kekurangan untuk mencapai target adalah ....", ans=f"{target - tot} {unit}",
                    dis=[f"{tot} {unit}", f"{(target - tot) // per} {unit}" if (target - tot) // per != target - tot else f"{target - tot + per} {unit}", f"{target - max(vals)} {unit}"],
                    pemb=f"Total = {tot} {unit}. Kekurangan = {target} \u2212 {tot} = {target - tot} {unit}.", ind="Menalar data piktogram untuk mencapai target")

    def s_pik(rng):
        title, cats, icon, unit, per, ic, vals, g = pik(rng)
        srt = sorted(zip(vals, cats))
        Tt = [f"Data terbanyak adalah {srt[-1][1]}.", f"Jumlah seluruh data adalah {sum(vals)} {unit}.", f"{cats[0]} sebanyak {vals[0]} {unit}.",
              f"Setiap simbol mewakili {per} {unit}."]
        Ff = [f"Data terbanyak adalah {srt[0][1]}.", f"Jumlah seluruh data adalah {str(sum(ic)).rstrip('0').rstrip('.').replace('.', ',')} {unit}.", f"{cats[0]} sebanyak {vals[0] + per} {unit}.",
              f"Setiap simbol mewakili 1 {unit}."]
        return dict(stim="Perhatikan piktogram berikut.", gambar=g, T=Tt, F=Ff, pemb=f"Kalikan banyak simbol dengan {per}: " + ", ".join(f"{c} {v}" for c, v in zip(cats, vals)) + ".",
                    ind="Menafsirkan piktogram")

    T["MTK.8.2"] = dict(pg=[("P", p_baca), ("P", p_ket), ("A", a_selisih), ("A", a_buat), ("A", p_baca), ("N", n_rata)],
                        st=[("P", s_pik), ("A", s_pik), ("N", s_pik)])

    # 8.3 diagram batang
    BAR = [("Jumlah pengunjung perpustakaan", ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"], "Pengunjung"), ("Tabungan sampah (kg)", ["Kelas 5A", "Kelas 5B", "Kelas 5C", "Kelas 5D"], "Berat (kg)"),
           ("Tinggi tanaman kacang (cm)", ["Minggu 1", "Minggu 2", "Minggu 3", "Minggu 4", "Minggu 5"], "Tinggi (cm)"), ("Penjualan kue", ["Senin", "Selasa", "Rabu", "Kamis"], "Banyak kue")]

    def bar(rng, horizontal=False, double=False):
        title, cats, ylab = rng.choice(BAR)
        step = rng.choice([2, 5, 10])
        while True:
            vals = [step * rng.randint(1, 9) for _ in cats]
            if len(set(vals)) == len(vals):
                break
        v2 = None
        if double:
            v2 = [step * rng.randint(1, 9) for _ in cats]
        g = bar_chart_svg(cats, vals, title, ylab, f"Diagram batang {title}", horizontal=horizontal, series2=v2, legend=["Tahun lalu", "Tahun ini"] if double else None)
        return title, cats, vals, v2, g

    def p_baca_bar(rng):
        title, cats, vals, _, g = bar(rng, horizontal=rng.random() < .4)
        i = rng.randrange(len(cats))
        return dict(stim="Perhatikan diagram batang berikut.", gambar=g, q=f"Nilai data pada \u201c{cats[i]}\u201d adalah ....", ans=str(vals[i]),
                    dis=[str(vals[i] + 5), str(vals[(i + 1) % len(vals)]), str(vals[i] - 2 if vals[i] > 2 else vals[i] + 10)],
                    pemb=f"Ujung batang {cats[i]} sejajar dengan nilai {vals[i]}.", ind="Membaca diagram batang")

    def p_tertinggi(rng):
        title, cats, vals, _, g = bar(rng)
        mode = rng.choice(["tertinggi", "terendah"])
        i = vals.index(max(vals) if mode == "tertinggi" else min(vals))
        return dict(stim="Perhatikan diagram batang berikut.", gambar=g, q=f"Data dengan nilai {mode} adalah ....", ans=cats[i],
                    dis=rng.sample([c for k, c in enumerate(cats) if k != i], 3), pemb=f"Batang {mode} adalah {cats[i]} ({vals[i]}).", ind="Menentukan data tertinggi/terendah")

    def a_jumlah(rng):
        title, cats, vals, _, g = bar(rng, horizontal=rng.random() < .5)
        return dict(stim="Perhatikan diagram batang berikut.", gambar=g, q="Jumlah seluruh data pada diagram adalah ....", ans=str(sum(vals)),
                    dis=[str(sum(vals) - vals[0]), str(max(vals) * len(vals)), str(sum(vals) + 10)], pemb=f"{' + '.join(map(str, vals))} = {sum(vals)}.",
                    ind="Menjumlahkan data dari diagram batang")

    def a_ganda(rng):
        title, cats, vals, v2, g = bar(rng, double=True)
        naik = [c for c, a, b in zip(cats, vals, v2) if b > a]
        return dict(stim="Diagram batang ganda berikut membandingkan data tahun lalu (biru) dan tahun ini (jingga).", gambar=g,
                    q="Banyak kategori yang nilainya naik pada tahun ini adalah ....", ans=str(len(naik)),
                    dis=[str(x) for x in range(0, len(cats) + 1) if x != len(naik)][:3], pemb=f"Kategori yang naik: {', '.join(naik) or 'tidak ada'}.",
                    ind="Membaca diagram batang ganda")

    def n_rata2(rng):
        title, cats, vals, _, g = bar(rng)
        if sum(vals) % len(vals):
            return n_rata2(rng)
        r = sum(vals) // len(vals)
        return dict(stim="Perhatikan diagram batang berikut.", gambar=g, q="Rata-rata data tersebut adalah ....", ans=str(r),
                    dis=[str(sum(vals)), str(max(vals) - min(vals)), str(r + 5)], pemb=f"Rata-rata = {sum(vals)} : {len(vals)} = {r}.",
                    ind="Menalar rata-rata dari diagram batang")

    def n_kenaikan(rng):
        title, cats, vals, v2, g = bar(rng, double=True)
        d = [b - a for a, b in zip(vals, v2)]
        i = d.index(max(d))
        if max(d) <= 0 or d.count(max(d)) > 1:
            return n_kenaikan(rng)
        return dict(stim="Diagram batang ganda berikut membandingkan data tahun lalu (biru) dan tahun ini (jingga).", gambar=g,
                    q="Kategori yang mengalami kenaikan paling besar adalah ....", ans=cats[i], dis=rng.sample([c for k, c in enumerate(cats) if k != i], 3),
                    pemb=f"Selisih tahun ini \u2212 tahun lalu: " + ", ".join(f"{c} {x:+d}" for c, x in zip(cats, d)) + ".", ind="Menalar perubahan data pada diagram batang ganda")

    def s_bar(rng):
        title, cats, vals, _, g = bar(rng, horizontal=rng.random() < .4)
        srt = sorted(zip(vals, cats))
        Tt = [f"Nilai tertinggi ada pada {srt[-1][1]}.", f"Selisih nilai tertinggi dan terendah adalah {srt[-1][0] - srt[0][0]}.", f"Jumlah seluruh data adalah {sum(vals)}.",
              f"Nilai {cats[0]} adalah {vals[0]}."]
        Ff = [f"Nilai tertinggi ada pada {srt[0][1]}.", f"Selisih nilai tertinggi dan terendah adalah {srt[-1][0] + srt[0][0]}.", f"Jumlah seluruh data adalah {sum(vals) + 5}.",
              f"Nilai {cats[0]} adalah {vals[0] + 5}."]
        return dict(stim="Perhatikan diagram batang berikut.", gambar=g, T=Tt, F=Ff, pemb="Data: " + ", ".join(f"{c} = {v}" for c, v in zip(cats, vals)) + ".",
                    ind="Menganalisis data pada diagram batang")

    T["MTK.8.3"] = dict(pg=[("P", p_baca_bar), ("P", p_tertinggi), ("A", a_jumlah), ("A", a_ganda), ("N", n_rata2), ("N", n_kenaikan)],
                        st=[("P", s_bar), ("A", s_bar), ("N", s_bar)])
    return T


def tri_svg_local(a, b, c):
    from bab45 import tri_svg
    return tri_svg(a, b, c)
