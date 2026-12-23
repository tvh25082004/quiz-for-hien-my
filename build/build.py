#!/usr/bin/env python3
"""Ghép src/c1-c6.json thành 1 file HTML duy nhất + kiểm tra dữ liệu + độ phủ trang."""
import base64, collections, hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "TuTuongHoChiMinh_Quiz.html"

# chương: (tổng số trang trong phạm vi chương, trang bìa chương miễn kiểm tra phủ)
# PDF gốc: Giáo trình Tư tưởng Hồ Chí Minh (không chuyên) - 273 trang
CHAPTERS = {
    1: (21, {1}),   # p10-30
    2: (41, {1}),   # p31-71
    3: (50, {1}),   # p72-121
    4: (46, {1}),   # p122-167
    5: (36, {1}),   # p168-203
    6: (64, {1}),   # p204-267
}


def pages(s):
    out = set()
    for part in str(s).split(","):
        a, _, b = part.strip().partition("-")
        out.update(range(int(a), int(b or a) + 1))
    return out


def main():
    theory, short, essay, errs, seen = [], [], [], [], set()
    for ch, (total, exempt) in CHAPTERS.items():
        data = json.loads((SRC / f"c{ch}.json").read_text(encoding="utf-8"))
        covered = set()
        for kind, n in (("mcq", 7), ("tf", 5), ("sa", 5)):
            for i, r in enumerate(data[kind], 1):
                tag = f"c{ch} {kind}#{i}"
                if len(r) != n:
                    errs.append(f"{tag}: need {n} fields, got {len(r)}")
                    continue
                p, q = r[0], r[1]
                pg = pages(p)
                if min(pg) < 1 or max(pg) > total:
                    errs.append(f"{tag}: bad pages {p}")
                covered |= pg
                if q in seen:
                    errs.append(f"{tag}: duplicate question")
                seen.add(q)
                if kind == "mcq":
                    opts = r[2:6]
                    if len(set(opts)) != 4 or not all(x.strip() for x in opts):
                        errs.append(f"{tag}: duplicate/empty options")
                    theory.append(dict(t=ch, p=p, q=q, o=opts, e=r[6]))
                elif kind == "sa":
                    if not (isinstance(r[3], list) and len(r[3]) == 4 and all(x.strip() for x in r[3])):
                        errs.append(f"{tag}: need 4 marking points")
                    essay.append(dict(t=ch, p=p, q=q, m=r[2], k=r[3], e=r[4]))
                else:
                    if not isinstance(r[2], bool):
                        errs.append(f"{tag}: answer must be true/false")
                    short.append(dict(t=ch, p=p, q=q, v=r[2], a=r[3], e=r[4]))
        missing = sorted(set(range(1, total + 1)) - exempt - covered)
        print(f"Chapter {ch}: mcq {len(data['mcq'])}, agree/disagree {len(data['tf'])}, short answer {len(data['sa'])}, "
              f"pages {total - len(exempt)} need / missing {missing}")
        if missing:
            errs.append(f"c{ch}: pages not covered {missing}")

    longest = sum(1 for x in theory if len(x["o"][0]) > max(map(len, x["o"][1:])))
    trues = sum(x["v"] for x in short)
    print(f"Part 1: {len(theory)} | Part 2A: {len(short)} (Agree {trues} / Disagree {len(short) - trues}) | Part 2B: {len(essay)}")
    print(f"Correct MCQ option strictly longest: {longest}/{len(theory)}")
    if errs:
        print("ERRORS:", *errs, sep="\n  - ")
    if errs or "--check" in sys.argv:
        sys.exit(1 if errs else 0)

    js = json.dumps({"theory": theory, "short": short, "essay": essay}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    bg = base64.b64encode((SRC / "bg.jpg").read_bytes()).decode()
    html = (ROOT / "build" / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", js).replace("/*__BG__*/", bg)
    build_id = hashlib.sha1(html.encode("utf-8")).hexdigest()[:10]
    html = html.replace("/*__BUILD__*/", build_id)
    (ROOT / "version.json").write_text(json.dumps({"v": build_id}) + "\n", encoding="utf-8")
    OUT.write_text(html, encoding="utf-8")
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"Wrote {OUT.name} ({OUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
