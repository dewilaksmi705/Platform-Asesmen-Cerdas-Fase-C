"""Bab 4 Keliling dan Bab 5 Luas Bangun Datar."""
import math
from util import *


def rect_svg(p, l, unit="cm", label=None, fill="#dbeafe"):
    return polygon_svg([(0, 0), (p, 0), (p, l), (0, l)], [f"{p} {unit}", f"{l} {unit}", "", ""],
                       label or f"Persegi panjang {p} {unit} × {l} {unit}", fill=fill)


def tri_svg(a, b, c, unit="cm"):
    # sisi a (alas), b, c -> koordinat dengan hukum kosinus
    cosA = (a * a + c * c - b * b) / (2 * a * c)
    cosA = max(-1, min(1, cosA))
    x = c * cosA
    y = c * math.sqrt(1 - cosA * cosA)
    return polygon_svg([(0, 0), (a, 0), (x, y)], [f"{a} {unit}", f"{b} {unit}", f"{c} {unit}"],
                       f"Segitiga dengan sisi {a}, {b}, dan {c} {unit}", fill="#fde68a")


def valid_tri(rng, lo=4, hi=20):
    while True:
        a, b, c = sorted(rng.sample(range(lo, hi), 3))
        if a + b > c + 1:
            return rng.sample([a, b, c], 3)


