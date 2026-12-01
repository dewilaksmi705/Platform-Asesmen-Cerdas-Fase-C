"""Bab 1 (bilangan cacah s.d. 100.000) dan Bab 9 (s.d. 1.000.000)."""
from itertools import permutations
from util import *

TEMPAT = {1: "satuan", 10: "puluhan", 100: "ratusan", 1000: "ribuan", 10000: "puluh ribuan",
          100000: "ratus ribuan", 1000000: "jutaan"}


def rand_num(rng, mx, distinct=True):
    lo = mx // 10
    while True:
        n = rng.randint(lo, mx - 1)
        d = str(n)
        if distinct and len(set(d)) < len(d) - 1:
            continue
        return n


def digit_places(n):
    s = str(n)
    L = len(s)
    return [(int(ch), 10 ** (L - 1 - i)) for i, ch in enumerate(s)]


def swap_two(rng, n):
    s = list(str(n))
    while True:
        i, j = rng.sample(range(len(s)), 2)
        if s[i] != s[j] and not (min(i, j) == 0 and s[max(i, j)] == "0"):
            s[i], s[j] = s[j], s[i]
            return int("".join(s))


def place_value_table(n):
    places = [p for _, p in digit_places(n)]
    return {"header": [TEMPAT[p].replace(" ", " ").title() for p in places],
            "rows": [[str(d) for d, _ in digit_places(n)]]}


