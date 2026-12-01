"""Bab 2 KPK dan FPB."""
from math import gcd
from util import *


def lcm(a, b):
    return a * b // gcd(a, b)


def kel(n, k):
    return [n * i for i in range(1, k + 1)]


def lst(xs):
    return ", ".join(str(x) for x in xs)


def templates():
    T = {}

    # 2.1 kelipatan
    def p_kel(rng):
        n = rng.randint(3, 12)
        k = 5
        ans = lst(kel(n, k))
        return dict(stim="", q=f"Lima kelipatan pertama dari {n} adalah ....", ans=ans,
                    dis=[lst(range(n, n + k)), lst(kel(n, k + 1)[1:]), lst([n + i * (n + 1) for i in range(k)])],
                    pemb=f"Kelipatan {n} diperoleh dari {n}×1, {n}×2, dan seterusnya: {ans}.", ind="Menentukan kelipatan bilangan")

    def p_bukan(rng):
        n = rng.randint(4, 9)
        ks = rng.sample(range(3, 13), 3)
        bukan = n * rng.randint(3, 12) + rng.randint(1, n - 1)
        return dict(stim="", q=f"Bilangan berikut yang BUKAN kelipatan {n} adalah ....", ans=str(bukan),
                    dis=[str(n * k) for k in ks], pemb=f"{bukan} tidak habis dibagi {n}, sedangkan bilangan lainnya habis dibagi {n}.",
                    ind="Mengenali bilangan yang bukan kelipatan")

    def a_bus(rng):
        n = rng.choice([10, 12, 15, 20])
        jam = rng.randint(6, 8)
        k = rng.randint(3, 6)
        menit = n * k
        h, m = jam + menit // 60, menit % 60
        return dict(stim=f"Bus sekolah berangkat dari terminal setiap {n} menit. Bus pertama berangkat pukul {jam:02d}.00.",
                    q=f"Bus ke-{k + 1} berangkat pukul ....", ans=f"{h:02d}.{m:02d}",
                    dis=[f"{jam + (n * (k + 1)) // 60:02d}.{(n * (k + 1)) % 60:02d}", f"{jam + (n * (k - 1)) // 60:02d}.{(n * (k - 1)) % 60:02d}", f"{jam:02d}.{k + 1:02d}"],
                    extra=lambda: f"{jam + rng.randint(0, 1):02d}.{rng.choice(range(0, 60, 5)):02d}",
                    pemb=f"Bus ke-{k + 1} berangkat {k} × {n} = {menit} menit setelah bus pertama, yaitu pukul {h:02d}.{m:02d}.",
                    ind="Menerapkan kelipatan dalam jadwal")

    def a_lompat(rng):
        n = rng.randint(3, 7)
        k = rng.randint(6, 10)
        hewan = rng.choice(["Katak", "Kanguru mainan", "Kelinci"])
        return dict(stim=f"{hewan} melompat pada garis bilangan mulai dari 0. Setiap lompatan panjangnya {n} satuan.",
                    gambar=number_line_svg(0, n, 6, {}, "Garis bilangan lompatan"),
                    q=f"Setelah {k} kali lompatan, {hewan.lower()} berada di angka ....", ans=str(n * k),
                    dis=[str(n * (k + 1)), str(n + k), str(n * (k - 1))],
                    pemb=f"Posisi = {k} × {n} = {n * k}.", ind="Menentukan kelipatan melalui garis bilangan")

    def n_antara(rng):
        n = rng.randint(6, 13)
        a = rng.randint(20, 60)
        b = a + rng.randint(40, 70)
        cnt = len([x for x in range(a + 1, b) if x % n == 0])
        return dict(stim="", q=f"Banyak bilangan kelipatan {n} yang terletak di antara {a} dan {b} adalah ....", ans=str(cnt),
                    dis=[str(cnt + 1), str(cnt - 1), str((b - a) // n + 2)], extra=lambda: str(cnt + rng.randint(2, 4)),
                    pemb=f"Kelipatan {n} di antara {a} dan {b}: {lst([x for x in range(a + 1, b) if x % n == 0])}; banyaknya {cnt}.",
                    ind="Menalar banyak kelipatan pada rentang tertentu")

    def n_pola(rng):
        n = rng.randint(4, 9)
        start = n * rng.randint(2, 5)
        seq = [start + n * i for i in range(4)]
        k = rng.randint(8, 12)
        return dict(stim=f"Perhatikan barisan bilangan kelipatan: {lst(seq)}, ....",
                    q=f"Bilangan ke-{k} pada barisan tersebut adalah ....", ans=str(start + n * (k - 1)),
                    dis=[str(start + n * k), str(n * k), str(start + n * (k - 2))],
                    pemb=f"Barisan bertambah {n}. Suku ke-{k} = {start} + {k - 1} × {n} = {start + n * (k - 1)}.",
                    ind="Menalar pola kelipatan")

    def s_kel(rng):
        n = rng.randint(3, 9)
        Tt = [f"{n * rng.randint(5, 15)} adalah kelipatan {n}.", f"{n * rng.randint(16, 25)} adalah kelipatan {n}.",
              f"Kelipatan {n} yang kurang dari {n * 4 + 1} adalah {lst(kel(n, 4))}."]
        Ff = [f"{n * rng.randint(5, 15) + 1} adalah kelipatan {n}.", f"{n * rng.randint(16, 25) + rng.randint(1, n - 1)} adalah kelipatan {n}.",
              f"Kelipatan {n} yang kurang dari {n * 4 + 1} adalah {lst(kel(n, 3))}, {n * 4 + 1}."]
        return dict(stim=f"Perhatikan pernyataan tentang kelipatan {n}.", T=Tt, F=Ff,
                    pemb=f"Bilangan disebut kelipatan {n} jika habis dibagi {n}.", ind="Menentukan kebenaran pernyataan kelipatan")

    def s_bus(rng):
        n = rng.choice([10, 12, 15, 20, 30])
        h0 = rng.randint(6, 9)
        kend = rng.choice(["Kereta wisata", "Bus kota", "Kapal penyeberangan", "Angkot sekolah"])

        def t(m):
            m += h0 * 60
            return f"{m // 60:02d}.{m % 60:02d}"
        Tt = [f"{kend} berangkat pukul {t(n * 2)}.", f"{kend} berangkat pukul {t(n * 4)}.",
              f"Dari pukul {t(0)} sampai {t(60)} ada {60 // n + 1} kali keberangkatan.",
              f"Keberangkatan ke-5 terjadi pukul {t(n * 4)}."]
        Ff = [f"{kend} berangkat pukul {t(n + 5)}.", f"Dari pukul {t(0)} sampai {t(60)} ada {60 // n} kali keberangkatan.",
              f"{kend} berangkat pukul {t(n * 3 + 5)}.", f"Keberangkatan ke-5 terjadi pukul {t(n * 5)}."]
        return dict(stim=f"{kend} berangkat setiap {n} menit, dimulai pukul {t(0)}.", T=Tt, F=Ff,
                    pemb=f"Waktu keberangkatan adalah {t(0)} ditambah kelipatan {n} menit.", ind="Menerapkan kelipatan pada jadwal")

    T["MTK.2.1"] = dict(pg=[("P", p_kel), ("P", p_bukan), ("A", a_bus), ("A", a_lompat), ("N", n_antara), ("N", n_pola)],
                        st=[("P", s_kel), ("A", s_bus), ("N", s_bus)])

    # 2.2 KPK
    def pair(rng, lo=3, hi=15):
        while True:
            a, b = rng.sample(range(lo, hi + 1), 2)
            if gcd(a, b) > 1 and lcm(a, b) not in (a, b) and lcm(a, b) <= 120:
                return a, b

    def p_kpk(rng):
        a, b = pair(rng)
        L = lcm(a, b)
        return dict(stim="", q=f"KPK dari {a} dan {b} adalah ....", ans=str(L), dis=[str(a * b) if a * b != L else str(L * 2), str(gcd(a, b)), str(L + max(a, b))],
                    extra=lambda: str(L * 3), pemb=f"Kelipatan {a}: {lst(kel(a, L // a))}; kelipatan {b}: {lst(kel(b, L // b))}. KPK = {L}.",
                    ind="Menentukan KPK dua bilangan")

    def p_kp(rng):
        a, b = pair(rng, 2, 9)
        L = lcm(a, b)
        ans = lst([L, 2 * L, 3 * L])
        return dict(stim="", q=f"Tiga kelipatan persekutuan pertama dari {a} dan {b} adalah ....", ans=ans,
                    dis=[lst([a * b, 2 * a * b, 3 * a * b]) if a * b != L else lst([L, L + a, L + b]), lst(kel(a, 3)), lst([L, L + L // 2, 2 * L])],
                    pemb=f"KPK {a} dan {b} adalah {L}; kelipatan persekutuan adalah kelipatan {L}: {ans}.", ind="Menentukan kelipatan persekutuan")

    def a_lampu(rng):
        a, b = pair(rng, 4, 12)
        L = lcm(a, b)
        return dict(stim=f"Lampu merah berkedip setiap {a} detik dan lampu biru berkedip setiap {b} detik. Kedua lampu berkedip bersamaan pada detik ke-0.",
                    q="Kedua lampu akan berkedip bersamaan lagi pada detik ke- ....", ans=str(L),
                    dis=[str(a * b) if a * b != L else str(2 * L), str(a + b), str(gcd(a, b))], extra=lambda: str(L + a),
                    pemb=f"Waktu berkedip bersama = KPK({a}, {b}) = {L} detik.", ind="Menerapkan KPK pada masalah kejadian bersamaan")

    def a_jadwal(rng):
        while True:
            a, b = pair(rng, 2, 9)
            L = lcm(a, b)
            if L <= 25:
                break
        n1, n2 = rng.sample(NAMA, 2)
        tgl = rng.randint(1, 5)
        return dict(stim=f"{n1} berenang setiap {a} hari sekali dan {n2} berenang setiap {b} hari sekali. Mereka berenang bersama pada tanggal {tgl} Juli.",
                    q="Mereka akan berenang bersama lagi pada tanggal ....", ans=f"{tgl + L} Juli",
                    dis=[f"{tgl + a * b} Juli" if a * b != L and tgl + a * b <= 31 else f"{tgl + L + 1} Juli", f"{tgl + a + b} Juli", f"{tgl + max(a, b)} Juli"],
                    extra=lambda: f"{tgl + L + rng.randint(2, 4)} Juli",
                    pemb=f"KPK({a}, {b}) = {L}, jadi {L} hari setelah tanggal {tgl} Juli, yaitu {tgl + L} Juli.",
                    ind="Menerapkan KPK pada jadwal kegiatan")

    def n_tiga(rng):
        while True:
            a, b, c = sorted(rng.sample(range(2, 11), 3))
            L = lcm(lcm(a, b), c)
            if L <= 90 and L not in (a * b * c,):
                break
        return dict(stim=f"Tiga alarm berbunyi bersamaan pukul 06.00. Alarm A berbunyi setiap {a} menit, alarm B setiap {b} menit, dan alarm C setiap {c} menit.",
                    q="Ketiga alarm akan berbunyi bersamaan lagi setelah ... menit.", ans=str(L),
                    dis=[str(a * b * c), str(lcm(a, b)) if lcm(a, b) != L else str(L * 2), str(a + b + c)], extra=lambda: str(L + c),
                    pemb=f"KPK({a}, {b}, {c}) = {L} menit.", ind="Menalar KPK tiga bilangan")

    def n_minimal(rng):
        a, b = pair(rng, 4, 12)
        L = lcm(a, b)
        return dict(stim=f"Bu Guru ingin membeli kelereng dalam jumlah paling sedikit agar bisa dibagi rata kepada {a} anak atau kepada {b} anak tanpa sisa.",
                    q="Banyak kelereng paling sedikit yang harus dibeli adalah ....", ans=str(L),
                    dis=[str(a * b) if a * b != L else str(2 * L), str(gcd(a, b)), str(a + b)], extra=lambda: str(L + 1),
                    pemb=f"Banyak kelereng harus kelipatan {a} dan {b}; yang paling sedikit = KPK = {L}.",
                    ind="Menalar penggunaan KPK pada masalah pembagian")

    def s_kpk(rng):
        a, b = pair(rng)
        L = lcm(a, b)
        Tt = [f"KPK dari {a} dan {b} adalah {L}.", f"{2 * L} adalah kelipatan persekutuan {a} dan {b}.",
              f"Kelipatan persekutuan {a} dan {b} yang pertama adalah {L}."]
        Ff = [f"KPK dari {a} dan {b} adalah {a * b if a * b != L else L + a}.", f"{L + a} adalah kelipatan persekutuan {a} dan {b}.",
              f"KPK dari {a} dan {b} adalah {gcd(a, b)}."]
        return dict(stim=f"Perhatikan bilangan {a} dan {b}.", T=Tt, F=Ff, pemb=f"KPK({a}, {b}) = {L}.",
                    ind="Menentukan kebenaran pernyataan KPK")

    def s_lampu(rng):
        a, b = pair(rng, 3, 10)
        L = lcm(a, b)
        Tt = [f"Kedua lampu menyala bersamaan pertama kali lagi pada detik ke-{L}.", f"Pada detik ke-{2 * L} kedua lampu menyala bersamaan.",
              f"Dalam 1 menit pertama (setelah detik ke-0), kedua lampu menyala bersamaan sebanyak {60 // L} kali."]
        Ff = [f"Kedua lampu menyala bersamaan pertama kali lagi pada detik ke-{a + b}.", f"Pada detik ke-{L + a} kedua lampu menyala bersamaan.",
              f"Dalam 1 menit pertama (setelah detik ke-0), kedua lampu menyala bersamaan sebanyak {60 // L + 2} kali."]
        return dict(stim=f"Lampu hias A menyala setiap {a} detik dan lampu hias B setiap {b} detik. Keduanya menyala bersamaan pada detik ke-0.",
                    T=Tt, F=Ff, pemb=f"Waktu menyala bersamaan adalah kelipatan KPK({a}, {b}) = {L} detik.",
                    ind="Menganalisis masalah KPK")

    T["MTK.2.2"] = dict(pg=[("P", p_kpk), ("P", p_kp), ("A", a_lampu), ("A", a_jadwal), ("N", n_tiga), ("N", n_minimal)],
                        st=[("P", s_kpk), ("A", s_lampu), ("N", s_lampu)])

    # 2.3 faktor & prima
    def p_faktor(rng):
        n = rng.choice([12, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60])
        f = factors(n)
        ans = lst(f)
        return dict(stim="", q=f"Semua faktor dari {n} adalah ....", ans=ans,
                    dis=[lst(f[1:-1]), lst([x for x in f if x != f[len(f) // 2]]), lst(sorted(set(f[:-1]) | {f[1] + 1}))],
                    pemb=f"Faktor {n} adalah bilangan yang habis membagi {n}: {ans}.", ind="Menentukan faktor suatu bilangan")

    def p_prima(rng):
        primes = [p for p in range(11, 60) if is_prime(p)]
        comp = [c for c in range(9, 60) if not is_prime(c) and c % 2 == 1]
        p = rng.choice(primes)
        return dict(stim="", q="Bilangan berikut yang merupakan bilangan prima adalah ....", ans=str(p),
                    dis=[str(c) for c in rng.sample(comp, 3)],
                    pemb=f"{p} hanya memiliki dua faktor, yaitu 1 dan {p}.", ind="Mengenali bilangan prima")

    def a_kursi(rng):
        n = rng.choice([24, 30, 36, 40, 48])
        f = factors(n)
        ways = [d for d in f if 2 <= d <= n // 2]
        return dict(stim=f"Panitia ingin menyusun {n} kursi menjadi beberapa baris dengan banyak kursi tiap baris sama. Setiap baris berisi paling sedikit 2 kursi dan paling sedikit ada 2 baris.",
                    q="Banyak cara penyusunan yang mungkin adalah ....", ans=str(len(ways)),
                    dis=[str(len(f)), str(len(ways) - 2), str(len(f) // 2)], extra=lambda: str(len(ways) + 1),
                    pemb=f"Banyak kursi per baris harus faktor {n} selain 1 dan {n}: {lst(ways)} → {len(ways)} cara.",
                    ind="Menerapkan faktor pada masalah penyusunan")

    def a_banyak_faktor(rng):
        n = rng.choice([16, 18, 20, 28, 30, 36, 42, 44, 45, 50])
        return dict(stim=f"Dayu menuliskan semua faktor dari {n} pada kartu, satu kartu untuk satu faktor.",
                    q="Banyak kartu yang dibutuhkan Dayu adalah ....", ans=str(len(factors(n))),
                    dis=[str(len(factors(n)) - 2), str(len(factors(n)) + 1), str(n // 2)],
                    pemb=f"Faktor {n}: {lst(factors(n))} → {len(factors(n))} kartu.", ind="Menentukan banyak faktor dalam konteks")

    def n_jumlah_prima(rng):
        a = rng.randint(10, 30)
        b = a + rng.randint(12, 20)
        ps = [p for p in range(a + 1, b) if is_prime(p)]
        s = sum(ps)
        return dict(stim="", q=f"Jumlah semua bilangan prima di antara {a} dan {b} adalah ....", ans=str(s),
                    dis=[str(s - ps[-1]), str(s + (b - 1 if (b - 1) % 2 else b - 2)), str(s + 1 if len(ps) else 2)],
                    extra=lambda: str(s + rng.choice([2, 4, 6])),
                    pemb=f"Bilangan prima di antara {a} dan {b}: {lst(ps)}. Jumlahnya {s}.", ind="Menalar bilangan prima pada rentang")

    def n_tebak(rng):
        n = rng.choice([p for p in range(20, 80) if is_prime(p)])
        return dict(stim=f"{rng.choice(NAMA)} berkata: “Aku memikirkan bilangan antara {n - (n % 10)} dan {n - (n % 10) + 10}. Bilanganku hanya mempunyai dua faktor dan angka satuannya {n % 10}.”",
                    q="Bilangan yang dipikirkan adalah ....", ans=str(n),
                    dis=[str(n + 1), str(n - 1), str(n + 2 if not is_prime(n + 2) else n + 4)],
                    pemb=f"Bilangan yang hanya punya dua faktor adalah bilangan prima; yang memenuhi syarat adalah {n}.",
                    ind="Menalar ciri bilangan prima")

    def s_faktor(rng):
        n = rng.choice([24, 30, 36, 40, 42, 48, 60])
        f = factors(n)
        nf = [x for x in range(2, n) if n % x and x < n // 2]
        Tt = [f"{rng.choice(f[1:-1])} adalah faktor {n}.", f"Banyak faktor {n} adalah {len(f)}.",
              f"Faktor prima dari {n} adalah {lst(sorted(prime_factors(n)))}."]
        Ff = [f"{rng.choice(nf)} adalah faktor {n}.", f"Banyak faktor {n} adalah {len(f) - 1}.",
              f"{n} adalah bilangan prima.", f"Faktor prima dari {n} adalah {lst(sorted(prime_factors(n)) + [9])}."]
        return dict(stim=f"Perhatikan bilangan {n}.", T=Tt, F=Ff, pemb=f"Faktor {n}: {lst(f)}.",
                    ind="Menentukan kebenaran pernyataan tentang faktor")

    def s_prima(rng):
        pr = rng.sample([p for p in range(11, 50) if is_prime(p)], 3)
        cp = rng.sample([c for c in range(15, 50) if not is_prime(c) and c % 2 == 1], 3)
        Tt = [f"{p} adalah bilangan prima." for p in pr] + ["2 adalah satu-satunya bilangan prima genap."]
        Ff = [f"{c} adalah bilangan prima." for c in cp] + ["1 adalah bilangan prima."]
        return dict(stim="Perhatikan pernyataan tentang bilangan prima.", T=Tt, F=Ff,
                    pemb="Bilangan prima tepat memiliki dua faktor: 1 dan bilangan itu sendiri.", ind="Mengidentifikasi bilangan prima")

    T["MTK.2.3"] = dict(pg=[("P", p_faktor), ("P", p_prima), ("A", a_kursi), ("A", a_banyak_faktor), ("N", n_jumlah_prima), ("N", n_tebak)],
                        st=[("P", s_prima), ("A", s_faktor), ("N", s_faktor)])

    # 2.4 FPB
    def pair_g(rng):
        while True:
            g = rng.randint(2, 12)
            x, y = rng.sample(range(2, 8), 2)
            if gcd(x, y) == 1 and g * max(x, y) <= 96:
                return g * x, g * y, g

    def p_fpb(rng):
        a, b, g = pair_g(rng)
        return dict(stim="", q=f"FPB dari {a} dan {b} adalah ....", ans=str(g), dis=[str(lcm(a, b)), str(g // 2 if g > 2 else g + 1), str(g * 2)],
                    extra=lambda: str(g + 3), pemb=f"Faktor persekutuan {a} dan {b}: {lst([d for d in factors(g)])}. Yang terbesar {g}.",
                    ind="Menentukan FPB dua bilangan")

    def p_fp(rng):
        a, b, g = pair_g(rng)
        fp = factors(g)
        return dict(stim="", q=f"Faktor persekutuan dari {a} dan {b} adalah ....", ans=lst(fp),
                    dis=[lst(factors(a)), lst(fp + [g * 2]), lst(fp[1:]) if len(fp) > 1 else "0, 1"],
                    pemb=f"Faktor {a}: {lst(factors(a))}; faktor {b}: {lst(factors(b))}; yang sama: {lst(fp)}.",
                    ind="Menentukan faktor persekutuan")

    def a_parsel(rng):
        a, b, g = pair_g(rng)
        x, y = rng.sample(["buku tulis", "pensil", "penghapus", "spidol", "jeruk", "apel"], 2)
        return dict(stim=f"Pengurus OSIS memiliki {a} {x} dan {b} {y}. Semua barang akan dimasukkan ke dalam bingkisan dengan isi yang sama banyak dan tanpa sisa.",
                    q="Banyak bingkisan paling banyak yang dapat dibuat adalah ....", ans=str(g),
                    dis=[str(lcm(a, b)), str(a + b), str(g // 2 if g > 3 else g + 2)], extra=lambda: str(g * 2),
                    pemb=f"Banyak bingkisan = FPB({a}, {b}) = {g}.", ind="Menerapkan FPB pada pembagian bingkisan")

    def a_isi(rng):
        a, b, g = pair_g(rng)
        return dict(stim=f"Ada {a} kue cokelat dan {b} kue keju yang akan dibagikan ke dalam kotak sebanyak-banyaknya dengan isi sama.",
                    q="Isi setiap kotak adalah ....", ans=f"{a // g} kue cokelat dan {b // g} kue keju",
                    dis=[f"{b // g} kue cokelat dan {a // g} kue keju", f"{g} kue cokelat dan {g} kue keju", f"{a // 2} kue cokelat dan {b // 2} kue keju"],
                    pemb=f"Banyak kotak = FPB({a}, {b}) = {g}. Isi tiap kotak: {a}:{g} = {a // g} cokelat dan {b}:{g} = {b // g} keju.",
                    ind="Menerapkan FPB untuk menentukan isi tiap kelompok")

    def n_pita(rng):
        a, b, g = pair_g(rng)
        a, b = a * 5, b * 5
        g = g * 5
        return dict(stim=f"Dua pita masing-masing panjangnya {a} cm dan {b} cm. Pita akan dipotong menjadi bagian-bagian yang sama panjang dan sepanjang mungkin tanpa sisa.",
                    q="Banyak potongan pita seluruhnya adalah ....", ans=str(a // g + b // g),
                    dis=[str(g), str(a // g), str(lcm(a, b) // g)], extra=lambda: str(a // g + b // g + 1),
                    pemb=f"Panjang potongan = FPB({a}, {b}) = {g} cm. Banyak potongan = {a // g} + {b // g} = {a // g + b // g}.",
                    ind="Menalar FPB pada masalah pemotongan")

    def n_tiga(rng):
        g = rng.randint(3, 9)
        xs = rng.sample([2, 3, 5, 7], 3)
        a, b, c = [g * x for x in xs]
        return dict(stim=f"Kelompok Pramuka memiliki {a} tali, {b} tongkat, dan {c} bendera. Semua perlengkapan dibagi rata ke regu sebanyak mungkin.",
                    q="Banyak regu yang dapat dibentuk adalah ....", ans=str(g), dis=[str(gcd(a, b) if gcd(a, b) != g else g * 2), str(g + 1), str(min(a, b, c))],
                    extra=lambda: str(g * 3), pemb=f"FPB({a}, {b}, {c}) = {g}.", ind="Menalar FPB tiga bilangan")

    def s_fpb(rng):
        a, b, g = pair_g(rng)
        Tt = [f"FPB dari {a} dan {b} adalah {g}.", f"{rng.choice(factors(g))} adalah faktor persekutuan {a} dan {b}.",
              f"Barang dapat dibagi ke paling banyak {g} kelompok sama isi."]
        Ff = [f"FPB dari {a} dan {b} adalah {lcm(a, b)}.", f"{g * 2} adalah faktor persekutuan {a} dan {b}.",
              f"Barang dapat dibagi ke paling banyak {g + 1} kelompok sama isi."]
        return dict(stim=f"Diketahui {a} buku dan {b} pensil akan dibagi rata ke beberapa kelompok tanpa sisa.", T=Tt, F=Ff,
                    pemb=f"FPB({a}, {b}) = {g}.", ind="Menentukan kebenaran pernyataan FPB")

    T["MTK.2.4"] = dict(pg=[("P", p_fpb), ("P", p_fp), ("A", a_parsel), ("A", a_isi), ("N", n_pita), ("N", n_tiga)],
                        st=[("P", s_fpb), ("A", s_fpb), ("N", s_fpb)])

    # 2.5 faktorisasi prima
    NUMS = [24, 30, 36, 40, 42, 45, 48, 50, 54, 56, 60, 63, 72, 75, 80, 84, 90, 96, 100, 108, 120]

    def p_pohon(rng):
        n = rng.choice(NUMS)
        return dict(stim="Perhatikan pohon faktor berikut.", gambar=factor_tree_svg(n, f"Pohon faktor {n}"),
                    q=f"Faktorisasi prima dari {n} adalah ....", ans=pf_str(n),
                    dis=[pf_str(n).replace("×", "+"), " × ".join(str(p) for p in sorted(prime_factors(n))), f"2 × {n // 2}"],
                    pemb=f"Bilangan prima pada ujung cabang: {pf_str(n)}.", ind="Menentukan faktorisasi prima dari pohon faktor")

    def p_hilang(rng):
        n = rng.choice(NUMS)
        p = smallest_prime(n)
        return dict(stim="Perhatikan pohon faktor berikut. Tanda ? menggantikan sebuah bilangan.",
                    gambar=factor_tree_svg(n, f"Pohon faktor {n} dengan bagian hilang", hide={n // p}),
                    q="Bilangan yang tepat untuk menggantikan tanda ? adalah ....", ans=str(n // p),
                    dis=[str(n // p + p), str(n - p), str(n // (p + 1)) if n % (p + 1) == 0 else str(n // p - 1)],
                    extra=lambda: str(n // p + 2),
                    pemb=f"{n} : {p} = {n // p}.", ind="Melengkapi pohon faktor")

    def a_kpk_fp(rng):
        while True:
            a, b = rng.sample(NUMS[:14], 2)
            if gcd(a, b) > 1:
                break
        L = lcm(a, b)
        return dict(stim=f"Diketahui faktorisasi prima: {a} = {pf_str(a)} dan {b} = {pf_str(b)}.",
                    q=f"KPK dari {a} dan {b} adalah ....", ans=fmt(L), dis=[fmt(gcd(a, b)), fmt(a * b), fmt(L * 2)],
                    pemb=f"KPK = hasil kali semua faktor prima dengan pangkat terbesar = {pf_str(L)} = {L}.",
                    ind="Menentukan KPK dengan faktorisasi prima")

    def a_fpb_fp(rng):
        while True:
            a, b = rng.sample(NUMS, 2)
            if gcd(a, b) > 2:
                break
        g = gcd(a, b)
        return dict(stim=f"Diketahui faktorisasi prima: {a} = {pf_str(a)} dan {b} = {pf_str(b)}.",
                    q=f"FPB dari {a} dan {b} adalah ....", ans=str(g), dis=[str(lcm(a, b)), str(g * 2), str(g // 2 if g % 2 == 0 else g + 2)],
                    pemb=f"FPB = hasil kali faktor prima yang sama dengan pangkat terkecil = {pf_str(g)} = {g}.",
                    ind="Menentukan FPB dengan faktorisasi prima")

    def n_dari_fp(rng):
        n = rng.choice(NUMS)
        return dict(stim=f"Sebuah bilangan memiliki faktorisasi prima {pf_str(n)}.",
                    q="Bilangan tersebut adalah ....", ans=str(n),
                    dis=[str(sum(p * e for p, e in prime_factors(n).items())), str(n * 2), str(n // 2 + 3)],
                    pemb=f"{pf_str(n)} = {n}.", ind="Menalar bilangan dari faktorisasi prima")

    def s_fp(rng):
        n = rng.choice(NUMS)
        f = prime_factors(n)
        Tt = [f"Faktorisasi prima dari {n} adalah {pf_str(n)}.", f"Faktor prima dari {n} adalah {lst(sorted(f))}.",
              f"{n} habis dibagi {max(f)}."]
        Ff = [f"Faktorisasi prima dari {n} adalah {pf_str(n * 2)}.", f"Faktor prima dari {n} adalah {lst(sorted(f) + [n // max(f)])}.",
              f"{n} habis dibagi {next(p for p in [7, 11, 13, 3, 5] if n % p)}."]
        return dict(stim=f"Perhatikan pohon faktor bilangan {n} berikut.", gambar=factor_tree_svg(n, f"Pohon faktor {n}"),
                    T=Tt, F=Ff, pemb=f"{n} = {pf_str(n)}.", ind="Menganalisis faktorisasi prima")

    T["MTK.2.5"] = dict(pg=[("P", p_pohon), ("P", p_hilang), ("A", a_kpk_fp), ("A", a_fpb_fp), ("N", n_dari_fp), ("N", a_kpk_fp)],
                        st=[("P", s_fp), ("A", s_fp), ("N", s_fp)])

    # 2.6 masalah KPK FPB
    def a_pilih(rng):
        if rng.random() < .5:
            d = a_lampu(rng)
        else:
            d = a_parsel(rng)
        return d

    def p_jenis(rng):
        kasus = rng.choice([
            ("Menentukan kapan dua kegiatan berulang akan terjadi bersamaan lagi.", "KPK"),
            ("Membagi dua jenis barang ke kantong sebanyak-banyaknya dengan isi sama.", "FPB"),
            ("Menentukan jumlah paling sedikit agar dapat dibagi rata ke dua kelompok berbeda.", "KPK"),
            ("Memotong dua tali menjadi potongan sama panjang sepanjang-panjangnya.", "FPB"),
            ("Menentukan kapan dua lampu yang berkedip dengan selang waktu berbeda menyala bersama.", "KPK"),
            ("Menentukan ukuran ubin persegi terbesar untuk menutup lantai persegi panjang.", "FPB"),
            ("Menentukan tanggal dua anak piket bersama lagi jika jadwal piketnya berbeda.", "KPK"),
            ("Membentuk kelompok sebanyak-banyaknya dari murid laki-laki dan perempuan dengan susunan sama.", "FPB")])
        return dict(stim=f"Masalah: {kasus[0]}", q="Konsep yang tepat untuk menyelesaikan masalah tersebut adalah ....",
                    ans=kasus[1], dis=["KPK" if kasus[1] == "FPB" else "FPB", "Penjumlahan biasa", "Pengurutan bilangan"],
                    pemb=f"Masalah tersebut diselesaikan dengan {kasus[1]}.", ind="Mengidentifikasi penggunaan KPK atau FPB")

    def n_campur(rng):
        a, b = pair(rng, 6, 15)
        L = lcm(a, b)
        jam = rng.randint(7, 9)
        h, m = jam + L // 60, L % 60
        return dict(stim=f"Di halte, bus jurusan A datang setiap {a} menit dan bus jurusan B setiap {b} menit. Kedua bus datang bersamaan pukul {jam:02d}.00.",
                    q="Kedua bus akan datang bersamaan lagi pukul ....", ans=f"{h:02d}.{m:02d}",
                    dis=[f"{jam + (a * b) // 60:02d}.{(a * b) % 60:02d}" if a * b != L else f"{jam:02d}.{(a + b) % 60:02d}",
                         f"{jam:02d}.{(a + b) % 60:02d}", f"{jam + (2 * L) // 60:02d}.{(2 * L) % 60:02d}"],
                    extra=lambda: f"{jam:02d}.{rng.randint(10, 59):02d}",
                    pemb=f"KPK({a}, {b}) = {L} menit setelah {jam:02d}.00, yaitu {h:02d}.{m:02d}.", ind="Menalar KPK dalam satuan waktu")

    def n_ubin(rng):
        a, b, g = pair_g(rng)
        a, b = a * 10, b * 10
        g = g * 10
        return dict(stim=f"Lantai ruang kelas berukuran {a} cm × {b} cm akan ditutup ubin persegi berukuran sama dan sebesar mungkin tanpa memotong ubin.",
                    q="Panjang sisi ubin terbesar yang dapat digunakan adalah ....", ans=f"{g} cm",
                    dis=[f"{lcm(a, b)} cm", f"{g // 2} cm", f"{g * 2} cm"],
                    pemb=f"Sisi ubin = FPB({a}, {b}) = {g} cm.", ind="Menalar FPB pada masalah ubin")

    def s_masalah(rng):
        a, b = pair(rng, 4, 12)
        L = lcm(a, b)
        g = gcd(a, b)
        Tt = [f"Kedua kegiatan dilakukan bersamaan lagi setelah {L} hari.", "Masalah waktu bersamaan diselesaikan dengan KPK.",
              f"Dalam {2 * L} hari, kegiatan bersamaan terjadi 2 kali (tidak termasuk hari pertama)."]
        Ff = [f"Kedua kegiatan dilakukan bersamaan lagi setelah {g} hari.", "Masalah waktu bersamaan diselesaikan dengan FPB.",
              f"Kedua kegiatan dilakukan bersamaan lagi setelah {a + b} hari." if a + b != L else f"Kedua kegiatan dilakukan bersamaan lagi setelah {L + 1} hari."]
        return dict(stim=f"Kegiatan piket kebersihan dilakukan setiap {a} hari dan kegiatan menyiram taman setiap {b} hari. Hari ini keduanya dilakukan bersamaan.",
                    T=Tt, F=Ff, pemb=f"KPK({a}, {b}) = {L}.", ind="Menganalisis masalah sehari-hari dengan KPK/FPB")

    def s_masalah2(rng):
        a, b, g = pair_g(rng)
        Tt = [f"Paling banyak dapat dibuat {g} kantong.", "Masalah ini diselesaikan dengan FPB.",
              f"Setiap kantong berisi {a // g} permen dan {b // g} cokelat."]
        Ff = [f"Paling banyak dapat dibuat {lcm(a, b)} kantong.", "Masalah ini diselesaikan dengan KPK.",
              f"Setiap kantong berisi {b // g} permen dan {a // g} cokelat." if a != b else "Setiap kantong berisi 1 permen."]
        return dict(stim=f"Ibu mempunyai {a} permen dan {b} cokelat yang akan dimasukkan ke kantong sebanyak-banyaknya dengan isi sama.",
                    T=Tt, F=Ff, pemb=f"FPB({a}, {b}) = {g}.", ind="Menganalisis masalah sehari-hari dengan FPB")

    T["MTK.2.6"] = dict(pg=[("P", p_jenis), ("P", p_kpk), ("P", p_fpb), ("A", a_pilih), ("A", a_jadwal), ("A", a_isi), ("N", n_campur), ("N", n_ubin)],
                        st=[("P", s_masalah), ("A", s_masalah2), ("N", s_masalah), ("N", s_masalah2)])
    return T
