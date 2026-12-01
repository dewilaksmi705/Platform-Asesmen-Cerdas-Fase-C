"""Helper umum untuk generator bank soal Matematika Kelas V."""
import random
import math
from fractions import Fraction

NAMA = ["Beni", "Siti", "Dayu", "Lala", "Edo", "Made", "Ucok", "Nining", "Asep", "Rina",
        "Kevin", "Yohana", "Fajar", "Ani", "Bima", "Putu", "Dewi", "Rudi", "Sinta", "Galih",
        "Tono", "Maria", "Hasan", "Intan", "Komang", "Wulan", "Agus", "Fitri", "Yosef", "Nadia"]
KOTA = ["Medan", "Padang", "Palembang", "Bandung", "Semarang", "Surabaya", "Denpasar", "Mataram",
        "Kupang", "Pontianak", "Banjarmasin", "Makassar", "Manado", "Ambon", "Jayapura", "Ternate"]

LEVEL_MAP = {"P": ("Pemahaman", "C2"), "A": ("Aplikasi", "C3"), "N": ("Penalaran", "C4")}


def fmt(n):
    """Format bilangan bulat gaya Indonesia: 12345 -> 12.345."""
    neg = n < 0
    s = f"{abs(int(n)):,}".replace(",", ".")
    return ("-" if neg else "") + s


def rp(n):
    return "Rp" + fmt(n)