def make_bab(MX, bab):
    lab = fmt(MX)
    T = {}

    # ------------------------------------------------------------------ x.1
    def p_baca(rng):
        n = rand_num(rng, MX)
        while "0" not in str(n)[1:]:
            n = rand_num(rng, MX)
        d1 = terbilang(swap_two(rng, n))
        d2 = terbilang(n + rng.choice([1, 10, 100]) * rng.choice([1, 2, 3]))
        d3 = terbilang(int(str(n).replace("0", "", 1) + "0")) if str(n).count("0") else terbilang(n + 1000)
        return dict(stim="", q=f"Bilangan {fmt(n)} dibaca ....", ans=terbilang(n), dis=[d1, d2, d3],
                    extra=lambda: terbilang(n + rng.randint(1, 99) * 10),
                    pemb=f"{fmt(n)} dibaca per kelompok nilai tempat: {terbilang(n)}.",
                    ind="Membaca lambang bilangan cacah")

    def p_tulis(rng):
        n = rand_num(rng, MX)
        nama = rng.choice(NAMA)
        return dict(stim=f"{nama} menuliskan bilangan yang diucapkan gurunya: “{terbilang(n)}”.",
                    q="Lambang bilangan yang tepat adalah ....", ans=fmt(n),
                    dis=[fmt(swap_two(rng, n)), fmt(n * 10 if n * 10 < MX * 10 else n // 10), fmt(n + 1000 * rng.choice([1, -1]))],
                    extra=numeric_extra(rng, n, 500),
                    pemb=f"“{terbilang(n)}” ditulis {fmt(n)}.", ind="Menulis lambang bilangan dari kata-kata")

    def p_tempat(rng):
        n = rand_num(rng, MX)
        dp = digit_places(n)
        d, p = rng.choice([x for x in dp if x[0] != 0 and [y[0] for y in dp].count(x[0]) == 1] or dp[:1])
        others = [TEMPAT[q] for q in TEMPAT if q != p and q < MX * 10]
        return dict(stim="", q=f"Nilai tempat angka {d} pada bilangan {fmt(n)} adalah ....", ans=TEMPAT[p],
                    dis=rng.sample(others, 3), pemb=f"Angka {d} berada pada posisi {TEMPAT[p]}.",
                    ind="Menentukan nilai tempat angka")

    def a_nilai(rng):
        konteks = rng.choice([("Jumlah penonton pertandingan sepak bola di stadion", "orang"),
                              ("Hasil panen jagung Pak Tani tahun ini", "kg"),
                              ("Jumlah buku di perpustakaan daerah", "buku"),
                              ("Jumlah pengunjung pameran UMKM selama sepekan", "orang")])
        n = rand_num(rng, MX)
        dp = digit_places(n)
        d, p = rng.choice([x for x in dp if x[0] not in (0, 1) and [y[0] for y in dp].count(x[0]) == 1] or [dp[0]])
        val = d * p
        dis = [fmt(d * q) for q in (p * 10, p // 10 if p > 1 else 1000, p * 100 if p * 100 <= MX else 1) if d * q != val]
        return dict(stim=f"{konteks[0]} tercatat {fmt(n)} {konteks[1]}.",
                    q=f"Nilai angka {d} pada bilangan tersebut adalah ....", ans=fmt(val), dis=dis + [str(d)],
                    pemb=f"Angka {d} menempati tempat {TEMPAT[p]}, sehingga nilainya {d} × {fmt(p)} = {fmt(val)}.",
                    ind="Menentukan nilai angka dalam konteks")

    def a_tabel(rng):
        n = rand_num(rng, MX)
        return dict(stim="Perhatikan tabel nilai tempat berikut.", tabel=place_value_table(n),
                    q="Bilangan yang ditunjukkan tabel tersebut adalah ....", ans=fmt(n),
                    dis=[fmt(int(str(n)[::-1])) if str(n)[-1] != "0" else fmt(swap_two(rng, n)), fmt(swap_two(rng, n)), fmt(n + 10000 if n + 10000 < MX else n - 10000)],
                    extra=numeric_extra(rng, n, 900),
                    pemb=f"Susun angka sesuai nilai tempatnya: {fmt(n)}.", ind="Membaca bilangan dari tabel nilai tempat")

    def n_kartu(rng):
        k = len(str(MX)) - 1
        while True:
            digs = rng.sample(range(10), k)
            if 0 in digs:
                break
        pos = rng.choice(["puluhan", "ratusan"])
        idx = {"puluhan": k - 2, "ratusan": k - 3}[pos]
        mode = rng.choice(["terbesar", "terkecil"])
        cand = [int("".join(map(str, p))) for p in permutations(digs) if p[0] != 0 and p[idx] == 0]
        ans = max(cand) if mode == "terbesar" else min(cand)
        allp = [int("".join(map(str, p))) for p in permutations(digs) if p[0] != 0]
        dis = [max(allp) if mode == "terbesar" else min(allp)]
        dis += [x for x in sorted(cand, reverse=(mode == "terbesar"))[1:3]]
        return dict(stim=f"{rng.choice(NAMA)} memiliki kartu angka: " + ", ".join(map(str, digs)) +
                    ". Setiap kartu hanya boleh dipakai satu kali.",
                    q=f"Bilangan {k} angka {mode} yang dapat disusun dengan syarat angka 0 berada di tempat {pos} adalah ....",
                    ans=fmt(ans), dis=[fmt(x) for x in dis], extra=lambda: fmt(rng.choice(cand)),
                    pemb=f"Letakkan 0 di tempat {pos}, lalu susun angka lainnya dari yang {'terbesar' if mode == 'terbesar' else 'terkecil (bukan 0 di depan)'}: {fmt(ans)}.",
                    ind="Menyusun bilangan dengan syarat nilai tempat")

    def n_nilai(rng):
        d = rng.randint(2, 9)
        p = rng.choice([q for q in TEMPAT if 100 <= q < MX])
        val = d * p

        def mk(place):
            while True:
                n = rand_num(rng, MX)
                s = list(str(n))
                L = len(s)
                i = L - 1 - len(str(place)) + 1
                s[i] = str(d)
                n2 = int("".join(s))
                if str(n2).count(str(d)) == 1:
                    return n2
        ans = mk(p)
        dis = [mk(q) for q in rng.sample([q for q in TEMPAT if q != p and q < MX], 3)]
        return dict(stim=f"Sebuah bilangan cacah kurang dari {lab}. Nilai angka {d} pada bilangan itu adalah {fmt(val)}.",
                    q="Bilangan manakah yang memenuhi ciri tersebut?", ans=fmt(ans), dis=[fmt(x) for x in dis],
                    pemb=f"Nilai {fmt(val)} = {d} × {fmt(p)}, jadi angka {d} harus berada di tempat {TEMPAT[p]}. Bilangan yang tepat {fmt(ans)}.",
                    ind="Menalar posisi angka dari nilai angka")

    def s_tempat(rng):
        n = rand_num(rng, MX)
        dp = digit_places(n)
        Tt, Ff = [], []
        for d, p in dp:
            if [x[0] for x in dp].count(d) > 1 or d == 0:
                continue
            Tt.append(f"Angka {d} menempati tempat {TEMPAT[p]}.")
            wrongp = rng.choice([q for q in TEMPAT if q != p and q < MX])
            Ff.append(f"Angka {d} menempati tempat {TEMPAT[wrongp]}.")
            Tt.append(f"Nilai angka {d} adalah {fmt(d * p)}.")
            Ff.append(f"Nilai angka {d} adalah {fmt(d * (p * 10 if p * 10 < MX else p // 10))}.")
        Tt.append(f"Bilangan tersebut dibaca {terbilang(n)}.")
        Ff.append(f"Bilangan tersebut dibaca {terbilang(swap_two(rng, n))}.")
        return dict(stim=f"Perhatikan bilangan {fmt(n)}.", T=Tt, F=Ff,
                    pemb=f"{fmt(n)} = " + " + ".join(fmt(d * p) for d, p in dp if d) + ".",
                    ind="Menganalisis nilai tempat dan nilai angka")

    def s_tabel(rng):
        kota = rng.sample(KOTA, 4)
        nums = [rand_num(rng, MX) for _ in kota]
        Tt, Ff = [], []
        for k, n in zip(kota, nums):
            d, p = digit_places(n)[1]
            if d == 0:
                d, p = digit_places(n)[0]
            Tt.append(f"Pada data kota {k}, angka {d} bernilai {fmt(d * p)}.")
            Ff.append(f"Pada data kota {k}, angka {d} bernilai {fmt(d * p * 10 if p * 10 < MX else d * p // 10)}.")
            Tt.append(f"Data kota {k} dibaca {terbilang(n)}.")
            Ff.append(f"Data kota {k} dibaca {terbilang(swap_two(rng, n))}.")
        return dict(stim="Tabel berikut menunjukkan jumlah pengunjung festival budaya di empat kota.",
                    tabel={"header": ["Kota", "Jumlah Pengunjung"], "rows": [[k, fmt(n)] for k, n in zip(kota, nums)]},
                    T=Tt, F=Ff, pemb="Periksa nilai tempat setiap angka dan cara membaca setiap bilangan.",
                    ind="Membaca dan menentukan nilai angka dari data tabel")

    def s_kartu(rng):
        k = len(str(MX)) - 1
        digs = rng.sample(range(1, 10), k)
        big = int("".join(map(str, sorted(digs, reverse=True))))
        small = int("".join(map(str, sorted(digs))))
        Tt = [f"Bilangan terbesar yang dapat disusun adalah {fmt(big)}.",
              f"Bilangan terkecil yang dapat disusun adalah {fmt(small)}.",
              f"Pada bilangan terbesar, angka {max(digs)} bernilai {fmt(max(digs) * 10 ** (k - 1))}."]
        Ff = [f"Bilangan terbesar yang dapat disusun adalah {fmt(swap_two(rng, big))}.",
              f"Bilangan terkecil yang dapat disusun adalah {fmt(int(str(small)[::-1]))}.",
              f"Pada bilangan terkecil, angka {max(digs)} bernilai {fmt(max(digs) * 10)}."]
        return dict(stim=f"Kartu angka berikut masing-masing dipakai tepat satu kali: {', '.join(map(str, digs))}.",
                    T=Tt, F=Ff, pemb=f"Terbesar: urutkan angka turun ({fmt(big)}); terkecil: urutkan naik ({fmt(small)}).",
                    ind="Menalar susunan bilangan dari kartu angka")

    T[f"MTK.{bab}.1"] = dict(pg=[("P", p_baca), ("P", p_tulis), ("P", p_tempat), ("A", a_nilai), ("A", a_tabel),
                                 ("N", n_kartu), ("N", n_nilai)],
                             st=[("P", s_tempat), ("A", s_tabel), ("N", s_kartu)])

    # ------------------------------------------------------------------ x.2
    def p_simbol(rng):
        a = rand_num(rng, MX)
        b = swap_two(rng, a) if rng.random() < .7 else a
        sym = ">" if a > b else "<" if a < b else "="
        return dict(stim="", q=f"Tanda yang tepat untuk {fmt(a)} … {fmt(b)} adalah ....", ans=sym,
                    dis=[s for s in [">", "<", "="] if s != sym] + ["≥"],
                    pemb=f"Bandingkan angka dari nilai tempat terbesar. {fmt(a)} {sym} {fmt(b)}.",
                    ind="Membandingkan dua bilangan cacah")

    def p_urut(rng):
        base = rand_num(rng, MX)
        nums = sorted({base, swap_two(rng, base), swap_two(rng, base), swap_two(rng, base)})
        while len(nums) < 4:
            nums = sorted(set(nums) | {swap_two(rng, base)})
        nums = nums[:4]
        mode = rng.choice(["terkecil ke terbesar", "terbesar ke terkecil"])
        corr = nums if mode.startswith("terkecil") else nums[::-1]
        sh = nums[:]

        def perm():
            rng.shuffle(sh)
            return "; ".join(fmt(x) for x in sh)
        return dict(stim="Diketahui bilangan: " + "; ".join(fmt(x) for x in rng.sample(nums, 4)) + ".",
                    q=f"Urutan bilangan dari {mode} adalah ....", ans="; ".join(fmt(x) for x in corr),
                    dis=["; ".join(fmt(x) for x in corr[::-1])], extra=perm,
                    pemb="Bandingkan angka pada nilai tempat terbesar, lalu tempat berikutnya jika sama.",
                    ind="Mengurutkan bilangan cacah")

    def a_tabel(rng):
        items = rng.sample(["Sekolah Melati", "Sekolah Kenanga", "Sekolah Mawar", "Sekolah Anggrek", "Sekolah Cempaka"], 4)
        base = rand_num(rng, MX)
        vals = list({base, swap_two(rng, base), swap_two(rng, base), base + rng.randint(1, 9) * 10})
        while len(vals) < 4:
            vals.append(swap_two(rng, base))
            vals = list(set(vals))
        vals = vals[:4]
        rng.shuffle(vals)
        mode = rng.choice(["paling banyak", "paling sedikit"])
        idx = vals.index(max(vals) if mode == "paling banyak" else min(vals))
        return dict(stim="Tabel berikut menunjukkan jumlah sampah plastik (dalam gram) yang dikumpulkan empat sekolah dalam program Sayangi Bumi.",
                    tabel={"header": ["Sekolah", "Sampah Plastik (gram)"], "rows": [[s, fmt(v)] for s, v in zip(items, vals)]},
                    q=f"Sekolah yang mengumpulkan sampah plastik {mode} adalah ....", ans=items[idx],
                    dis=[s for i, s in enumerate(items) if i != idx],
                    pemb=f"Bandingkan keempat bilangan; nilai {mode.split()[1]} adalah {fmt(vals[idx])} milik {items[idx]}.",
                    ind="Membandingkan bilangan pada data tabel")

    def n_kotak(rng):
        while True:
            a = rand_num(rng, MX)
            s = str(a)
            i = rng.randint(1, len(s) - 1)
            if s[i] not in "09":
                break
        d0 = int(s[i])
        nums_ok = [d for d in range(10) if int(s[:i] + str(d) + s[i + 1:]) > a]
        tmpl = s[:i] + "□" + s[i + 1:]
        disp = fmt(int(s[:i] + "0" + s[i + 1:])).replace("0", "□", 0)
        # format manual agar kotak tetap pada posisinya
        L = len(s)
        grp = []
        chars = list(tmpl)
        out = ""
        for j, ch in enumerate(chars):
            out += ch
            if (L - 1 - j) % 3 == 0 and j != L - 1:
                out += "."
        ans = ", ".join(map(str, nums_ok))
        return dict(stim=f"Perhatikan kalimat matematika berikut: {out} > {fmt(a)}.",
                    q="Angka-angka yang dapat menggantikan □ agar kalimat tersebut benar adalah ....", ans=ans,
                    dis=[", ".join(map(str, range(d0, 10))), ", ".join(map(str, range(0, d0))), ", ".join(map(str, range(0, d0 + 1)))],
                    pemb=f"Angka lain sama, jadi angka pada kotak harus lebih dari {d0}: {ans}.",
                    ind="Menalar angka yang memenuhi perbandingan")

    def n_dekat(rng):
        target = rng.randint(2, 9) * (MX // 10)
        nums = []
        while len(nums) < 4:
            x = target + rng.choice([-1, 1]) * rng.randint(100, MX // 25)
            if 0 < x < MX and x not in nums:
                nums.append(x)
        best = min(nums, key=lambda x: abs(x - target))
        if sorted(abs(x - target) for x in nums)[0] == sorted(abs(x - target) for x in nums)[1]:
            return n_dekat(rng)
        return dict(stim=f"Panitia memperkirakan ada {fmt(target)} pengunjung. Empat petugas membuat tebakan jumlah pengunjung sebenarnya.",
                    tabel={"header": ["Petugas", "Tebakan"], "rows": [[n, fmt(v)] for n, v in zip(rng.sample(NAMA, 4), nums)]},
                    q=f"Tebakan yang paling dekat dengan {fmt(target)} adalah ....", ans=fmt(best),
                    dis=[fmt(x) for x in nums if x != best],
                    pemb=f"Hitung selisih tiap tebakan dengan {fmt(target)}; selisih terkecil adalah milik {fmt(best)} ({fmt(abs(best - target))}).",
                    ind="Menalar kedekatan bilangan melalui selisih")

    def s_banding(rng):
        base = rand_num(rng, MX)
        vals = sorted({base, swap_two(rng, base), swap_two(rng, base), base + 100})
        vals = vals[:4] if len(vals) >= 4 else vals + [base + 1000]
        names = rng.sample(NAMA, len(vals))
        data = list(zip(names, vals))
        rng.shuffle(data)
        sv = sorted(data, key=lambda x: x[1])
        Tt = [f"Tabungan {sv[-1][0]} paling banyak.", f"Tabungan {sv[0][0]} paling sedikit.",
              f"Tabungan {sv[1][0]} lebih banyak daripada tabungan {sv[0][0]}.",
              f"Urutan dari yang terkecil: {', '.join(x[0] for x in sv)}."]
        Ff = [f"Tabungan {sv[0][0]} paling banyak.", f"Tabungan {sv[-2][0]} lebih banyak daripada tabungan {sv[-1][0]}.",
              f"Urutan dari yang terkecil: {', '.join(x[0] for x in sv[::-1])}.", f"Tabungan {sv[1][0]} paling sedikit."]
        return dict(stim="Tabel berikut menunjukkan jumlah tabungan beberapa murid dalam setahun.",
                    tabel={"header": ["Nama", "Tabungan"], "rows": [[n, rp(v)] for n, v in data]},
                    T=Tt, F=Ff, pemb="Urutkan: " + " < ".join(rp(v) for _, v in sv) + ".",
                    ind="Membandingkan dan mengurutkan data bilangan")

    def s_simbol(rng):
        Tt, Ff = [], []
        for _ in range(4):
            a = rand_num(rng, MX)
            b = swap_two(rng, a)
            s = ">" if a > b else "<"
            w = "<" if s == ">" else ">"
            Tt.append(f"{fmt(a)} {s} {fmt(b)}")
            Ff.append(f"{fmt(a)} {w} {fmt(b)}")
        return dict(stim="Perhatikan beberapa kalimat perbandingan bilangan.", T=Tt, F=Ff,
                    pemb="Bandingkan angka mulai dari nilai tempat terbesar yang berbeda.",
                    ind="Menentukan kebenaran perbandingan bilangan")

    T[f"MTK.{bab}.2"] = dict(pg=[("P", p_simbol), ("P", p_urut), ("A", a_tabel), ("N", n_kotak), ("N", n_dekat)],
                             st=[("P", s_simbol), ("A", s_banding), ("N", s_simbol)])

    # ------------------------------------------------------------------ x.3
    def p_urai(rng):
        n = rand_num(rng, MX)
        dp = [(d, p) for d, p in digit_places(n) if d]
        ans = " + ".join(fmt(d * p) for d, p in dp)
        w1 = " + ".join(fmt(d * p * (10 if i == 1 else 1)) for i, (d, p) in enumerate(dp))
        w2 = " + ".join(fmt(d * (p // 10 if p > 1 and i == 0 else p)) for i, (d, p) in enumerate(dp))
        w3 = " + ".join(f"{d}" for d, p in dp)
        return dict(stim="", q=f"Bentuk panjang (dekomposisi) dari {fmt(n)} adalah ....", ans=ans, dis=[w1, w2, w3],
                    pemb=f"Uraikan sesuai nilai angkanya: {ans}.", ind="Menguraikan bilangan berdasarkan nilai tempat")

    def p_susun(rng):
        n = rand_num(rng, MX)
        dp = [(d, p) for d, p in digit_places(n) if d]
        parts = [f"{d} {TEMPAT[p]}" for d, p in dp]
        return dict(stim="", q="Bilangan yang tersusun dari " + ", ".join(parts) + " adalah ....", ans=fmt(n),
                    dis=[fmt(swap_two(rng, n)), fmt(int(str(n).replace("0", "")) if "0" in str(n) else n + 10), fmt(n * 10 if n * 10 < MX * 10 else n // 10)],
                    extra=numeric_extra(rng, n, 1000),
                    pemb=f"Jumlahkan: " + " + ".join(fmt(d * p) for d, p in dp) + f" = {fmt(n)}.",
                    ind="Menyusun bilangan dari nilai tempat")

    def a_uang(rng):
        big = 100000 if MX > 100000 else 10000
        pecahan = [big, big // 2, big // 5, big // 10, big // 20]
        cnt = [rng.randint(0, 4) for _ in pecahan]
        cnt[0] = rng.randint(1, 4 if MX > 100000 else 6)
        total = sum(c * p for c, p in zip(cnt, pecahan))
        nama = rng.choice(NAMA)
        rows = [[rp(p), f"{c} lembar"] for p, c in zip(pecahan, cnt) if c]
        return dict(stim=f"{nama} menghitung uang hasil penjualan kerajinan kelas.",
                    tabel={"header": ["Pecahan Uang", "Banyak"], "rows": rows},
                    q="Jumlah seluruh uang tersebut adalah ....", ans=rp(total),
                    dis=[rp(total + pecahan[1]), rp(total - pecahan[-1]), rp(sum(cnt) * pecahan[0] // 2)],
                    extra=lambda: rp(total + rng.choice([-1, 1]) * pecahan[-1] * rng.randint(1, 5)),
                    pemb="Kalikan banyak lembar dengan nilainya lalu jumlahkan: " + " + ".join(rp(c * p) for c, p in zip(cnt, pecahan) if c) + f" = {rp(total)}.",
                    ind="Menyusun nilai uang (komposisi) dalam konteks")

    def n_tidak_baku(rng):
        n = rand_num(rng, MX) // 100 * 100
        dp = digit_places(n)
        top = dp[0][1]
        a = dp[0][0] * top
        rest = n - a
        k = rng.randint(1, dp[0][0])
        a2 = a - k * top
        rest2 = n - a2
        ans = fmt(rest2)
        return dict(stim=f"{rng.choice(NAMA)} menguraikan bilangan {fmt(n)} dengan cara tidak biasa:\n{fmt(n)} = {fmt(a2)} + □",
                    q="Bilangan yang tepat untuk □ adalah ....", ans=ans,
                    dis=[fmt(rest), fmt(rest2 + top), fmt(rest2 - top // 10 if rest2 - top // 10 > 0 else rest2 + top // 10)],
                    extra=numeric_extra(rng, rest2, top),
                    pemb=f"□ = {fmt(n)} − {fmt(a2)} = {ans}.", ind="Menalar dekomposisi tidak baku")

    def n_campur(rng):
        p = 10000 if MX > 100000 else 1000
        a, b, c = rng.randint(2, 9), rng.randint(11, 19), rng.randint(2, 9)
        total = a * p * 10 + b * p + c * (p // 10)
        if total >= MX:
            return n_campur(rng)
        return dict(stim="",
                    q=f"Bilangan yang terdiri atas {a} {TEMPAT[p * 10]}, {b} {TEMPAT[p]}, dan {c} {TEMPAT[p // 10]} adalah ....",
                    ans=fmt(total), dis=[fmt(a * p * 10 + int(str(b)[-1]) * p + c * (p // 10)), fmt(int(f"{a}{b}{c}") * (p // 10)), fmt(total + p)],
                    extra=numeric_extra(rng, total, p),
                    pemb=f"{a} × {fmt(p * 10)} + {b} × {fmt(p)} + {c} × {fmt(p // 10)} = {fmt(total)}.",
                    ind="Menalar komposisi dengan kelompok nilai tempat lebih dari 9")

    def s_urai(rng):
        n = rand_num(rng, MX)
        dp = [(d, p) for d, p in digit_places(n) if d]
        Tt = [f"{fmt(n)} = " + " + ".join(fmt(d * p) for d, p in dp),
              f"{fmt(n)} = {fmt(n - dp[-1][0] * dp[-1][1])} + {fmt(dp[-1][0] * dp[-1][1])}",
              f"{fmt(n)} = {fmt(dp[0][0] * dp[0][1] - dp[0][1])} + {fmt(n - dp[0][0] * dp[0][1] + dp[0][1])}"]
        Ff = [f"{fmt(n)} = " + " + ".join(fmt(d * p * (10 if i == len(dp) - 1 else 1)) for i, (d, p) in enumerate(dp)),
              f"{fmt(n)} = {fmt(n - dp[-1][0] * dp[-1][1])} + {fmt(dp[-1][0] * dp[-1][1] * 10)}",
              f"{fmt(n)} = {fmt(dp[0][0] * dp[0][1])} + {fmt(n - dp[0][0] * dp[0][1] + dp[0][1])}"]
        return dict(stim=f"Beberapa murid menguraikan bilangan {fmt(n)}.", T=Tt, F=Ff,
                    pemb="Periksa apakah jumlah setiap uraian sama dengan bilangan semula.",
                    ind="Memeriksa kebenaran komposisi dan dekomposisi")

    T[f"MTK.{bab}.3"] = dict(pg=[("P", p_urai), ("P", p_susun), ("A", a_uang), ("N", n_tidak_baku), ("N", n_campur)],
                             st=[("P", s_urai), ("A", s_urai), ("N", s_urai)])
    if bab == 9:
        # tambah variasi aplikasi untuk bab 9
        T["MTK.9.2"]["pg"].append(("A", n_dekat))
        T["MTK.9.3"]["pg"].append(("A", p_susun))
    return T


def make_operasi():
    MX = 100000
    T = {}

    def p_hitung(rng):
        op = rng.choice(["+", "−"])
        a, b = rng.randint(10000, 60000), rng.randint(5000, 39000)
        if op == "−" and b > a:
            a, b = b, a
        r = a + b if op == "+" else a - b
        return dict(stim="", q=f"Hasil dari {fmt(a)} {op} {fmt(b)} adalah ....", ans=fmt(r),
                    dis=[fmt(r + 1000), fmt(r - 10), fmt(r + 100 if op == "+" else r - 1000)],
                    extra=numeric_extra(rng, r, 900),
                    pemb=f"Hitung bersusun dengan memperhatikan teknik menyimpan/meminjam: {fmt(r)}.",
                    ind="Menghitung penjumlahan/pengurangan bilangan cacah")

    def p_lawan(rng):
        a, b = rng.randint(10000, 50000), rng.randint(10000, 40000)
        c = a + b
        return dict(stim=f"Diketahui {fmt(a)} + {fmt(b)} = {fmt(c)}.",
                    q="Kalimat pengurangan yang sesuai dengan kalimat tersebut adalah ....",
                    ans=f"{fmt(c)} − {fmt(b)} = {fmt(a)}",
                    dis=[f"{fmt(a)} − {fmt(b)} = {fmt(c)}", f"{fmt(b)} − {fmt(c)} = {fmt(a)}", f"{fmt(c)} − {fmt(a)} = {fmt(c)}"],
                    pemb="Pengurangan adalah kebalikan penjumlahan: jumlah dikurangi salah satu bilangan menghasilkan bilangan yang lain.",
                    ind="Memahami hubungan penjumlahan dan pengurangan")

    def a_cerita(rng):
        konteks = rng.choice([
            ("Koperasi sekolah memiliki {a} lembar kertas. Koperasi membeli lagi {b} lembar.", "+", "Banyak kertas sekarang adalah ....", "lembar"),
            ("Kebun Pak Made menghasilkan {a} kg jeruk. Sebanyak {b} kg dijual ke pasar.", "-", "Sisa jeruk yang belum dijual adalah ....", "kg"),
            ("Tabungan kelas V berjumlah Rp{a}. Kelas membeli buku seharga Rp{b}.", "-", "Sisa tabungan kelas adalah ....", ""),
            ("Pada hari Sabtu ada {a} pengunjung museum dan pada hari Minggu ada {b} pengunjung.", "+", "Jumlah pengunjung kedua hari itu adalah ....", "orang")])
        a, b = rng.randint(20000, 70000), rng.randint(5000, 25000)
        r = a + b if konteks[1] == "+" else a - b
        u = konteks[3]
        f = (lambda x: f"Rp{fmt(x)}") if konteks[3] == "" else (lambda x: f"{fmt(x)} {u}")
        return dict(stim=konteks[0].format(a=fmt(a), b=fmt(b)), q=konteks[2], ans=f(r),
                    dis=[f(a - b if konteks[1] == "+" else a + b), f(r + 1000), f(r - 100)],
                    extra=lambda: f(r + rng.randint(1, 9) * 10),
                    pemb=f"{fmt(a)} {'+' if konteks[1] == '+' else '−'} {fmt(b)} = {fmt(r)}.",
                    ind="Menyelesaikan soal cerita penjumlahan/pengurangan")

    def n_dua_langkah(rng):
        a = rng.randint(40000, 80000)
        b, c = rng.randint(5000, 15000), rng.randint(5000, 15000)
        r = a - b + c
        nama = rng.choice(NAMA)
        return dict(stim=f"Gudang beras desa berisi {fmt(a)} kg beras. Hari Senin {fmt(b)} kg dibagikan kepada warga. Hari Selasa datang kiriman {fmt(c)} kg.",
                    q="Berapa kilogram beras di gudang setelah hari Selasa?", ans=f"{fmt(r)} kg",
                    dis=[f"{fmt(a - b - c)} kg", f"{fmt(a + b + c)} kg", f"{fmt(a + b - c)} kg"],
                    pemb=f"{fmt(a)} − {fmt(b)} + {fmt(c)} = {fmt(r)} kg.", ind="Menyelesaikan masalah dua langkah")

    def n_estimasi(rng):
        a, b = rng.randint(21000, 68000), rng.randint(11000, 29000)
        ra, rb = round(a, -3), round(b, -3)
        est = ra + rb
        return dict(stim=f"Panitia mencatat {fmt(a)} tiket terjual pada hari pertama dan {fmt(b)} tiket pada hari kedua. Panitia ingin memperkirakan jumlahnya dengan pembulatan ke ribuan terdekat.",
                    q="Perkiraan jumlah tiket yang terjual adalah ....", ans=fmt(est),
                    dis=[fmt(a + b), fmt(round(a, -4) + round(b, -4)) if round(a, -4) + round(b, -4) != est else fmt(est + 2000), fmt(est - 1000)],
                    pemb=f"{fmt(a)} ≈ {fmt(ra)} dan {fmt(b)} ≈ {fmt(rb)}, jadi perkiraannya {fmt(est)}.",
                    ind="Menalar estimasi hasil penjumlahan")

    def n_selisih(rng):
        names = rng.sample(["Desa Sukamaju", "Desa Mekarsari", "Desa Sidomulyo", "Desa Tanjung"], 3)
        vals = rng.sample(range(15000, 60000), 3)
        hi, lo = max(vals), min(vals)
        return dict(stim="Tabel berikut menunjukkan hasil panen padi (kg) tiga desa.",
                    tabel={"header": ["Desa", "Hasil Panen (kg)"], "rows": [[n, fmt(v)] for n, v in zip(names, vals)]},
                    q="Selisih hasil panen desa terbanyak dan desa paling sedikit adalah ....", ans=f"{fmt(hi - lo)} kg",
                    dis=[f"{fmt(hi + lo)} kg", f"{fmt(hi - sorted(vals)[1])} kg", f"{fmt(sorted(vals)[1] - lo)} kg"],
                    pemb=f"Terbanyak {fmt(hi)} kg, paling sedikit {fmt(lo)} kg; selisih {fmt(hi - lo)} kg.",
                    ind="Menalar selisih data pada tabel")

    def s_cerita(rng):
        a, b, c = rng.randint(40000, 70000), rng.randint(5000, 15000), rng.randint(5000, 15000)
        Tt = [f"Setelah menjual barang pada hari pertama, sisa stok adalah {fmt(a - b)} buah.",
              f"Total barang yang terjual dalam dua hari adalah {fmt(b + c)} buah.",
              f"Sisa stok setelah dua hari adalah {fmt(a - b - c)} buah."]
        Ff = [f"Sisa stok setelah dua hari adalah {fmt(a - b + c)} buah.",
              f"Total barang yang terjual dalam dua hari adalah {fmt(b + c + 1000)} buah.",
              f"Setelah menjual barang pada hari pertama, sisa stok adalah {fmt(a + b)} buah."]
        return dict(stim=f"Sebuah toko alat tulis memiliki {fmt(a)} buah pensil. Hari pertama terjual {fmt(b)} buah dan hari kedua terjual {fmt(c)} buah.",
                    T=Tt, F=Ff, pemb=f"Sisa = {fmt(a)} − {fmt(b)} − {fmt(c)} = {fmt(a - b - c)}.",
                    ind="Menganalisis informasi soal cerita penjumlahan/pengurangan")

    def s_hitung(rng):
        Tt, Ff = [], []
        for _ in range(3):
            a, b = rng.randint(10000, 50000), rng.randint(5000, 40000)
            Tt.append(f"{fmt(a)} + {fmt(b)} = {fmt(a + b)}")
            Ff.append(f"{fmt(a)} + {fmt(b)} = {fmt(a + b + 1000)}")
            if a > b:
                Tt.append(f"{fmt(a)} − {fmt(b)} = {fmt(a - b)}")
                Ff.append(f"{fmt(a)} − {fmt(b)} = {fmt(a - b + 10)}")
        return dict(stim="Perhatikan hasil hitung beberapa murid berikut.", T=Tt, F=Ff,
                    pemb="Periksa setiap hasil dengan menghitung bersusun.", ind="Memeriksa kebenaran hasil operasi hitung")

    T["MTK.1.4"] = dict(pg=[("P", p_hitung), ("P", p_lawan), ("A", a_cerita), ("N", n_dua_langkah), ("N", n_estimasi), ("N", n_selisih)],
                        st=[("P", s_hitung), ("A", s_cerita), ("N", s_cerita)])
    return T


def templates():
    T = {}
    T.update(make_bab(100000, 1))
    T.update(make_operasi())
    T.update(make_bab(1000000, 9))
    return T
