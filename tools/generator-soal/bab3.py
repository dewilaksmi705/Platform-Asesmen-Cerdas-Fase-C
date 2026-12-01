"""Bab 3 Bilangan Pecahan."""
from fractions import Fraction as F
from math import gcd
from util import *

DEN = [2, 3, 4, 5, 6, 8, 10, 12]


def fs(f):
    return frac_str(f)


def rand_frac(rng, dens=DEN, proper=True):
    d = rng.choice(dens)
    n = rng.randint(1, d - 1) if proper else rng.randint(1, 2 * d)
    return F(n, d)


def raw(n, d):
    return f"{n}/{d}"


def templates():
    T = {}

    # 3.1 membandingkan & mengurutkan
    def p_gambar(rng):
        d = rng.choice([3, 4, 5, 6, 8, 10])
        n = rng.randint(1, d - 1)
        g = fraction_bar_svg(d, n, f"Pita dibagi {d} bagian sama besar") if rng.random() < .5 else fraction_circle_svg(d, n, f"Lingkaran dibagi {d} bagian")
        return dict(stim="Perhatikan gambar berikut. Bagian yang berwarna menunjukkan sebuah pecahan.", gambar=g,
                    q="Pecahan yang ditunjukkan oleh bagian berwarna adalah ....", ans=raw(n, d),
                    dis=[raw(d - n, d) if d - n != n else raw(n, d + 1), raw(n, d - n) if d - n != n else raw(n + 1, d), raw(d, n)],
                    pemb=f"Ada {d} bagian sama besar dan {n} bagian berwarna, jadi pecahannya {n}/{d}.",
                    ind="Menentukan pecahan dari gambar")

    def p_banding(rng):
        while True:
            a, b = rand_frac(rng), rand_frac(rng)
            if a != b and a.denominator != b.denominator:
                break
        sym = ">" if a > b else "<"
        return dict(stim="", q=f"Tanda yang tepat untuk {fs(a)} … {fs(b)} adalah ....", ans=sym, dis=["<" if sym == ">" else ">", "=", "×"],
                    pemb=f"Samakan penyebut: {fs(a)} = {a.numerator * b.denominator}/{a.denominator * b.denominator} dan {fs(b)} = {b.numerator * a.denominator}/{a.denominator * b.denominator}. Jadi {fs(a)} {sym} {fs(b)}.",
                    ind="Membandingkan dua pecahan berpenyebut berbeda")

    def p_senilai(rng):
        f = rand_frac(rng, [2, 3, 4, 5])
        k = rng.randint(2, 5)
        ans = raw(f.numerator * k, f.denominator * k)
        return dict(stim="", q=f"Pecahan yang senilai dengan {fs(f)} adalah ....", ans=ans,
                    dis=[raw(f.numerator + k, f.denominator + k), raw(f.numerator * k, f.denominator + k), raw(f.numerator, f.denominator * k)],
                    pemb=f"Kalikan pembilang dan penyebut dengan {k}: {ans}.", ind="Menentukan pecahan senilai")

    def a_pizza(rng):
        n1, n2 = rng.sample(NAMA, 2)
        while True:
            a, b = rand_frac(rng, [3, 4, 5, 6, 8]), rand_frac(rng, [3, 4, 5, 6, 8])
            if a != b:
                break
        mk = rng.choice(["kue bolu", "martabak", "pizza", "roti"])
        big = n1 if a > b else n2
        return dict(stim=f"{n1} memakan {fs(a)} bagian {mk}, sedangkan {n2} memakan {fs(b)} bagian {mk} yang sama besar.",
                    q=f"Pernyataan yang tepat adalah ....", ans=f"{big} memakan {mk} lebih banyak",
                    dis=[f"{n2 if big == n1 else n1} memakan {mk} lebih banyak", f"{n1} dan {n2} memakan {mk} sama banyak", f"Tidak dapat dibandingkan karena penyebutnya berbeda"],
                    pemb=f"{fs(a)} {'>' if a > b else '<'} {fs(b)}, jadi {big} memakan lebih banyak.",
                    ind="Membandingkan pecahan dalam konteks")

    def a_tabel(rng):
        names = rng.sample(NAMA, 4)
        fr = []
        while len(fr) < 4:
            f = rand_frac(rng, [2, 3, 4, 5, 6, 8, 10])
            if f not in fr:
                fr.append(f)
        mode = rng.choice(["paling banyak", "paling sedikit"])
        idx = fr.index(max(fr) if mode == "paling banyak" else min(fr))
        return dict(stim="Tabel berikut menunjukkan bagian tugas proyek yang sudah diselesaikan setiap murid.",
                    tabel={"header": ["Nama", "Bagian Tugas Selesai"], "rows": [[n, fs(f)] for n, f in zip(names, fr)]},
                    q=f"Murid yang sudah menyelesaikan tugas {mode} adalah ....", ans=names[idx], dis=[n for i, n in enumerate(names) if i != idx],
                    pemb="Samakan penyebut atau ubah ke desimal untuk membandingkan: " + ", ".join(f"{fs(f)} = {float(f):.2f}".replace(".", ",") for f in fr) + ".",
                    ind="Membandingkan pecahan pada data tabel")

    def n_urut(rng):
        fr = []
        while len(fr) < 4:
            f = rand_frac(rng, [2, 3, 4, 5, 6, 8, 12])
            if f not in fr:
                fr.append(f)
        srt = sorted(fr)
        ans = "; ".join(fs(x) for x in srt)
        sh = fr[:]

        def perm():
            rng.shuffle(sh)
            return "; ".join(fs(x) for x in sh)
        bynum = "; ".join(fs(x) for x in sorted(fr, key=lambda x: (x.numerator, x.denominator)))
        byden = "; ".join(fs(x) for x in sorted(fr, key=lambda x: x.denominator))
        return dict(stim="Diketahui pecahan: " + "; ".join(fs(x) for x in rng.sample(fr, 4)) + ".",
                    q="Urutan pecahan dari yang terkecil adalah ....", ans=ans, dis=[bynum, byden, "; ".join(fs(x) for x in srt[::-1])],
                    extra=perm, pemb=f"Samakan penyebut lalu bandingkan pembilangnya: {ans}.", ind="Mengurutkan pecahan berpenyebut berbeda")

    def n_antara(rng):
        while True:
            a, b = sorted([rand_frac(rng, [3, 4, 5, 6]), rand_frac(rng, [3, 4, 5, 6])])
            if b - a >= F(1, 6):
                break
        mid = (a + b) / 2
        out = [b + F(1, 12), a - F(1, 12) if a > F(1, 12) else b + F(1, 6), F(1, 1)]
        return dict(stim="", q=f"Pecahan yang terletak di antara {fs(a)} dan {fs(b)} adalah ....", ans=fs(mid),
                    dis=[fs(x) for x in out],
                    pemb=f"Samakan penyebut, lalu cari pecahan di antaranya; misalnya {fs(mid)} (nilai tengah).",
                    ind="Menalar pecahan di antara dua pecahan")

    def s_banding(rng):
        Tt, Ff = [], []
        for _ in range(4):
            while True:
                a, b = rand_frac(rng), rand_frac(rng)
                if a != b:
                    break
            s, w = (">", "<") if a > b else ("<", ">")
            Tt.append(f"{fs(a)} {s} {fs(b)}")
            Ff.append(f"{fs(a)} {w} {fs(b)}")
        f = rand_frac(rng, [2, 3, 4])
        Tt.append(f"{fs(f)} = {f.numerator * 3}/{f.denominator * 3}")
        Ff.append(f"{fs(f)} = {f.numerator + 3}/{f.denominator + 3}")
        return dict(stim="Perhatikan pernyataan perbandingan pecahan berikut.", T=Tt, F=Ff,
                    pemb="Samakan penyebut untuk membandingkan pecahan.", ind="Menentukan kebenaran perbandingan pecahan")

    def s_tabel(rng):
        names = rng.sample(NAMA, 3)
        fr = []
        while len(fr) < 3:
            f = rand_frac(rng, [3, 4, 5, 6, 8])
            if f not in fr:
                fr.append(f)
        d = dict(zip(names, fr))
        srt = sorted(names, key=lambda n: d[n])
        Tt = [f"Air minum {srt[-1]} paling banyak tersisa.", f"Air minum {srt[0]} paling sedikit tersisa.",
              f"Air minum {srt[1]} lebih banyak daripada air minum {srt[0]}."]
        Ff = [f"Air minum {srt[0]} paling banyak tersisa.", f"Air minum {srt[1]} lebih banyak daripada air minum {srt[2]}.",
              f"Air minum {srt[-1]} paling sedikit tersisa."]
        return dict(stim="Tiga murid membawa botol minum yang sama besar. Tabel menunjukkan bagian air yang tersisa.",
                    tabel={"header": ["Nama", "Sisa Air"], "rows": [[n, fs(d[n]) + " botol"] for n in names]}, T=Tt, F=Ff,
                    pemb="Urutan: " + " < ".join(fs(d[n]) for n in srt) + ".", ind="Membandingkan pecahan dalam data")

    T["MTK.3.1"] = dict(pg=[("P", p_gambar), ("P", p_banding), ("P", p_senilai), ("A", a_pizza), ("A", a_tabel), ("N", n_urut), ("N", n_antara)],
                        st=[("P", s_banding), ("A", s_tabel), ("N", s_tabel)])

    # 3.2 & 3.3 penjumlahan/pengurangan
    def mk_op(op):
        sym = "+" if op == "+" else "−"
        word = "penjumlahan" if op == "+" else "pengurangan"

        def calc(a, b):
            return a + b if op == "+" else a - b

        def pick_pair(rng, same):
            while True:
                if same:
                    d = rng.choice([5, 6, 7, 8, 9, 10, 12])
                    x, y = rng.sample(range(1, d), 2)
                    a, b = F(x, d), F(y, d)
                    if op == "-" and a < b:
                        a, b = b, a
                    return a, b, d
                a, b = rand_frac(rng, [2, 3, 4, 5, 6]), rand_frac(rng, [3, 4, 5, 6, 8])
                if a.denominator != b.denominator and (op == "+" or a > b):
                    return a, b, None

        def p_sama(rng):
            a, b, d = pick_pair(rng, True)
            r = calc(a, b)
            wrong1 = f"{(a.numerator * (d // a.denominator)) + (1 if op == '+' else -1) * (b.numerator * (d // b.denominator))}/{d * 2}"
            return dict(stim="", q=f"Hasil dari {raw(a.numerator * d // a.denominator, d)} {sym} {raw(b.numerator * d // b.denominator, d)} adalah ....",
                        ans=fs(r), dis=[wrong1, fs(calc(a, b) + F(1, d)), fs(a + b if op == "-" else abs(a - b))],
                        pemb=f"Penyebut sama, cukup {word} pembilangnya: hasilnya {fs(r)} (disederhanakan bila perlu).",
                        ind=f"Menghitung {word} pecahan berpenyebut sama")

        def p_beda(rng):
            a, b, _ = pick_pair(rng, False)
            r = calc(a, b)
            naive = F(a.numerator + (b.numerator if op == "+" else -b.numerator), a.denominator + b.denominator) if (op == "+" or a.numerator > b.numerator) else F(1, a.denominator + b.denominator)
            return dict(stim="", q=f"Hasil dari {fs(a)} {sym} {fs(b)} adalah ....", ans=fs(r),
                        dis=[naive_str(a, b, op), fs(r + F(1, a.denominator * b.denominator)), fs(a + b if op == "-" else abs(a - b) if a != b else a)],
                        pemb=f"Samakan penyebut menjadi {lcm_(a.denominator, b.denominator)}, lalu {word}kan pembilangnya: {fs(r)}.",
                        ind=f"Menghitung {word} pecahan berpenyebut berbeda")

        def a_cerita(rng):
            a, b, _ = pick_pair(rng, rng.random() < .3)
            nama = rng.choice(NAMA)
            if op == "+":
                ctx = rng.choice([(f"{nama} menuang {fs(a)} liter susu ke dalam panci, lalu menambahkan {fs(b)} liter susu lagi.", "Banyak susu di dalam panci sekarang adalah ....", "liter"),
                                  (f"Hari Senin {nama} membaca {fs(a)} bagian buku dan hari Selasa membaca {fs(b)} bagian buku yang sama.", "Bagian buku yang sudah dibaca adalah ....", "bagian"),
                                  (f"{nama} membeli {fs(a)} kg gula pasir dan {fs(b)} kg gula merah.", "Berat gula seluruhnya adalah ....", "kg")])
            else:
                ctx = rng.choice([(f"{nama} memiliki {fs(a)} meter pita. Sebanyak {fs(b)} meter dipakai untuk menghias kado.", "Sisa pita adalah ....", "meter"),
                                  (f"Ibu memiliki {fs(a)} kg tepung. Ibu memakai {fs(b)} kg untuk membuat kue.", "Sisa tepung adalah ....", "kg"),
                                  (f"Sebuah kolam berisi air {fs(a)} bagian. Sebanyak {fs(b)} bagian air dikuras.", "Bagian air yang tersisa adalah ....", "bagian")])
            r = calc(a, b)
            u = ctx[2]
            if op == "+" and u == "bagian" and r > 1:
                return a_cerita(rng)
            return dict(stim=ctx[0], q=ctx[1], ans=f"{fs(r)} {u}",
                        dis=[f"{a.numerator + (b.numerator if op == '+' else max(1, b.numerator))}/{a.denominator + b.denominator} {u}", f"{fs(a + b if op == '-' else abs(a - b) if a != b else a * 2)} {u}", f"{fs(r + F(1, 12))} {u}"],
                        pemb=f"{fs(a)} {sym} {fs(b)} = {fs(r)} {u}.", ind=f"Menerapkan {word} pecahan dalam konteks")

        def n_hilang(rng):
            a, b, _ = pick_pair(rng, False)
            r = calc(a, b)
            return dict(stim=f"Perhatikan kalimat matematika berikut: {fs(a)} {sym} □ = {fs(r)}.",
                        q="Pecahan yang tepat untuk □ adalah ....", ans=fs(b),
                        dis=[fs(r + a) if op == "+" else fs(a + r), fs(b + F(1, b.denominator)), fs(r)],
                        pemb=f"□ = {fs(a)} {'−' if op == '+' else '−'} {fs(r)} = {fs(b)}." if op == "-" else f"□ = {fs(r)} − {fs(a)} = {fs(b)}.",
                        ind=f"Menalar bilangan yang belum diketahui pada {word} pecahan")

        def n_gambar(rng):
            d = rng.choice([4, 6, 8, 10])
            x = rng.randint(1, d - 2)
            y = rng.randint(1, d - x - 1) if op == "+" else rng.randint(1, x)
            if op == "-" and y == x:
                y = max(1, x - 1)
            r = F(x + y, d) if op == "+" else F(x - y, d)
            if r == 0:
                return n_gambar(rng)
            return dict(stim=f"Pita {d} bagian sama panjang berikut menunjukkan {x}/{d} bagian yang sudah diwarnai. " +
                        (f"Kemudian {y}/{d} bagian lagi diwarnai." if op == "+" else f"Kemudian warna pada {y}/{d} bagian dihapus."),
                        gambar=fraction_bar_svg(d, x, f"Pita {d} bagian, {x} bagian berwarna"),
                        q="Bagian pita yang berwarna sekarang adalah ....", ans=fs(r),
                        dis=[fs(F(x, d)), f"{x + y if op == '+' else x - y}/{d + d}", fs(F(d - (x + y if op == '+' else x - y), d))],
                        pemb=f"{x}/{d} {sym} {y}/{d} = {fs(r)}.", ind=f"Menalar {word} pecahan dengan model gambar")

        def s_hitung(rng):
            Tt, Ff = [], []
            for _ in range(4):
                a, b, _ = pick_pair(rng, rng.random() < .4)
                r = calc(a, b)
                Tt.append(f"{fs(a)} {sym} {fs(b)} = {fs(r)}")
                Ff.append(f"{fs(a)} {sym} {fs(b)} = {a.numerator + (b.numerator if op == '+' else -b.numerator)}/{a.denominator + b.denominator}"
                          if (op == "+" or a.numerator > b.numerator) else f"{fs(a)} {sym} {fs(b)} = {fs(r + F(1, 2))}")
            return dict(stim=f"Perhatikan hasil {word} pecahan yang ditulis beberapa murid.", T=Tt, F=Ff,
                        pemb="Samakan penyebut terlebih dahulu; jangan menjumlahkan/mengurangkan penyebut.",
                        ind=f"Memeriksa kebenaran hasil {word} pecahan")

        def s_cerita(rng):
            a, b, _ = pick_pair(rng, False)
            r = calc(a, b)
            if op == "+" and r >= 1:
                return s_cerita(rng)
            if op == "+":
                stim = f"Pak Tani menanam padi pada {fs(a)} bagian sawah dan jagung pada {fs(b)} bagian sawah."
                Tt = [f"Bagian sawah yang ditanami adalah {fs(r)}.", f"Bagian sawah yang belum ditanami adalah {fs(1 - r)}." if r < 1 else f"Seluruh sawah sudah ditanami.",
                      f"Bagian sawah untuk padi {'lebih' if a > b else 'kurang'} dari bagian untuk jagung."]
                Ff = [f"Bagian sawah yang ditanami adalah {a.numerator + b.numerator}/{a.denominator + b.denominator}.",
                      f"Bagian sawah yang belum ditanami adalah {fs(r)}.", f"Bagian sawah untuk padi {'kurang' if a > b else 'lebih'} dari bagian untuk jagung."]
            else:
                stim = f"Persediaan beras di dapur umum {fs(a)} karung. Sebanyak {fs(b)} karung dimasak untuk warga."
                Tt = [f"Sisa beras adalah {fs(r)} karung.", f"Beras yang dimasak {'lebih' if b > r else 'kurang'} dari sisa beras." if b != r else "Beras yang dimasak sama dengan sisa beras.",
                      f"Jika ditambah {fs(b)} karung lagi, persediaan kembali menjadi {fs(a)} karung."]
                Ff = [f"Sisa beras adalah {fs(a + b)} karung.", f"Beras yang dimasak {'kurang' if b > r else 'lebih'} dari sisa beras." if b != r else "Sisa beras adalah 0 karung.",
                      f"Sisa beras adalah {fs(r + F(1, 4))} karung."]
            return dict(stim=stim, T=Tt, F=Ff, pemb=f"{fs(a)} {sym} {fs(b)} = {fs(r)}.", ind=f"Menganalisis soal cerita {word} pecahan")

        return dict(pg=[("P", p_sama), ("P", p_beda), ("A", a_cerita), ("A", p_beda), ("N", n_hilang), ("N", n_gambar)],
                    st=[("P", s_hitung), ("A", s_cerita), ("N", s_cerita)]), (p_sama, p_beda, a_cerita, n_hilang, s_cerita)

    T["MTK.3.2"], add = mk_op("+")
    T["MTK.3.3"], sub = mk_op("-")

    # 3.4 soal cerita campuran
    def a_campur(rng):
        while True:
            a, b, c = rand_frac(rng, [2, 3, 4]), rand_frac(rng, [4, 6, 8]), rand_frac(rng, [3, 4, 6])
            if a + b > c:
                break
        r = a + b - c
        nama = rng.choice(NAMA)
        return dict(stim=f"{nama} memiliki {fs(a)} kg terigu. Ibu memberi lagi {fs(b)} kg. Kemudian {nama} memakai {fs(c)} kg untuk membuat donat.",
                    q="Sisa terigu sekarang adalah ....", ans=f"{fs(r)} kg", dis=[f"{fs(a + b + c)} kg", f"{fs(a + b)} kg", f"{fs(abs(a - b - c) if a - b - c != r else r + F(1, 4))} kg"],
                    pemb=f"{fs(a)} + {fs(b)} − {fs(c)} = {fs(r)} kg.", ind="Menyelesaikan soal cerita dua langkah pecahan")

    def n_sisa_bagian(rng):
        while True:
            a, b = rand_frac(rng, [3, 4, 5, 6]), rand_frac(rng, [3, 4, 6, 8])
            if a + b < 1:
                break
        r = 1 - a - b
        return dict(stim=f"Sebuah kebun sekolah ditanami sayuran. Sebanyak {fs(a)} bagian ditanami bayam dan {fs(b)} bagian ditanami kangkung. Sisanya ditanami cabai.",
                    tabel={"header": ["Tanaman", "Bagian Kebun"], "rows": [["Bayam", fs(a)], ["Kangkung", fs(b)], ["Cabai", "?"]]},
                    q="Bagian kebun yang ditanami cabai adalah ....", ans=fs(r), dis=[fs(a + b), fs(1 - a), fs(1 - b)],
                    pemb=f"Seluruh kebun = 1. Cabai = 1 − {fs(a)} − {fs(b)} = {fs(r)}.", ind="Menalar bagian sisa dari keseluruhan")

    def n_banding_cerita(rng):
        n1, n2 = rng.sample(NAMA, 2)
        while True:
            a, b, c, d = [rand_frac(rng, [2, 3, 4, 6]) for _ in range(4)]
            if a + b != c + d:
                break
        s1, s2 = a + b, c + d
        lebih = n1 if s1 > s2 else n2
        return dict(stim=f"Dalam dua hari, {n1} berlari {fs(a)} km dan {fs(b)} km. {n2} berlari {fs(c)} km dan {fs(d)} km.",
                    q="Pernyataan yang tepat adalah ....", ans=f"{lebih} berlari lebih jauh {fs(abs(s1 - s2))} km",
                    dis=[f"{n2 if lebih == n1 else n1} berlari lebih jauh {fs(abs(s1 - s2))} km", f"{lebih} berlari lebih jauh {fs(s1 + s2)} km", f"{n1} dan {n2} berlari sama jauh"],
                    pemb=f"{n1}: {fs(s1)} km; {n2}: {fs(s2)} km. Selisih {fs(abs(s1 - s2))} km.", ind="Menalar perbandingan hasil operasi pecahan")

    def s_campur(rng):
        while True:
            a, b, c = rand_frac(rng, [2, 3, 4]), rand_frac(rng, [4, 6, 8]), rand_frac(rng, [3, 4, 6])
            if a + b > c:
                break
        r = a + b - c
        Tt = [f"Setelah diberi tambahan, cat menjadi {fs(a + b)} liter.", f"Sisa cat setelah dipakai adalah {fs(r)} liter.",
              "Soal ini dapat diselesaikan dengan penjumlahan lalu pengurangan pecahan."]
        Ff = [f"Setelah diberi tambahan, cat menjadi {a.numerator + b.numerator}/{a.denominator + b.denominator} liter.", f"Sisa cat setelah dipakai adalah {fs(a + b + c)} liter.",
              f"Sisa cat setelah dipakai adalah {fs(r + F(1, 2))} liter."]
        return dict(stim=f"Pak Budi memiliki {fs(a)} liter cat. Ia membeli lagi {fs(b)} liter cat, lalu memakai {fs(c)} liter untuk mengecat pagar.",
                    T=Tt, F=Ff, pemb=f"{fs(a)} + {fs(b)} − {fs(c)} = {fs(r)} liter.", ind="Menganalisis soal cerita operasi pecahan")

    T["MTK.3.4"] = dict(pg=[("P", add[2]), ("P", sub[2]), ("A", a_campur), ("A", add[2]), ("A", sub[2]), ("N", n_sisa_bagian), ("N", n_banding_cerita)],
                        st=[("P", add[4]), ("A", s_campur), ("N", s_campur), ("N", sub[4])])
    return T


def naive_str(a, b, op):
    n = a.numerator + (b.numerator if op == "+" else -b.numerator)
    if n <= 0:
        n = a.numerator + b.numerator
    return f"{n}/{a.denominator + b.denominator}"


def lcm_(a, b):
    return a * b // gcd(a, b)
