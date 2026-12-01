"""Paket ASAS Matematika Kelas V: 40 butir (25 PG, 8 PG kompleks, 7 Benar-Salah) dari seluruh TP."""
import json, random
from build import TP_META, load_templates, build_tp

def make_asas(bank):
    T = load_templates()
    rng = random.Random(2026)
    codes = [m[0] for m in TP_META]
    slots = codes + ["MTK.1.4", "MTK.2.6", "MTK.3.4", "MTK.5.3", "MTK.8.3"]
    types = ["PG"] * 25 + ["MCMA"] * 8 + ["KATEGORI"] * 7
    levels = ["Pemahaman"] * 12 + ["Aplikasi"] * 16 + ["Penalaran"] * 12
    rng.shuffle(types); rng.shuffle(levels)
    seen = {(x["stimulus"], x["pertanyaan"], json.dumps(x.get("opsi") or x.get("pernyataan"), ensure_ascii=False)) for x in bank}
    meta = {m[0]: m for m in TP_META}
    out = []
    for i, (code, ty, lv) in enumerate(zip(slots, types, levels)):
        m = meta[code]
        for seed in range(50):
            pool = build_tp(code, m[1], m[2], m[3], T[code], seed=90000 + i * 100 + seed, prefix="ASAS")
            cand = [x for x in pool if x["type"] == ty and x["levelTka"] == lv]
            if not cand:
                cand = [x for x in pool if x["type"] == ty]
            ok = [x for x in cand if (x["stimulus"], x["pertanyaan"], json.dumps(x.get("opsi") or x.get("pernyataan"), ensure_ascii=False)) not in seen]
            if ok:
                it = dict(ok[0])
                seen.add((it["stimulus"], it["pertanyaan"], json.dumps(it.get("opsi") or it.get("pernyataan"), ensure_ascii=False)))
                break
        out.append(it)
    # urutkan per bab agar paket runtut, PG dahulu dalam setiap bab tidak perlu: urut sesuai TP
    order = {c: k for k, c in enumerate(codes)}
    out.sort(key=lambda x: (order[x["tpCode"]], ["PG", "MCMA", "KATEGORI"].index(x["type"])))
    for n, it in enumerate(out, 1):
        it["id"] = f"ASAS-MTK-{n:02d}"
    return out

if __name__ == "__main__":
    import build
    bank, missing = build.main()
    assert not missing
    asas = make_asas(bank)
    json.dump(bank, open("bank_mtk_kelas5.json", "w"), ensure_ascii=False)
    json.dump(asas, open("asas_mtk_kelas5.json", "w"), ensure_ascii=False)
    import collections
    print(len(bank), len(asas), collections.Counter(x["type"] for x in asas), collections.Counter(x["levelTka"] for x in asas))