def frac_str(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    whole = f.numerator // f.denominator
    rest = f - whole
    if whole > 0 and rest > 0:
        return f"{whole} {rest.numerator}/{rest.denominator}"
    return f"{f.numerator}/{f.denominator}"


def terbilang(n):
    satuan = ["", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan",
              "sepuluh", "sebelas"]
    n = int(n)
    if n < 12:
        return satuan[n]
    if n < 20:
        return terbilang(n - 10) + " belas"
    if n < 100:
        return (terbilang(n // 10) + " puluh " + terbilang(n % 10)).strip()
    if n < 200:
        return ("seratus " + terbilang(n - 100)).strip()
    if n < 1000:
        return (terbilang(n // 100) + " ratus " + terbilang(n % 100)).strip()
    if n < 2000:
        return ("seribu " + terbilang(n - 1000)).strip()
    if n < 1_000_000:
        return (terbilang(n // 1000) + " ribu " + terbilang(n % 1000)).strip()
    if n < 1_000_000_000:
        return (terbilang(n // 1_000_000) + " juta " + terbilang(n % 1_000_000)).strip()
    raise ValueError(n)


def unique_options(correct, distractors, rng, gen_extra=None):
    """Kembalikan 4 opsi unik (str) berisi jawaban benar + 3 pengecoh."""
    correct = str(correct)
    seen = {correct}
    picked = []
    for d in distractors:
        d = str(d)
        if d not in seen:
            seen.add(d)
            picked.append(d)
        if len(picked) == 3:
            break
    guard = 0
    if gen_extra is None:
        gen_extra = auto_extra(correct, rng)
    while len(picked) < 3:
        guard += 1
        if gen_extra is None or guard > 200:
            raise ValueError(f"Pengecoh kurang untuk jawaban {correct}: {distractors}")
        d = str(gen_extra())
        if d not in seen:
            seen.add(d)
            picked.append(d)
    opts = picked + [correct]
    rng.shuffle(opts)
    return opts, "ABCD"[opts.index(correct)]


def auto_extra(correct, rng):
    """Pengecoh cadangan: ubah bilangan pertama pada teks jawaban."""
    import re
    m = re.search(r"\d[\d.]*", correct)
    if not m:
        return None
    raw = m.group(0).rstrip(".")
    try:
        val = int(raw.replace(".", ""))
    except ValueError:
        return None
    dotted = "." in raw

    def f():
        v = val + rng.choice([-1, 1]) * rng.randint(1, max(2, val // 8 or 2))
        if v < 0:
            v = val + rng.randint(1, 5)
        rep = fmt(v) if dotted or v >= 10000 else str(v)
        return correct[:m.start()] + rep + correct[m.start() + len(raw):]
    return f


def numeric_extra(rng, value, spread=None):
    spread = spread or max(2, abs(int(value)) // 10)

    def f():
        return fmt(value + rng.choice([-1, 1]) * rng.randint(1, spread))
    return f


# ---------------------------------------------------------------- SVG helpers
SVG_STYLE = 'font-family="Arial, Helvetica, sans-serif"'


def svg_wrap(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" '
            f'style="max-width:{w}px" role="img" aria-label="{label}" {SVG_STYLE}>'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>')


def txt(x, y, s, size=14, anchor="middle", weight="normal", fill="#1f2937"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill}">{s}</text>')


def polygon_svg(points, labels, label="Gambar bangun datar", fill="#dbeafe", w=360, h=260,
                inner_labels=None, dashed=None):
    """points: daftar (x,y) dalam satuan bebas -> diskalakan; labels: label tiap sisi (i ke i+1)."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
    pad = 50
    sc = min((w - 2 * pad) / max(maxx - minx, 1e-6), (h - 2 * pad) / max(maxy - miny, 1e-6))
    ox = (w - (maxx - minx) * sc) / 2
    oy = (h - (maxy - miny) * sc) / 2
    P = [(ox + (x - minx) * sc, oy + (maxy - y) * sc) for x, y in points]
    cx = sum(p[0] for p in P) / len(P)
    cy = sum(p[1] for p in P) / len(P)
    body = '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in P) + \
        f'" fill="{fill}" stroke="#1e3a8a" stroke-width="2.5"/>'
    area = sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))
    for i, lab in enumerate(labels):
        if not lab:
            continue
        a, b = P[i], P[(i + 1) % len(P)]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        ex, ey = b[0] - a[0], b[1] - a[1]
        d = math.hypot(ex, ey) or 1
        nx, ny = ey / d, -ex / d
        if area < 0:
            nx, ny = -nx, -ny
        lx, ly = mx + nx * 18, my + ny * 18 + 5
        body += txt(lx, ly, lab, 14, weight="bold")
    if dashed:
        for (x1, y1), (x2, y2) in dashed:
            body += (f'<line x1="{ox + (x1 - minx) * sc:.1f}" y1="{oy + (maxy - y1) * sc:.1f}" '
                     f'x2="{ox + (x2 - minx) * sc:.1f}" y2="{oy + (maxy - y2) * sc:.1f}" stroke="#dc2626" '
                     f'stroke-width="2" stroke-dasharray="6 4"/>')
    if inner_labels:
        for (ix, iy, s) in inner_labels:
            px, py = ox + (ix - minx) * sc, oy + (maxy - iy) * sc
            body += txt(px, py, s, 13)
    return svg_wrap(w, h, body, label)


def grid_svg(cols, rows, filled=None, label="Gambar petak satuan", cell=24, highlight="#93c5fd"):
    """filled: set of (c,r) yang diarsir; None = semua."""
    w = cols * cell + 40
    h = rows * cell + 40
    body = ""
    for r in range(rows):
        for c in range(cols):
            on = filled is None or (c, r) in filled
            body += (f'<rect x="{20 + c * cell}" y="{20 + r * cell}" width="{cell}" height="{cell}" '
                     f'fill="{highlight if on else "#ffffff"}" stroke="#64748b" stroke-width="1"/>')
    return svg_wrap(w, h, body, label)


def bar_chart_svg(cats, vals, title, ylab="Banyak", label="Diagram batang", horizontal=False,
                  series2=None, legend=None):
    n = len(cats)
    vmax = max(vals + (series2 or []))
    step = nice_step(vmax)
    top = math.ceil(vmax / step) * step
    if not horizontal:
        w, h = max(380, 70 * n + 90), 300
        x0, y0, x1, y1 = 60, 40, w - 20, 240
        body = txt(w / 2, 22, title, 15, weight="bold")
        k = 0
        while k <= top:
            y = y1 - (y1 - y0) * k / top
            body += f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="#e5e7eb"/>'
            body += txt(x0 - 6, y + 4, fmt(k), 11, anchor="end")
            k += step
        body += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#111827"/>'
        body += f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#111827"/>'
        gw = (x1 - x0) / n
        for i, (c, v) in enumerate(zip(cats, vals)):
            if series2:
                bw = gw * 0.32
                bx = x0 + gw * i + gw * 0.16
                bh = (y1 - y0) * v / top
                body += f'<rect x="{bx:.1f}" y="{y1 - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#3b82f6"/>'
                v2 = series2[i]
                bh2 = (y1 - y0) * v2 / top
                body += f'<rect x="{bx + bw:.1f}" y="{y1 - bh2:.1f}" width="{bw:.1f}" height="{bh2:.1f}" fill="#f59e0b"/>'
            else:
                bw = gw * 0.55
                bx = x0 + gw * i + (gw - bw) / 2
                bh = (y1 - y0) * v / top
                body += f'<rect x="{bx:.1f}" y="{y1 - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#3b82f6"/>'
            body += txt(x0 + gw * i + gw / 2, y1 + 18, c, 12)
        body += f'<text x="16" y="{(y0 + y1) / 2}" font-size="12" text-anchor="middle" transform="rotate(-90 16 {(y0 + y1) / 2})" fill="#1f2937">{ylab}</text>'
        if series2 and legend:
            body += f'<rect x="{x0}" y="{h - 22}" width="12" height="12" fill="#3b82f6"/>' + txt(x0 + 16, h - 12, legend[0], 12, anchor="start")
            body += f'<rect x="{x0 + 150}" y="{h - 22}" width="12" height="12" fill="#f59e0b"/>' + txt(x0 + 166, h - 12, legend[1], 12, anchor="start")
        return svg_wrap(w, h, body, label)
    # horizontal
    w, h = 440, 50 * n + 90
    x0, y0, x1, y1 = 110, 40, 420, 40 + 50 * n
    body = txt(w / 2, 22, title, 15, weight="bold")
    k = 0
    while k <= top:
        x = x0 + (x1 - x0) * k / top
        body += f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y1}" stroke="#e5e7eb"/>'
        body += txt(x, y1 + 16, fmt(k), 11)
        k += step
    body += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#111827"/>'
    for i, (c, v) in enumerate(zip(cats, vals)):
        by = y0 + 50 * i + 12
        bw = (x1 - x0) * v / top
        body += f'<rect x="{x0}" y="{by}" width="{bw:.1f}" height="26" fill="#10b981"/>'
        body += txt(x0 - 8, by + 18, c, 12, anchor="end")
    body += txt((x0 + x1) / 2, y1 + 36, ylab, 12)
    return svg_wrap(w, h, body, label)


def nice_step(vmax):
    for s in [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000]:
        if vmax / s <= 8:
            return s
    return 10000


def pictogram_svg(cats, counts, per, icon, title, label="Piktogram"):
    """counts dalam satuan ikon (boleh .5)."""
    rows = len(cats)
    maxi = max(math.ceil(c) for c in counts)
    w = max(360, 120 + 30 * maxi + 20)
    h = 60 + 38 * rows + 40
    body = txt(w / 2, 24, title, 15, weight="bold")
    for i, (c, k) in enumerate(zip(cats, counts)):
        y = 60 + 38 * i
        body += f'<line x1="10" y1="{y - 22}" x2="{w - 10}" y2="{y - 22}" stroke="#e5e7eb"/>'
        body += txt(100, y, c, 13, anchor="end")
        full = int(k)
        for j in range(full):
            body += txt(125 + 30 * j, y, icon, 20)
        if k - full >= 0.5:
            x = 125 + 30 * full
            body += (f'<clipPath id="half{i}"><rect x="{x - 12}" y="{y - 22}" width="12" height="30"/></clipPath>'
                     f'<g clip-path="url(#half{i})">{txt(x, y, icon, 20)}</g>')
    body += txt(w / 2, h - 12, f"Keterangan: {icon} = {per} buah", 13, weight="bold")
    return svg_wrap(w, h, body, label)


def angle_svg(deg, label="Gambar sudut", show_arc=True, name=("A", "B", "C"), protractor=False):
    w, h = 360, 220
    vx, vy = (180, 185) if protractor else (90, 185)
    L = 150
    rad = math.radians(deg)
    ax, ay = vx + L, vy
    bx, by = vx + L * math.cos(rad), vy - L * math.sin(rad)
    if bx < 20 or protractor:  # sudut tumpul / busur: titik sudut di tengah
        vx = 180
        ax, ay = vx + 150, vy
        bx, by = vx + 150 * math.cos(rad), vy - 150 * math.sin(rad)
    body = ""
    if protractor:
        R = 110
        body += (f'<path d="M {vx - R} {vy} A {R} {R} 0 0 1 {vx + R} {vy} Z" fill="#fef9c3" '
                 f'stroke="#ca8a04" stroke-width="1.5"/>')
        for t in range(0, 181, 10):
            tr = math.radians(t)
            r1 = R - (10 if t % 30 == 0 else 5)
            body += (f'<line x1="{vx + R * math.cos(tr):.1f}" y1="{vy - R * math.sin(tr):.1f}" '
                     f'x2="{vx + r1 * math.cos(tr):.1f}" y2="{vy - r1 * math.sin(tr):.1f}" stroke="#a16207"/>')
            if t % 30 == 0:
                body += txt(vx + (R - 22) * math.cos(tr), vy - (R - 22) * math.sin(tr) + 4, str(t), 9, fill="#92400e")
    body += f'<line x1="{vx}" y1="{vy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#1e3a8a" stroke-width="3"/>'
    body += f'<line x1="{vx}" y1="{vy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#1e3a8a" stroke-width="3"/>'
    if show_arc:
        r = 34
        if abs(deg - 90) < 0.01:
            body += (f'<polyline points="{vx + 18},{vy} {vx + 18},{vy - 18} {vx},{vy - 18}" fill="none" '
                     f'stroke="#dc2626" stroke-width="2"/>')
        else:
            ex, ey = vx + r * math.cos(rad), vy - r * math.sin(rad)
            large = 1 if deg > 180 else 0
            body += (f'<path d="M {vx + r} {vy} A {r} {r} 0 {large} 0 {ex:.1f} {ey:.1f}" fill="none" '
                     f'stroke="#dc2626" stroke-width="2"/>')
    body += txt(vx - 6, vy + 18, name[1], 15, weight="bold")
    body += txt(ax + 4, ay + 18, name[2], 15, weight="bold")
    body += txt(bx + (8 if bx >= vx else -8), by - 6, name[0], 15, weight="bold")
    return svg_wrap(w, h, body, label)


def fraction_bar_svg(parts, shaded, label="Gambar pecahan", color="#f97316"):
    w, h = 360, 80
    x0, bw = 20, 320
    body = ""
    for i in range(parts):
        body += (f'<rect x="{x0 + bw * i / parts:.1f}" y="20" width="{bw / parts:.1f}" height="40" '
                 f'fill="{color if i < shaded else "#ffffff"}" stroke="#334155" stroke-width="1.5"/>')
    return svg_wrap(w, h, body, label)


def fraction_circle_svg(parts, shaded, label="Gambar pecahan lingkaran", color="#22c55e"):
    w, h = 200, 200
    cx, cy, r = 100, 100, 80
    body = ""
    for i in range(parts):
        a0 = 2 * math.pi * i / parts - math.pi / 2
        a1 = 2 * math.pi * (i + 1) / parts - math.pi / 2
        large = 1 if (a1 - a0) > math.pi else 0
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        body += (f'<path d="M {cx} {cy} L {x0:.1f} {y0:.1f} A {r} {r} 0 {large} 1 {x1:.1f} {y1:.1f} Z" '
                 f'fill="{color if i < shaded else "#ffffff"}" stroke="#334155" stroke-width="1.5"/>')
    return svg_wrap(w, h, body, label)


def number_line_svg(start, step, n, marks, label="Garis bilangan", fmt_fn=None):
    """marks: dict index -> label huruf yang menggantikan angka."""
    fmt_fn = fmt_fn or fmt
    w, h = 460, 90
    x0, x1 = 30, 430
    body = f'<line x1="{x0 - 10}" y1="45" x2="{x1 + 10}" y2="45" stroke="#111827" stroke-width="2"/>'
    body += f'<polygon points="{x1 + 14},45 {x1 + 4},40 {x1 + 4},50" fill="#111827"/>'
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        body += f'<line x1="{x:.1f}" y1="38" x2="{x:.1f}" y2="52" stroke="#111827" stroke-width="2"/>'
        if i in marks:
            body += txt(x, 74, marks[i], 14, weight="bold", fill="#dc2626")
        else:
            body += txt(x, 74, fmt_fn(start + step * i), 11)
    return svg_wrap(w, h, body, label)


def factor_tree_svg(n, label="Pohon faktor", hide=None):
    """Pohon faktor sederhana: n -> p x sisa ...; hide: set nilai yang diganti '?'."""
    hide = hide or set()
    nodes = []
    cur = n
    while True:
        p = smallest_prime(cur)
        if p == cur:
            break
        nodes.append((cur, p))
        cur //= p
    depth = len(nodes)
    w, h = 320, 70 * depth + 70
    body = ""
    x, y = 160, 30
    for (val, p) in nodes:
        body += txt(x, y, "?" if val in hide else str(val), 16, weight="bold")
        lx, rx, ny = x - 45, x + 45, y + 60
        body += f'<line x1="{x}" y1="{y + 6}" x2="{lx}" y2="{ny - 18}" stroke="#475569"/>'
        body += f'<line x1="{x}" y1="{y + 6}" x2="{rx}" y2="{ny - 18}" stroke="#475569"/>'
        body += f'<circle cx="{lx}" cy="{ny - 5}" r="16" fill="#fde68a" stroke="#b45309"/>'
        body += txt(lx, ny, "?" if p in hide else str(p), 15, weight="bold")
        x, y = rx, ny
    body += f'<circle cx="{x}" cy="{y - 5}" r="16" fill="#fde68a" stroke="#b45309"/>'
    body += txt(x, y, "?" if cur in hide else str(cur), 15, weight="bold")
    return svg_wrap(w, h, body, label)


def smallest_prime(n):
    for p in range(2, int(n ** 0.5) + 1):
        if n % p == 0:
            return p
    return n


def prime_factors(n):
    f = {}
    while n > 1:
        p = smallest_prime(n)
        f[p] = f.get(p, 0) + 1
        n //= p
    return f


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def pf_str(n):
    parts = []
    for p, e in sorted(prime_factors(n).items()):
        parts.append(f"{p}" if e == 1 else f"{p}{str(e).translate(SUP)}")
    return " × ".join(parts)


def pf_plain(n):
    parts = []
    for p, e in sorted(prime_factors(n).items()):
        parts.append(f"{p}" if e == 1 else f"{p}^{e}")
    return " × ".join(parts)


def is_prime(n):
    return n >= 2 and smallest_prime(n) == n


def factors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
