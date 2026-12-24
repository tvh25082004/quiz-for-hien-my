#!/usr/bin/env python3
"""Ghép src/c1-c6.json (Part 1) và src/p2.json (Part 2) thành 1 file HTML duy nhất + kiểm tra dữ liệu."""
import base64, hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "TuTuongHoChiMinh_Quiz.html"

# chương: (trang in đầu, trang in cuối) trong GIÁO TRÌNH TTHCM - KHÔNG CHUYÊN.pdf (trang in = trang PDF + 1)
CHAPTERS = {1: (11, 31), 2: (32, 72), 3: (73, 122), 4: (123, 168), 5: (169, 204), 6: (205, 268)}
GROUPS = ("time", "person")  # mốc thời gian, nhân vật lịch sử


def chapter_of(page):
    return next((c for c, (a, b) in CHAPTERS.items() if a <= page <= b), None)


def main():
    theory, history, errs, seen = [], [], [], set()

    def check(tag, r):
        if len(r) != 7:
            errs.append(f"{tag}: need 7 fields, got {len(r)}")
            return False
        opts = r[2:6]
        if len(set(opts)) != 4 or not all(x.strip() for x in opts):
            errs.append(f"{tag}: duplicate/empty options")
        if r[1] in seen:
            errs.append(f"{tag}: duplicate question")
        seen.add(r[1])
        return True

    for ch, (lo, hi) in CHAPTERS.items():
        data = json.loads((SRC / f"c{ch}.json").read_text(encoding="utf-8"))
        for i, r in enumerate(data["mcq"], 1):
            tag = f"c{ch} mcq#{i}"
            if not check(tag, r):
                continue
            p = r[0].lstrip("~")  # "~" = trang gần đúng, "" = không rõ
            if p and not lo <= int(p) <= hi:
                errs.append(f"{tag}: page {p} outside chapter")
            theory.append(dict(t=ch, p=r[0], q=r[1], o=r[2:6], e=r[6]))
        print(f"Part 1 – Chapter {ch}: {len(data['mcq'])}")

    data = json.loads((SRC / "p2.json").read_text(encoding="utf-8"))
    for g in GROUPS:
        for i, r in enumerate(data[g], 1):
            tag = f"p2 {g}#{i}"
            if not check(tag, r):
                continue
            ch = chapter_of(int(r[0]))
            if ch is None:
                errs.append(f"{tag}: bad page {r[0]}")
            history.append(dict(t=ch, g=g, p=r[0], q=r[1], o=r[2:6], e=r[6]))
        print(f"Part 2 – {g}: {len(data[g])}")

    both = theory + history
    longest = sum(1 for x in both if len(x["o"][0]) > max(map(len, x["o"][1:])))
    print(f"Part 1: {len(theory)} | Part 2: {len(history)}")
    print(f"Correct option strictly longest: {longest}/{len(both)}")
    if errs:
        print("ERRORS:", *errs, sep="\n  - ")
    if errs or "--check" in sys.argv:
        sys.exit(1 if errs else 0)

    js = json.dumps({"theory": theory, "history": history}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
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
