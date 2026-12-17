#!/usr/bin/env python3
"""Ghép src/*.json thành 1 file HTML duy nhất + kiểm tra dữ liệu + độ phủ trang slide."""
import json, re, sys, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "HaHienMy_Quiz_International_Investment.html"

# Trang bìa / tiêu đề topic / 'Thank you' / ảnh trang trí, không có nội dung học
EXEMPT = {1, 2, 17, 18, 19, 54, 55, 77, 78, 96, 97, 143, 144, 191, 192, 229, 230, 246}
TOTAL_PAGES = 246


def parse_pages(s):
    pages = set()
    for part in str(s).split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            pages.update(range(int(a), int(b) + 1))
        elif part:
            pages.add(int(part))
    return pages


def load():
    theory, problems, errs = [], [], []
    for t in range(1, 9):
        rows = json.loads((SRC / f"t{t}.json").read_text(encoding="utf-8"))
        for i, r in enumerate(rows, 1):
            if len(r) != 7:
                errs.append(f"t{t}#{i}: need 7 fields, got {len(r)}")
                continue
            p, q, a, w1, w2, w3, e = r
            theory.append(dict(t=t, p=p, q=q, o=[a, w1, w2, w3], e=e, _src=f"t{t}#{i}"))
    # p14.json = Part 2 cho Topic 1-4 (bài tập tình huống); p.json = Part 2 cho Topic 5-8 (bài tính)
    for fname, prefix in (("p14.json", "p14"), ("p.json", "p")):
        rows = json.loads((SRC / fname).read_text(encoding="utf-8"))
        for i, r in enumerate(rows, 1):
            if len(r) != 8:
                errs.append(f"{prefix}#{i}: need 8 fields, got {len(r)}")
                continue
            t, p, q, a, w1, w2, w3, e = r
            problems.append(dict(t=t, p=p, q=q, o=[a, w1, w2, w3], e=e, _src=f"{prefix}#{i}"))
    return theory, problems, errs


def validate(items, errs):
    seen = set()
    for it in items:
        if len(set(it["o"])) != 4:
            errs.append(f"{it['_src']}: duplicate options")
        if any(not x.strip() for x in it["o"]):
            errs.append(f"{it['_src']}: empty option")
        if it["q"] in seen:
            errs.append(f"{it['_src']}: duplicate question text")
        seen.add(it["q"])
        try:
            pg = parse_pages(it["p"])
            if not pg or max(pg) > TOTAL_PAGES or min(pg) < 1:
                errs.append(f"{it['_src']}: bad pages {it['p']}")
        except Exception:
            errs.append(f"{it['_src']}: unparsable pages {it['p']}")


def main():
    theory, problems, errs = load()
    # Áp dụng các đáp án nhiễu (near-miss) đã viết lại để cân bằng độ dài đáp án
    fixes = {}
    for f in sorted(SRC.glob("fix*.json")):
        fixes.update(json.loads(f.read_text(encoding="utf-8")))
    by_src = {it["_src"]: it for it in theory + problems}
    for k, v in fixes.items():
        key, _, slot = k.partition("@")
        slot = int(slot) if slot else 1
        if key not in by_src:
            errs.append(f"fix id not found: {k}")
        else:
            by_src[key]["o"][slot] = v
    validate(theory, errs)
    validate(problems, errs)

    covered = collections.Counter()
    for it in theory + problems:
        for p in parse_pages(it["p"]):
            covered[p] += 1
    need = [p for p in range(1, TOTAL_PAGES + 1) if p not in EXEMPT]
    missing = [p for p in need if covered[p] == 0]

    # vị trí đáp án đúng sẽ được xáo trộn khi chạy; kiểm tra độ dài đáp án đúng không 'lộ'
    longest = sum(1 for it in theory + problems if len(it["o"][0]) == max(len(x) for x in it["o"]))
    print(f"Theory: {len(theory)} | Problems: {len(problems)} | Total: {len(theory)+len(problems)}")
    print(f"Slide pages needing coverage: {len(need)} | covered: {len(need)-len(missing)} | MISSING: {missing}")
    print(f"Correct option is the longest in {longest}/{len(theory)+len(problems)} questions")
    per = collections.Counter(it["t"] for it in theory)
    print("Theory per topic:", dict(sorted(per.items())))
    perp = collections.Counter(it["t"] for it in problems)
    print("Problems per topic:", dict(sorted(perp.items())))
    if errs:
        print("ERRORS:")
        for e in errs:
            print("  -", e)

    if errs or "--check" in sys.argv:
        sys.exit(1 if errs else 0)

    strip = lambda L: [{k: v for k, v in x.items() if k != "_src"} for x in L]
    data = {"theory": strip(theory), "problems": strip(problems)}
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    import base64
    bg = base64.b64encode((SRC / "bg.jpg").read_bytes()).decode()  # ảnh nền trang chủ (nhúng vào HTML)
    html = (ROOT / "build" / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", js).replace("/*__BG__*/", bg)
    import hashlib
    build_id = hashlib.sha1(html.encode("utf-8")).hexdigest()[:10]  # đổi khi nội dung đổi
    html = html.replace("/*__BUILD__*/", build_id)
    (ROOT / "version.json").write_text(json.dumps({"v": build_id}) + "\n", encoding="utf-8")
    OUT.write_text(html, encoding="utf-8")
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(f"Wrote {OUT.name} ({OUT.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