def regular_svg(n, s, unit="cm"):
    pts = [(math.cos(2 * math.pi * i / n - math.pi / 2), math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
    labels = [f"{s} {unit}"] + [""] * (n - 1)
    return polygon_svg(pts, labels, f"Segi-{n} beraturan dengan sisi {s} {unit}", fill="#e9d5ff")


NAMA_SEGI = {5: "segi lima", 6: "segi enam", 8: "segi delapan"}


def L_shape(rng):
    """Bangun L: persegi panjang besar W×H dengan potongan w×h di pojok kanan atas."""
    W = rng.randint(8, 16)
    H = rng.randint(6, 12)
    w = rng.randint(2, W - 3)
    h = rng.randint(2, H - 3)
    pts = [(0, 0), (W, 0), (W, H - h), (W - w, H - h), (W - w, H), (0, H)]
    labs = [f"{W} m", f"{H - h} m", f"{w} m", f"{h} m", f"{W - w} m", f"{H} m"]
    return W, H, w, h, pts, labs


def templates():
    T = {}

    # 4.1 konsep keliling
    def p_situasi(rng):
        kel = rng.choice(["memasang pagar di sekeliling kebun", "memasang bingkai di tepi foto", "berlari mengelilingi lapangan satu putaran",
                          "memasang lampu hias di tepi jendela", "menempel pita di pinggir papan pengumuman"])
        luas = rng.sample(["mengecat seluruh dinding kelas", "menutup lantai dengan karpet", "menanam rumput di seluruh halaman",
                           "melapisi meja dengan taplak", "menutup lantai dengan ubin"], 3)
        return dict(stim="", q="Kegiatan berikut yang berkaitan dengan keliling bangun datar adalah ....", ans=kel.capitalize(),
                    dis=[x.capitalize() for x in luas], pemb="Keliling adalah panjang garis tepi yang mengelilingi bangun; pagar, bingkai, dan pita mengikuti tepi bangun.",
                    ind="Mengidentifikasi situasi yang menggunakan keliling")

    def p_arti(rng):
        p, l = rng.randint(5, 15), rng.randint(3, 9)
        return dict(stim=f"Sebuah kebun berbentuk persegi panjang berukuran {p} m × {l} m.", gambar=rect_svg(p, l, "m"),
                    q="Keliling kebun adalah ....", ans=f"{2 * (p + l)} m", dis=[f"{p + l} m", f"{p * l} m", f"{2 * p + l} m"],
                    pemb=f"Keliling = {p} + {l} + {p} + {l} = {2 * (p + l)} m.", ind="Menghitung keliling dengan menjumlahkan sisi")

    def a_petak(rng):
        c, r = rng.randint(3, 7), rng.randint(2, 5)
        return dict(stim=f"Sebuah bangun digambar pada kertas berpetak. Panjang sisi setiap petak 1 cm.",
                    gambar=grid_svg(c, r, None, f"Bangun {c} × {r} petak"),
                    q="Keliling bangun yang diarsir adalah ....", ans=f"{2 * (c + r)} cm", dis=[f"{c * r} cm", f"{c + r} cm", f"{2 * (c + r) + 2} cm"],
                    pemb=f"Hitung sisi petak di tepi bangun: {c} + {r} + {c} + {r} = {2 * (c + r)} cm.", ind="Menentukan keliling pada kertas berpetak")

    def n_sama(rng):
        P = rng.choice([16, 20, 24, 28])
        ok = [(a, P // 2 - a) for a in range(1, P // 4 + 1)]
        a, b = rng.choice(ok)
        bad = []
        while len(bad) < 3:
            x, y = rng.randint(2, 12), rng.randint(2, 12)
            if 2 * (x + y) != P and f"{x} cm × {y} cm" not in bad:
                bad.append(f"{x} cm × {y} cm")
        return dict(stim=f"Dayu ingin membuat bingkai persegi panjang dari kawat yang panjangnya tepat {P} cm tanpa sisa.",
                    q="Ukuran bingkai yang mungkin dibuat adalah ....", ans=f"{a} cm × {b} cm" if a <= b else f"{b} cm × {a} cm", dis=bad,
                    pemb=f"Keliling harus {P} cm, sehingga panjang + lebar = {P // 2} cm. Ukuran {a} cm × {b} cm memenuhi.",
                    ind="Menalar ukuran bangun dari keliling yang diketahui")

    def n_semut(rng):
        p, l = rng.randint(6, 14), rng.randint(3, 8)
        k = rng.randint(2, 4)
        return dict(stim=f"Seekor semut berjalan mengelilingi tepi meja berbentuk persegi panjang berukuran {p} dm × {l} dm sebanyak {k} kali putaran.",
                    q="Jarak yang ditempuh semut adalah ....", ans=f"{2 * (p + l) * k} dm", dis=[f"{2 * (p + l)} dm", f"{(p + l) * k} dm", f"{p * l * k} dm"],
                    pemb=f"Satu putaran = {2 * (p + l)} dm. {k} putaran = {2 * (p + l) * k} dm.", ind="Menalar keliling pada beberapa putaran")

    def s_konsep(rng):
        p, l = rng.randint(4, 12), rng.randint(2, 8)
        Tt = ["Keliling adalah jumlah panjang semua sisi bangun.", f"Keliling persegi panjang {p} cm × {l} cm adalah {2 * (p + l)} cm.",
              "Memasang pagar di sekeliling taman berkaitan dengan keliling.", "Satuan keliling sama dengan satuan panjang, misalnya cm atau m."]
        Ff = ["Keliling adalah banyak petak yang menutupi bangun.", f"Keliling persegi panjang {p} cm × {l} cm adalah {p * l} cm.",
              "Mengecat seluruh permukaan dinding berkaitan dengan keliling.", "Satuan keliling adalah cm persegi (cm²)."]
        return dict(stim="Perhatikan pernyataan tentang keliling bangun datar.", T=Tt, F=Ff,
                    pemb="Keliling = panjang seluruh tepi bangun, bersatuan panjang.", ind="Menentukan kebenaran konsep keliling")

    T["MTK.4.1"] = dict(pg=[("P", p_situasi), ("P", p_arti), ("A", a_petak), ("A", p_arti), ("N", n_sama), ("N", n_semut)],
                        st=[("P", s_konsep), ("A", s_konsep), ("N", s_konsep)])

    # 4.2 keliling segitiga
    def p_tri(rng):
        a, b, c = valid_tri(rng)
        return dict(stim="Perhatikan segitiga berikut.", gambar=tri_svg(a, b, c), q="Keliling segitiga tersebut adalah ....",
                    ans=f"{a + b + c} cm", dis=[f"{a + b} cm", f"{a * b // 2} cm" if a * b // 2 != a + b + c else f"{a + b + c + 2} cm", f"{a + b + c + max(a, b, c)} cm"],
                    pemb=f"Keliling = {a} + {b} + {c} = {a + b + c} cm.", ind="Menghitung keliling segitiga dari gambar")

    def p_samasisi(rng):
        s = rng.randint(5, 30)
        return dict(stim="", q=f"Keliling segitiga sama sisi dengan panjang sisi {s} cm adalah ....", ans=f"{3 * s} cm", dis=[f"{2 * s} cm", f"{s * s} cm", f"{4 * s} cm"],
                    pemb=f"Ketiga sisi sama panjang: 3 × {s} = {3 * s} cm.", ind="Menghitung keliling segitiga sama sisi")

    def a_taman(rng):
        a, b, c = valid_tri(rng, 8, 30)
        harga = rng.choice([5000, 8000, 10000, 12000])
        K = a + b + c
        return dict(stim=f"Taman bunga berbentuk segitiga dengan panjang sisi {a} m, {b} m, dan {c} m akan dipagari. Biaya pemasangan pagar {rp(harga)} per meter.",
                    q="Biaya seluruh pemasangan pagar adalah ....", ans=rp(K * harga), dis=[rp((a + b) * harga), rp(K * harga // 2), rp((K + c) * harga)],
                    pemb=f"Keliling = {K} m. Biaya = {K} × {rp(harga)} = {rp(K * harga)}.", ind="Menerapkan keliling segitiga dalam masalah biaya")

    def n_sisi(rng):
        a, b, c = valid_tri(rng)
        K = a + b + c
        return dict(stim=f"Keliling sebuah segitiga adalah {K} cm. Dua sisinya berukuran {a} cm dan {b} cm.",
                    q="Panjang sisi ketiga adalah ....", ans=f"{c} cm", dis=[f"{K - a} cm", f"{a + b} cm", f"{c + 2} cm"],
                    pemb=f"Sisi ketiga = {K} − {a} − {b} = {c} cm.", ind="Menalar panjang sisi dari keliling segitiga")

    def n_samakaki(rng):
        s, alas = rng.randint(6, 20), rng.randint(4, 15)
        if alas >= 2 * s:
            return n_samakaki(rng)
        K = 2 * s + alas
        return dict(stim=f"Sebuah segitiga sama kaki memiliki keliling {K} cm dan panjang alas {alas} cm.",
                    q="Panjang setiap kaki segitiga adalah ....", ans=f"{s} cm", dis=[f"{K - alas} cm", f"{K // 3} cm" if K // 3 != s else f"{s + 1} cm", f"{(K + alas) // 2} cm"],
                    pemb=f"Dua kaki = {K} − {alas} = {2 * s} cm, satu kaki = {s} cm.", ind="Menalar sisi segitiga sama kaki dari keliling")

    def s_tri(rng):
        a, b, c = valid_tri(rng)
        K = a + b + c
        Tt = [f"Keliling segitiga adalah {K} cm.", f"Jika setiap sisi diperpanjang 1 cm, kelilingnya menjadi {K + 3} cm.",
              f"Keliling segitiga lebih dari dua kali sisi terpanjangnya."]
        Ff = [f"Keliling segitiga adalah {a + b} cm.", f"Jika setiap sisi diperpanjang 1 cm, kelilingnya menjadi {K + 1} cm.",
              f"Keliling segitiga adalah {a * b // 2 if a * b // 2 != K else K + 1} cm."]
        return dict(stim="Perhatikan segitiga berikut.", gambar=tri_svg(a, b, c), T=Tt, F=Ff,
                    pemb=f"Keliling = {a} + {b} + {c} = {K} cm.", ind="Menganalisis keliling segitiga")

    T["MTK.4.2"] = dict(pg=[("P", p_tri), ("P", p_samasisi), ("A", a_taman), ("A", p_tri), ("N", n_sisi), ("N", n_samakaki)],
                        st=[("P", s_tri), ("A", s_tri), ("N", s_tri)])

    # 4.3 segi empat
    def p_persegi(rng):
        s = rng.randint(4, 25)
        return dict(stim="", gambar=polygon_svg([(0, 0), (1, 0), (1, 1), (0, 1)], [f"{s} cm", "", "", ""], f"Persegi sisi {s} cm", fill="#bbf7d0"),
                    q="Keliling persegi pada gambar adalah ....", ans=f"{4 * s} cm", dis=[f"{2 * s} cm", f"{s * s} cm", f"{3 * s} cm"],
                    pemb=f"Keliling persegi = 4 × {s} = {4 * s} cm.", ind="Menghitung keliling persegi")

    def p_pp(rng):
        p, l = rng.randint(8, 25), rng.randint(3, 7)
        return dict(stim="", gambar=rect_svg(p, l), q="Keliling persegi panjang pada gambar adalah ....", ans=f"{2 * (p + l)} cm",
                    dis=[f"{p + l} cm", f"{p * l} cm", f"{2 * p + l} cm"], pemb=f"K = 2 × ({p} + {l}) = {2 * (p + l)} cm.",
                    ind="Menghitung keliling persegi panjang")

    def p_trapesium(rng):
        a, b = rng.randint(10, 20), rng.randint(5, 9)
        c, d = rng.randint(5, 9), rng.randint(5, 9)
        off = (a - b) / 2
        return dict(stim="Perhatikan trapesium berikut.", gambar=polygon_svg([(0, 0), (a, 0), (a - off, 5), (off, 5)], [f"{a} cm", f"{c} cm", f"{b} cm", f"{d} cm"], "Trapesium", fill="#fecaca"),
                    q="Keliling trapesium tersebut adalah ....", ans=f"{a + b + c + d} cm", dis=[f"{a + b} cm", f"{a + b + c} cm", f"{2 * (a + c)} cm"],
                    pemb=f"K = {a} + {c} + {b} + {d} = {a + b + c + d} cm.", ind="Menghitung keliling segi empat sembarang")

    def a_lapangan(rng):
        p, l = rng.randint(20, 60), rng.randint(10, 30)
        k = rng.randint(2, 5)
        return dict(stim=f"Lapangan sekolah berbentuk persegi panjang berukuran {p} m × {l} m. Saat pemanasan, murid berlari mengelilingi lapangan {k} kali.",
                    q="Jarak lari murid adalah ....", ans=f"{2 * (p + l) * k} m", dis=[f"{2 * (p + l)} m", f"{(p + l) * k} m", f"{p * l} m"],
                    pemb=f"Satu putaran {2 * (p + l)} m; {k} putaran = {2 * (p + l) * k} m.", ind="Menerapkan keliling persegi panjang")

    def n_lebar(rng):
        p, l = rng.randint(10, 30), rng.randint(4, 9)
        K = 2 * (p + l)
        return dict(stim=f"Keliling sebuah bingkai foto berbentuk persegi panjang adalah {K} cm. Panjang bingkai {p} cm.",
                    q="Lebar bingkai adalah ....", ans=f"{l} cm", dis=[f"{K - p} cm", f"{K // 2} cm", f"{K - 2 * p} cm"],
                    pemb=f"p + l = {K} : 2 = {K // 2}, jadi l = {K // 2} − {p} = {l} cm.", ind="Menalar lebar dari keliling persegi panjang")

    def n_persegi_dari(rng):
        s = rng.randint(5, 20)
        return dict(stim=f"Seutas kawat sepanjang {4 * s} cm dibentuk menjadi sebuah persegi tanpa sisa.",
                    q="Panjang sisi persegi tersebut adalah ....", ans=f"{s} cm", dis=[f"{2 * s} cm", f"{4 * s} cm", f"{s + 4} cm"],
                    pemb=f"Sisi = {4 * s} : 4 = {s} cm.", ind="Menalar sisi persegi dari keliling")

    def s_segiempat(rng):
        s = rng.randint(5, 15)
        p, l = 2 * s - 2, 2
        Tt = [f"Keliling persegi bersisi {s} cm adalah {4 * s} cm.", f"Persegi panjang {p} cm × {l} cm memiliki keliling yang sama dengan persegi bersisi {s} cm.",
              f"Keliling persegi panjang {p} cm × {l} cm adalah {2 * (p + l)} cm."]
        Ff = [f"Keliling persegi bersisi {s} cm adalah {s * s} cm.", f"Keliling persegi panjang {p} cm × {l} cm adalah {p * l} cm.",
              f"Keliling persegi bersisi {s} cm lebih besar daripada keliling persegi panjang {p} cm × {l} cm."]
        return dict(stim=f"Terdapat sebuah persegi bersisi {s} cm dan sebuah persegi panjang berukuran {p} cm × {l} cm.", T=Tt, F=Ff,
                    pemb=f"K persegi = {4 * s} cm; K persegi panjang = 2 × ({p} + {l}) = {2 * (p + l)} cm.", ind="Membandingkan keliling segi empat")

    T["MTK.4.3"] = dict(pg=[("P", p_persegi), ("P", p_pp), ("P", p_trapesium), ("A", a_lapangan), ("A", p_trapesium), ("N", n_lebar), ("N", n_persegi_dari)],
                        st=[("P", s_segiempat), ("A", s_segiempat), ("N", s_segiempat)])

    # 4.4 segi banyak
    def p_reg(rng):
        n = rng.choice([5, 6, 8])
        s = rng.randint(3, 15)
        return dict(stim=f"Gambar berikut adalah {NAMA_SEGI[n]} beraturan (semua sisinya sama panjang).", gambar=regular_svg(n, s),
                    q="Keliling bangun tersebut adalah ....", ans=f"{n * s} cm", dis=[f"{(n - 1) * s} cm", f"{4 * s} cm" if n != 4 else f"{5 * s} cm", f"{n + s} cm"],
                    pemb=f"Keliling = {n} × {s} = {n * s} cm.", ind="Menghitung keliling segi banyak beraturan")

    def p_tak(rng):
        n = rng.choice([5, 6])
        sides = [rng.randint(3, 12) for _ in range(n)]
        pts = [(math.cos(2 * math.pi * i / n) * (1 + 0.15 * (i % 2)), math.sin(2 * math.pi * i / n)) for i in range(n)]
        return dict(stim=f"Perhatikan bangun {NAMA_SEGI[n]} berikut.", gambar=polygon_svg(pts, [f"{x} cm" for x in sides], f"{NAMA_SEGI[n]} tidak beraturan", fill="#fbcfe8"),
                    q="Keliling bangun tersebut adalah ....", ans=f"{sum(sides)} cm", dis=[f"{sum(sides) - sides[0]} cm", f"{max(sides) * n} cm", f"{sum(sides) + sides[1]} cm"],
                    pemb=f"Keliling = {' + '.join(map(str, sides))} = {sum(sides)} cm.", ind="Menghitung keliling segi banyak tidak beraturan")

    def a_meja(rng):
        n = rng.choice([6, 8])
        s = rng.randint(30, 80)
        return dict(stim=f"Permukaan meja berbentuk {NAMA_SEGI[n]} beraturan dengan panjang sisi {s} cm. Tepi meja akan dilapisi lis kayu.",
                    q="Panjang lis kayu yang diperlukan adalah ....", ans=f"{n * s} cm", dis=[f"{(n - 2) * s} cm", f"{4 * s} cm", f"{n * s + s} cm"],
                    pemb=f"Panjang lis = keliling = {n} × {s} = {n * s} cm.", ind="Menerapkan keliling segi banyak")

    def n_sisi_reg(rng):
        n = rng.choice([5, 6, 8])
        s = rng.randint(4, 20)
        return dict(stim=f"Sebuah {NAMA_SEGI[n]} beraturan memiliki keliling {n * s} cm.", q="Panjang setiap sisinya adalah ....",
                    ans=f"{s} cm", dis=[f"{n * s // 4} cm" if n * s // 4 != s else f"{s + 2} cm", f"{s + n} cm", f"{n * s - n} cm"],
                    pemb=f"Sisi = {n * s} : {n} = {s} cm.", ind="Menalar sisi segi banyak dari keliling")

    def n_banding(rng):
        s5, s6 = rng.randint(6, 15), rng.randint(5, 12)
        k5, k6 = 5 * s5, 6 * s6
        if k5 == k6:
            return n_banding(rng)
        big = "segi lima" if k5 > k6 else "segi enam"
        return dict(stim=f"Bangun A adalah segi lima beraturan bersisi {s5} cm. Bangun B adalah segi enam beraturan bersisi {s6} cm.",
                    q="Pernyataan yang tepat adalah ....", ans=f"Keliling {big} lebih panjang {abs(k5 - k6)} cm",
                    dis=[f"Keliling {'segi enam' if big == 'segi lima' else 'segi lima'} lebih panjang {abs(k5 - k6)} cm", "Keliling kedua bangun sama", f"Keliling {big} lebih panjang {abs(s5 - s6)} cm"],
                    pemb=f"K segi lima = {k5} cm; K segi enam = {k6} cm.", ind="Menalar perbandingan keliling segi banyak")

    def s_reg(rng):
        n = rng.choice([5, 6, 8])
        s = rng.randint(3, 12)
        Tt = [f"Keliling bangun adalah {n * s} cm.", f"Bangun tersebut memiliki {n} sisi.", f"Jika sisinya menjadi {2 * s} cm, kelilingnya menjadi {2 * n * s} cm."]
        Ff = [f"Keliling bangun adalah {(n - 1) * s} cm.", f"Bangun tersebut memiliki {n - 1} sisi.", f"Jika sisinya menjadi {2 * s} cm, kelilingnya menjadi {n * s + 2} cm."]
        return dict(stim=f"Perhatikan {NAMA_SEGI[n]} beraturan berikut.", gambar=regular_svg(n, s), T=Tt, F=Ff,
                    pemb=f"Keliling = {n} × {s} = {n * s} cm.", ind="Menganalisis keliling segi banyak")

    T["MTK.4.4"] = dict(pg=[("P", p_reg), ("P", p_tak), ("A", a_meja), ("A", p_tak), ("N", n_sisi_reg), ("N", n_banding)],
                        st=[("P", s_reg), ("A", s_reg), ("N", s_reg)])

    # 4.5 keliling gabungan
    def p_L(rng):
        W, H, w, h, pts, labs = L_shape(rng)
        K = 2 * (W + H)
        return dict(stim="Gambar berikut adalah denah halaman rumah.", gambar=polygon_svg(pts, labs, "Denah halaman berbentuk L", fill="#d9f99d"),
                    q="Keliling halaman tersebut adalah ....", ans=f"{K} m", dis=[f"{K - 2 * min(w, h)} m", f"{W * H - w * h} m", f"{W + H + w + h} m"],
                    pemb=f"Jumlahkan semua sisi: {' + '.join(l.split()[0] for l in labs)} = {K} m.", ind="Menghitung keliling bangun gabungan pada denah")

    def a_pagar(rng):
        W, H, w, h, pts, labs = L_shape(rng)
        K = 2 * (W + H)
        pintu = rng.randint(1, 3)
        return dict(stim=f"Kebun berbentuk seperti denah berikut akan dipagari kawat, kecuali bagian pintu selebar {pintu} m.",
                    gambar=polygon_svg(pts, labs, "Denah kebun", fill="#d9f99d"), q="Panjang kawat yang diperlukan adalah ....",
                    ans=f"{K - pintu} m", dis=[f"{K} m", f"{K + pintu} m", f"{K - pintu - w} m"],
                    pemb=f"Keliling = {K} m; dikurangi pintu {pintu} m = {K - pintu} m.", ind="Menerapkan keliling gabungan dalam konteks")

    def n_dua_persegi(rng):
        s = rng.randint(3, 10)
        k = rng.choice([2, 3])
        return dict(stim=f"{k} buah ubin persegi bersisi {s} cm disusun berjajar membentuk persegi panjang.",
                    q="Keliling bangun baru yang terbentuk adalah ....", ans=f"{2 * (k * s + s)} cm", dis=[f"{4 * s * k} cm", f"{4 * s} cm", f"{2 * (k * s + s) + 2 * s} cm"],
                    pemb=f"Bangun baru berukuran {k * s} cm × {s} cm. K = 2 × ({k * s} + {s}) = {2 * (k * s + s)} cm. Sisi yang berimpit tidak dihitung.",
                    ind="Menalar keliling gabungan dengan sisi berimpit")

    def n_tangga(rng):
        W, H = rng.randint(6, 12), rng.randint(5, 10)
        steps = rng.randint(2, 4)
        return dict(stim=f"Denah berbentuk tangga (lihat gambar) memiliki alas {W} m dan tinggi {H} m. Sisi miring tangga terdiri dari {steps} anak tangga.",
                    gambar=polygon_svg(stair_pts(W, H, steps), [f"{W} m"] + [""] * (2 * steps) + [f"{H} m"], "Denah bentuk tangga", fill="#fed7aa"),
                    q="Keliling denah tersebut adalah ....", ans=f"{2 * (W + H)} m", dis=[f"{W + H} m", f"{W * H} m", f"{2 * (W + H) + steps} m"],
                    pemb="Semua bagian datar anak tangga jika dijumlahkan = alas, dan semua bagian tegak = tinggi. Jadi K = 2 × (alas + tinggi).",
                    ind="Menalar keliling bangun bentuk tangga")

    def s_L(rng):
        W, H, w, h, pts, labs = L_shape(rng)
        K = 2 * (W + H)
        Tt = [f"Keliling denah adalah {K} m.", f"Keliling denah sama dengan keliling persegi panjang {W} m × {H} m.", f"Denah memiliki 6 sisi."]
        Ff = [f"Keliling denah adalah {K - w - h} m.", f"Keliling denah lebih kecil daripada keliling persegi panjang {W} m × {H} m.", f"Denah memiliki 4 sisi."]
        return dict(stim="Perhatikan denah taman berikut.", gambar=polygon_svg(pts, labs, "Denah taman bentuk L", fill="#d9f99d"), T=Tt, F=Ff,
                    pemb=f"Jumlah semua sisi = {K} m.", ind="Menganalisis keliling bangun gabungan")

    T["MTK.4.5"] = dict(pg=[("P", p_L), ("A", a_pagar), ("A", p_L), ("N", n_dua_persegi), ("N", n_tangga)],
                        st=[("P", s_L), ("A", s_L), ("N", s_L)])

    # 5.1 konsep luas petak
    def p_hitung_petak(rng):
        c, r = rng.randint(4, 9), rng.randint(3, 6)
        cells = {(x, y) for x in range(c) for y in range(r) if rng.random() < .6}
        if len(cells) < 4:
            return p_hitung_petak(rng)
        n = len(cells)
        return dict(stim="Perhatikan bangun yang diarsir pada kertas berpetak berikut. Setiap petak berukuran 1 cm × 1 cm.",
                    gambar=grid_svg(c, r, cells, f"Petak diarsir {n}"), q="Luas daerah yang diarsir adalah ....",
                    ans=f"{n} cm²", dis=[f"{c * r} cm²", f"{n + 2} cm²", f"{n - 1} cm²"],
                    pemb=f"Hitung petak yang diarsir: {n} petak, jadi luasnya {n} cm².", ind="Menentukan luas dengan menghitung petak satuan")

    def p_satuan(rng):
        obj = rng.choice([("lantai kelas", "m²"), ("buku tulis", "cm²"), ("lapangan sepak bola", "m²"), ("layar ponsel", "cm²"), ("sawah", "m²")])
        wrong = {"m²": ["m", "km", "cm"], "cm²": ["cm", "m", "km"]}[obj[1]]
        return dict(stim="", q=f"Satuan yang paling tepat untuk menyatakan luas {obj[0]} adalah ....", ans=obj[1], dis=wrong,
                    pemb=f"Luas dinyatakan dalam satuan persegi; untuk {obj[0]} cocok menggunakan {obj[1]}.", ind="Menentukan satuan luas yang sesuai")

    def a_setengah(rng):
        c, r = rng.randint(4, 7), rng.randint(3, 5)
        full = c * r - r
        half = 2 * r
        total = full + half / 2
        return dict(stim=f"Bangun berbentuk trapesium siku-siku digambar pada kertas berpetak 1 cm. Bangun itu menutupi {full} petak utuh dan {half} setengah petak.",
                    q="Luas bangun tersebut adalah ....", ans=f"{int(total) if total == int(total) else str(total).replace('.', ',')} cm²",
                    dis=[f"{full + half} cm²", f"{full} cm²", f"{half} cm²"],
                    pemb=f"Luas = {full} + {half} × ½ = {total:g} cm².".replace(".", ","), ind="Menentukan luas dengan petak utuh dan setengah petak")

    def n_banding_petak(rng):
        a = (rng.randint(3, 6), rng.randint(2, 5))
        b = (rng.randint(2, 7), rng.randint(2, 5))
        if a[0] * a[1] == b[0] * b[1]:
            return n_banding_petak(rng)
        big = "A" if a[0] * a[1] > b[0] * b[1] else "B"
        return dict(stim=f"Bangun A menutupi {a[0]} × {a[1]} petak dan bangun B menutupi {b[0]} × {b[1]} petak pada kertas berpetak yang sama.",
                    q="Pernyataan yang tepat adalah ....", ans=f"Bangun {big} lebih luas {abs(a[0] * a[1] - b[0] * b[1])} petak",
                    dis=[f"Bangun {'B' if big == 'A' else 'A'} lebih luas {abs(a[0] * a[1] - b[0] * b[1])} petak", "Kedua bangun sama luas", f"Bangun {big} lebih luas {abs(a[0] + a[1] - b[0] - b[1]) or 1} petak"],
                    pemb=f"Luas A = {a[0] * a[1]} petak, luas B = {b[0] * b[1]} petak.", ind="Menalar perbandingan luas dengan petak satuan")

    def s_petak(rng):
        c, r = rng.randint(3, 7), rng.randint(2, 5)
        Tt = [f"Luas bangun adalah {c * r} cm².", f"Bangun tersusun atas {r} baris yang masing-masing berisi {c} petak.", "Luas dinyatakan dalam satuan persegi."]
        Ff = [f"Luas bangun adalah {2 * (c + r)} cm².", f"Luas bangun adalah {c + r} cm².", "Luas dinyatakan dalam satuan cm."]
        return dict(stim="Bangun berikut digambar pada kertas berpetak dengan setiap petak 1 cm × 1 cm.", gambar=grid_svg(c, r, None, f"Bangun {c}×{r} petak"),
                    T=Tt, F=Ff, pemb=f"Luas = {r} × {c} = {c * r} petak = {c * r} cm².", ind="Menganalisis konsep luas pada petak satuan")

    T["MTK.5.1"] = dict(pg=[("P", p_hitung_petak), ("P", p_satuan), ("A", a_setengah), ("A", p_hitung_petak), ("N", n_banding_petak)],
                        st=[("P", s_petak), ("A", s_petak), ("N", s_petak)])

    # 5.2 luas bangun
    def p_luas_pp(rng):
        p, l = rng.randint(6, 25), rng.randint(3, 12)
        return dict(stim="", gambar=rect_svg(p, l), q="Luas persegi panjang pada gambar adalah ....", ans=f"{p * l} cm²",
                    dis=[f"{2 * (p + l)} cm²", f"{p + l} cm²", f"{p * l // 2} cm²"], pemb=f"L = p × l = {p} × {l} = {p * l} cm².",
                    ind="Menghitung luas persegi panjang")

    def p_luas_persegi(rng):
        s = rng.randint(4, 20)
        return dict(stim="", q=f"Luas persegi dengan panjang sisi {s} cm adalah ....", ans=f"{s * s} cm²", dis=[f"{4 * s} cm²", f"{2 * s} cm²", f"{s * s + s} cm²"],
                    pemb=f"L = s × s = {s} × {s} = {s * s} cm².", ind="Menghitung luas persegi")

    def p_luas_seg(rng):
        a, t = rng.randint(4, 20) * 2 // 2, rng.randint(4, 16)
        if (a * t) % 2:
            a += 1
        off = rng.uniform(0.2, 0.8) * a
        return dict(stim="Perhatikan segitiga berikut.", gambar=polygon_svg([(0, 0), (a, 0), (off, t)], [f"alas {a} cm", "", ""], "Segitiga",
                                                                             fill="#fde68a", inner_labels=[(off + a * 0.12, t / 2, f"t = {t} cm")], dashed=[((off, 0), (off, t))]),
                    q="Luas segitiga tersebut adalah ....", ans=f"{a * t // 2} cm²", dis=[f"{a * t} cm²", f"{a + t} cm²", f"{a * t // 2 + a} cm²"],
                    pemb=f"L = ½ × alas × tinggi = ½ × {a} × {t} = {a * t // 2} cm².", ind="Menghitung luas segitiga")

    def a_ubin(rng):
        p, l = rng.randint(4, 9), rng.randint(3, 7)
        u = rng.choice([20, 25, 50])
        n = (p * 100 // u) * (l * 100 // u)
        return dict(stim=f"Lantai kamar berukuran {p} m × {l} m akan dipasangi ubin persegi berukuran {u} cm × {u} cm.",
                    q="Banyak ubin yang diperlukan adalah ....", ans=f"{fmt(n)} buah", dis=[f"{fmt(p * l)} buah", f"{fmt(2 * (p + l) * 100 // u)} buah", f"{fmt(n // 2)} buah"],
                    pemb=f"Panjang: {p * 100}:{u} = {p * 100 // u} ubin; lebar: {l * 100}:{u} = {l * 100 // u} ubin. Total {p * 100 // u} × {l * 100 // u} = {fmt(n)} ubin.",
                    ind="Menerapkan luas pada masalah pemasangan ubin")

    def a_biaya(rng):
        p, l = rng.randint(5, 15), rng.randint(4, 10)
        h = rng.choice([25000, 30000, 40000, 50000])
        return dict(stim=f"Sebidang tanah berbentuk persegi panjang berukuran {p} m × {l} m akan ditanami rumput. Harga rumput {rp(h)} per m².",
                    q="Biaya membeli rumput untuk seluruh tanah adalah ....", ans=rp(p * l * h), dis=[rp(2 * (p + l) * h), rp((p + l) * h), rp(p * l * h // 2)],
                    pemb=f"Luas = {p * l} m². Biaya = {p * l} × {rp(h)} = {rp(p * l * h)}.", ind="Menerapkan luas dalam masalah biaya")

    def n_sisi_dari_luas(rng):
        p, l = rng.randint(6, 20), rng.randint(3, 12)
        return dict(stim=f"Luas sebuah papan tulis berbentuk persegi panjang adalah {p * l} dm². Panjangnya {p} dm.",
                    q="Lebar papan tulis adalah ....", ans=f"{l} dm", dis=[f"{p * l - p} dm", f"{(p * l) // 2} dm", f"{l + 2} dm"],
                    pemb=f"l = L : p = {p * l} : {p} = {l} dm.", ind="Menalar ukuran dari luas")

    def n_persegi_luas(rng):
        s = rng.randint(5, 15)
        return dict(stim=f"Sebuah taman berbentuk persegi memiliki luas {s * s} m².", q="Keliling taman tersebut adalah ....",
                    ans=f"{4 * s} m", dis=[f"{s} m", f"{s * s // 2} m", f"{2 * s} m"],
                    pemb=f"Sisi = {s} m karena {s} × {s} = {s * s}. Keliling = 4 × {s} = {4 * s} m.", ind="Menalar keliling dari luas persegi")

    def s_luas(rng):
        p, l = rng.randint(5, 15), rng.randint(3, 9)
        Tt = [f"Luas persegi panjang adalah {p * l} cm².", f"Jika panjangnya dijadikan 2 kali lipat, luasnya menjadi {2 * p * l} cm².",
              f"Luas segitiga yang dibentuk oleh diagonal persegi panjang adalah {p * l / 2:g} cm²".replace(".", ",") + "."]
        Ff = [f"Luas persegi panjang adalah {2 * (p + l)} cm².", f"Jika panjangnya dijadikan 2 kali lipat, luasnya menjadi {4 * p * l} cm².",
              f"Luas segitiga yang dibentuk oleh diagonal persegi panjang adalah {p * l} cm²."]
        return dict(stim="Perhatikan persegi panjang berikut.", gambar=rect_svg(p, l), T=Tt, F=Ff,
                    pemb=f"L = {p} × {l} = {p * l} cm². Diagonal membagi persegi panjang menjadi dua segitiga sama luas.",
                    ind="Menganalisis luas persegi panjang dan segitiga")

    T["MTK.5.2"] = dict(pg=[("P", p_luas_pp), ("P", p_luas_persegi), ("P", p_luas_seg), ("A", a_ubin), ("A", a_biaya), ("N", n_sisi_dari_luas), ("N", n_persegi_luas)],
                        st=[("P", s_luas), ("A", s_luas), ("N", s_luas)])

    # 5.3 luas gabungan
    def p_luasL(rng):
        W, H, w, h, pts, labs = L_shape(rng)
        Lu = W * H - w * h
        return dict(stim="Gambar berikut adalah denah lantai sebuah ruangan.", gambar=polygon_svg(pts, labs, "Denah bentuk L", fill="#d9f99d"),
                    q="Luas lantai ruangan tersebut adalah ....", ans=f"{Lu} m²", dis=[f"{W * H} m²", f"{2 * (W + H)} m²", f"{W * H + w * h} m²"],
                    pemb=f"Luas = {W} × {H} − {w} × {h} = {W * H} − {w * h} = {Lu} m².", ind="Menghitung luas bangun gabungan")

    def a_rumah(rng):
        p, l = rng.randint(6, 12), rng.randint(4, 8)
        t = rng.randint(3, 6)
        Lu = p * l + p * t // 2 if (p * t) % 2 == 0 else None
        if Lu is None:
            return a_rumah(rng)
        pts = [(0, 0), (p, 0), (p, l), (p / 2, l + t), (0, l)]
        return dict(stim=f"Dinding depan rumah berbentuk gabungan persegi panjang ({p} m × {l} m) dan segitiga (alas {p} m, tinggi {t} m) seperti gambar.",
                    gambar=polygon_svg(pts, [f"{p} m", f"{l} m", "", "", ""], "Dinding rumah", fill="#fecaca"),
                    q="Luas dinding tersebut adalah ....", ans=f"{Lu} m²", dis=[f"{p * l + p * t} m²", f"{p * l} m²", f"{p * (l + t)} m²"],
                    pemb=f"L = {p} × {l} + ½ × {p} × {t} = {p * l} + {p * t // 2} = {Lu} m².", ind="Menerapkan luas gabungan dalam konteks")

    def n_jalan(rng):
        p, l = rng.randint(10, 20), rng.randint(8, 15)
        j = rng.choice([1, 2])
        Lu = p * l - (p - 2 * j) * (l - 2 * j)
        return dict(stim=f"Kolam berukuran {p - 2 * j} m × {l - 2 * j} m dikelilingi jalan setapak selebar {j} m, sehingga ukuran keseluruhan menjadi {p} m × {l} m.",
                    q="Luas jalan setapak adalah ....", ans=f"{Lu} m²", dis=[f"{p * l} m²", f"{(p - 2 * j) * (l - 2 * j)} m²", f"{2 * (p + l) * j} m²"],
                    pemb=f"Luas jalan = {p} × {l} − {p - 2 * j} × {l - 2 * j} = {Lu} m².", ind="Menalar luas daerah di antara dua bangun")

    def s_gab(rng):
        W, H, w, h, pts, labs = L_shape(rng)
        Lu = W * H - w * h
        Tt = [f"Luas denah adalah {Lu} m².", f"Denah dapat dipotong menjadi dua persegi panjang untuk menghitung luasnya.",
              f"Luas denah sama dengan {W} × {H} dikurangi {w} × {h}."]
        Ff = [f"Luas denah adalah {W * H} m².", f"Luas denah sama dengan {W} × {H} ditambah {w} × {h}.", f"Luas denah adalah {2 * (W + H)} m²."]
        return dict(stim="Perhatikan denah berikut.", gambar=polygon_svg(pts, labs, "Denah bentuk L", fill="#d9f99d"), T=Tt, F=Ff,
                    pemb=f"Luas = {W * H} − {w * h} = {Lu} m².", ind="Menganalisis cara menghitung luas gabungan")

    T["MTK.5.3"] = dict(pg=[("P", p_luasL), ("A", a_rumah), ("A", p_luasL), ("N", n_jalan), ("N", a_rumah)],
                        st=[("P", s_gab), ("A", s_gab), ("N", s_gab)])

    # 5.4 hubungan keliling-luas
    def p_beda(rng):
        p, l = rng.randint(5, 12), rng.randint(2, 6)
        return dict(stim=f"Sebuah persegi panjang berukuran {p} cm × {l} cm.", gambar=rect_svg(p, l),
                    q="Pernyataan yang benar tentang bangun tersebut adalah ....", ans=f"Kelilingnya {2 * (p + l)} cm dan luasnya {p * l} cm²",
                    dis=[f"Kelilingnya {p * l} cm dan luasnya {2 * (p + l)} cm²", f"Kelilingnya {p + l} cm dan luasnya {p * l} cm²", f"Kelilingnya {2 * (p + l)} cm dan luasnya {2 * p * l} cm²"],
                    pemb=f"K = 2 × ({p} + {l}) = {2 * (p + l)} cm; L = {p} × {l} = {p * l} cm².", ind="Membedakan keliling dan luas")

    def a_kawat(rng):
        K = rng.choice([20, 24, 28, 32])
        opts = [(a, K // 2 - a) for a in range(1, K // 4 + 1)]
        best = max(opts, key=lambda x: x[0] * x[1])
        others = rng.sample([o for o in opts if o != best], 3)
        return dict(stim=f"Kawat sepanjang {K} cm akan dibentuk menjadi persegi panjang (persegi juga boleh) dengan ukuran bilangan bulat.",
                    q="Ukuran yang menghasilkan luas terbesar adalah ....", ans=f"{best[0]} cm × {best[1]} cm", dis=[f"{a} cm × {b} cm" for a, b in others],
                    pemb=f"Untuk keliling tetap, luas terbesar diperoleh saat panjang dan lebar paling mendekati sama: {best[0]} × {best[1]} = {best[0] * best[1]} cm².",
                    ind="Menerapkan hubungan keliling tetap dan luas")

    def n_luas_tetap(rng):
        Lu = rng.choice([12, 16, 18, 24, 36])
        opts = [(a, Lu // a) for a in range(1, int(Lu ** .5) + 1) if Lu % a == 0]
        a, b = min(opts, key=lambda x: 2 * (x[0] + x[1]))
        return dict(stim=f"Beberapa persegi panjang memiliki luas sama, yaitu {Lu} cm², dengan ukuran sisi bilangan bulat.",
                    tabel={"header": ["Panjang (cm)", "Lebar (cm)", "Luas (cm²)"], "rows": [[str(y), str(x), str(Lu)] for x, y in opts]},
                    q="Persegi panjang dengan keliling terkecil adalah yang berukuran ....", ans=f"{b} cm × {a} cm",
                    dis=[f"{y} cm × {x} cm" for x, y in opts if (x, y) != (a, b)] + [f"{Lu} cm × 2 cm"],
                    pemb=f"Hitung keliling masing-masing; keliling terkecil saat sisi paling mendekati sama: {b} × {a} (K = {2 * (a + b)} cm).",
                    ind="Menalar hubungan luas tetap dan keliling")

    def n_dua_kali(rng):
        s = rng.randint(3, 9)
        return dict(stim=f"Panjang sisi sebuah persegi {s} cm. Kemudian panjang sisinya dijadikan 2 kali semula.",
                    q="Pernyataan yang tepat adalah ....", ans="Keliling menjadi 2 kali semula dan luas menjadi 4 kali semula",
                    dis=["Keliling dan luas sama-sama menjadi 2 kali semula", "Keliling menjadi 4 kali semula dan luas menjadi 2 kali semula", "Keliling dan luas sama-sama menjadi 4 kali semula"],
                    pemb=f"Semula K = {4 * s}, L = {s * s}. Setelah sisi {2 * s}: K = {8 * s} (2×), L = {4 * s * s} (4×).",
                    ind="Menalar perubahan keliling dan luas")

    def s_hub(rng):
        p1, l1 = rng.randint(7, 18), rng.randint(2, 5)
        s = (p1 + l1) // 2
        if (p1 + l1) % 2:
            p1 += 1
            s = (p1 + l1) // 2
        Tt = [f"Kedua bangun memiliki keliling yang sama, yaitu {2 * (p1 + l1)} cm.", f"Luas persegi ({s * s} cm²) lebih besar daripada luas persegi panjang ({p1 * l1} cm²).",
              "Bangun dengan keliling sama belum tentu memiliki luas sama."]
        Ff = [f"Kedua bangun memiliki luas yang sama.", f"Keliling persegi lebih besar daripada keliling persegi panjang.",
              "Bangun dengan keliling sama pasti memiliki luas sama."]
        return dict(stim=f"Bangun A adalah persegi panjang {p1} cm × {l1} cm. Bangun B adalah persegi bersisi {s} cm.", T=Tt, F=Ff,
                    pemb=f"K A = {2 * (p1 + l1)}, K B = {4 * s}; L A = {p1 * l1}, L B = {s * s}.", ind="Menganalisis hubungan keliling dan luas")

    T["MTK.5.4"] = dict(pg=[("P", p_beda), ("A", a_kawat), ("A", p_beda), ("N", n_luas_tetap), ("N", n_dua_kali)],
                        st=[("P", s_hub), ("A", s_hub), ("N", s_hub)])
    return T


def stair_pts(W, H, steps):
    pts = [(0, 0), (W, 0)]
    dx, dy = W / steps, H / steps
    x, y = W, 0
    for i in range(steps):
        y += dy
        pts.append((x, y))
        x -= dx
        pts.append((x, y))
    pts[-1] = (0, H)
    return pts


def tri_height_line(a, t, off):
    return "</svg>"
