#!/usr/bin/env python3
"""Validate a course folder and build one self-contained index.html.

usage: build.py COURSE_DIR        (reads course.json + lessons/<id>.json)
       build.py --test            (self-check on the bundled example)
"""
import copy, html, json, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = {"setup", "problem", "technique", "solution", "tradeoff", "insight", "recap"}
COLORS = {"sand", "green", "violet", "orange", "blue", "teal", "rose", "red", "grey"}
# name -> [default height, rise, reach]; the page is the single source
SHAPE = json.loads(re.search(r"const SHAPE=(\{.*?\});", (ROOT / "assets/template.html").read_text("utf8"))[1])
TYPES = {*SHAPE, "panel", "zone"}
U = 50


def iso(x, y, z=0):
    return (x - y) * U * .866, (x + y) * U * .5 - z * U


def pill(text, x, y, fs):
    w, h = len(text) * fs * .6 + 18, fs + 10
    return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)


def text_boxes(scene):
    """Every piece of text in the scene as (name, box). Mirrors assets/template.html."""
    out, ents = [], scene["entities"]
    for i, e in ents.items():
        x, y = iso(e["x"], e["y"], e.get("z", 0))
        t = e.get("type", "block")
        if t == "panel":
            w = max(map(len, [e["title"], *e["lines"]])) * 7.8 + 24
            h = 34 + len(e["lines"]) * 20
            out.append((i, (x - w / 2, y - h / 2, x + w / 2, y + h / 2)))
            continue
        tall, rise, reach = SHAPE.get(t, SHAPE["block"])
        s, h = e.get("size", .9) * U, e.get("height", tall) * U
        low = (e["w"] + e["d"]) / 4 * U + 16 if t == "zone" else s * reach + 17
        if e.get("label"):
            out.append((i + " label", pill(e["label"], x, y + low, 13)))
        for n, tag in enumerate(e.get("tags", [])):
            top = 0 if t == "zone" else -h - s * rise - 15
            out.append((f"{i} tag {n + 1}", pill(tag if isinstance(tag, str) else tag["text"], x, y + top - n * 25, 12)))
    for i, k in scene.get("links", {}).items():
        if k.get("label"):
            p = [iso(ents[q]["x"], ents[q]["y"]) if isinstance(q, str) else iso(*q) for q in [k["from"], *k.get("via", []), k["to"]]]
            n = len(p) // 2
            out.append((i + " link label", pill(k["label"], (p[n-1][0] + p[n][0]) / 2, (p[n-1][1] + p[n][1]) / 2, 11)))
    return out


def block_hits(scene):
    """Pairs of solid entities whose footprints or visible faces collide."""
    e = [(i, *iso(v["x"], v["y"], v.get("z", 0)), v.get("size", .9) * U, v.get("height", SHAPE[v.get("type", "block")][0]) * U)
         for i, v in scene["entities"].items() if v.get("type", "block") not in ("panel", "zone")]
    for n, (a, ax, ay, asz, ah) in enumerate(e):
        for b, bx, by, bsz, bh in e[n + 1:]:
            front = ah if ay > by else bh  # the nearer block hides what is behind its height
            if abs(ax - bx) < (asz + bsz) * .8 and abs(ay - by) < (asz + bsz) * .9 + front:
                yield a, b


def check(lesson, lid):
    errs, warns = [], []
    need = lambda ok, msg: ok or errs.append(f"{lid}: {msg}")
    for k in ("title", "summary", "minutes", "level", "goals", "steps", "sources"):
        need(lesson.get(k), f"missing '{k}'")
    if errs:
        return errs, warns
    steps, srcs = lesson["steps"], lesson["sources"]
    if not 6 <= len(steps) <= 14:
        warns.append(f"{lid}: {len(steps)} steps (aim for 7-13)")
    if len(srcs) < 2:
        warns.append(f"{lid}: only {len(srcs)} source")
    for s in srcs:
        need(str(s.get("url", "")).startswith(("https://", "http://")) and s.get("title"), f"bad source {s}")
    for g in lesson["goals"]:
        need(1 <= g.get("step", 0) <= len(steps), f"goal step out of range: {g}")
    for q in lesson.get("ask", []):
        need(q.get("q") and q.get("a"), f"bad question {q}")
    need(steps[-1].get("chapter") == "recap", "last step must be a recap")
    metrics, kinds = {m["id"] for m in lesson.get("metrics", [])}, {k["id"] for k in lesson.get("legend", [])}
    if not any(s.get("sources") for s in steps):
        warns.append(f"{lid}: no step cites a source")
    for n, s in enumerate(steps, 1):
        at = f"step {n}"
        for k in ("short", "chapter", "title", "body", "scene"):
            need(s.get(k), f"{at}: missing '{k}'")
        if not all(s.get(k) for k in ("short", "chapter", "title", "body", "scene")):
            continue
        need(s["chapter"] in CHAPTERS, f"{at}: unknown chapter '{s['chapter']}'")
        need(isinstance(s["body"], list), f"{at}: body must be a list of paragraphs")
        if len(" ".join(s["body"]).split()) > 110:
            warns.append(f"{lid}: {at}: body over 110 words, split the step")
        if len(s["short"]) > 14:
            warns.append(f"{lid}: {at}: short '{s['short']}' over 14 characters")
        if s.get("callout"):
            need(s["callout"].get("kind") in {"insight", "tip", "warn", "say"}, f"{at}: bad callout kind")
        need(set(s.get("metrics", {})) <= metrics, f"{at}: undeclared metric")
        need(all(isinstance(i, int) and 1 <= i <= len(srcs) for i in s.get("sources", [])), f"{at}: source number out of range")
        ents, links, before = s["scene"].get("entities") or {}, s["scene"].get("links", {}), len(errs)
        need(ents, f"{at}: scene has no entities")
        for i, e in ents.items():
            t = e.get("type", "block")
            need(t in TYPES, f"{at}: {i}: unknown type '{t}'")
            need("x" in e and "y" in e, f"{at}: {i}: needs x and y")
            need(e.get("color", "blue") in COLORS, f"{at}: {i}: unknown color '{e.get('color')}'")
            need(t != "panel" or (e.get("title") and e.get("lines")), f"{at}: {i}: panel needs title and lines")
            need(t != "zone" or ("w" in e and "d" in e), f"{at}: {i}: zone needs w and d")
        for i, k in links.items():
            for q in (k.get("from"), k.get("to"), *k.get("via", [])):
                need(q in ents if isinstance(q, str) else isinstance(q, list) and len(q) == 2, f"{at}: link {i}: bad point {q!r}")
        for f in s["scene"].get("flows", []):
            need(f.get("route") and all(r.removeprefix("-") in links for r in f["route"]), f"{at}: flow uses unknown link {f.get('route')}")
            need(f.get("kind") in kinds, f"{at}: flow kind '{f.get('kind')}' not in legend")
        if len(errs) > before:
            continue
        warns += [f"{lid}: {at}: block '{p}' covers '{q}'" for p, q in block_hits(s["scene"])]
        b = text_boxes(s["scene"])
        for i, (na, p) in enumerate(b):
            for nb, q in b[i + 1:]:
                if min(p[2], q[2]) - max(p[0], q[0]) > 4 and min(p[3], q[3]) - max(p[1], q[1]) > 4:
                    warns.append(f"{lid}: {at}: '{na}' overlaps '{nb}'")
    return errs, warns


def build(d):
    course, errs, warns, seen = json.loads((d / "course.json").read_text("utf8")), [], [], set()
    for k in ("id", "title", "modules"):
        if not course.get(k):
            return None, [f"course.json: missing '{k}'"], []
    for m in course["modules"]:
        if m.get("color") not in COLORS:
            errs.append(f"module '{m.get('title')}': color must be one of {sorted(COLORS)}")
        for l in m["lessons"]:
            if l["id"] in seen:
                errs.append(f"duplicate lesson id '{l['id']}'")
            seen.add(l["id"])
            f = d / "lessons" / f"{l['id']}.json"
            if not f.exists():
                warns.append(f"{l['id']}: not written yet, shown as 'soon'")
                continue
            try:
                lesson = json.loads(f.read_text("utf8"))
            except json.JSONDecodeError as e:
                errs.append(f"{f.name}: invalid JSON: {e}")
                continue
            e, w = check(lesson, l["id"])
            errs += e
            warns += w
            l.update({k: v for k, v in lesson.items() if k != "id"})
    if not any(l.get("steps") for m in course["modules"] for l in m["lessons"]):
        errs.append("no lesson written yet")
    if errs:
        return None, errs, warns
    data = json.dumps(course, ensure_ascii=False).replace("<", "\\u003c")
    page = (ROOT / "assets/template.html").read_text("utf8")
    return page.replace("__TITLE__", html.escape(course["title"], quote=True)).replace("__DATA__", data, 1), errs, warns


def test():
    ex = ROOT / "example"
    page, errs, warns = build(ex)
    assert page and not errs and not warns, (errs, warns)
    good = json.loads(next((ex / "lessons").glob("*.json")).read_text("utf8"))
    def broken(fn):
        l = copy.deepcopy(good); fn(l); return check(l, "t")
    assert broken(lambda l: l["steps"][0]["scene"].update(links={"z": {"from": "nope", "to": "nope"}}))[0]
    assert broken(lambda l: l["goals"][0].update(step=99))[0]
    assert broken(lambda l: l["steps"][0].update(sources=[42]))[0]
    twin = {"a": {"x": 0, "y": 0, "label": "same"}, "b": {"x": 0, "y": 0, "label": "same"}}
    assert any("overlaps" in w for w in broken(lambda l: l["steps"][0].update(scene={"entities": twin}))[1])
    with tempfile.TemporaryDirectory() as t:  # content cannot break out of the data tag
        t = Path(t); (t / "lessons").mkdir()
        (t / "course.json").write_text(json.dumps({"id": "t", "title": "T", "modules": [{"title": "M", "color": "blue", "lessons": [{"id": "a", "title": "A"}]}]}))
        evil = copy.deepcopy(good); evil["title"] = "</script><script>alert(1)"
        (t / "lessons/a.json").write_text(json.dumps(evil))
        assert "</script><script>alert" not in build(t)[0]
    print("ok")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--test":
        test(); sys.exit()
    d = Path(sys.argv[1])
    page, errs, warns = build(d)
    for w in warns: print("warn ", w)
    for e in errs: print("ERROR", e)
    if errs: sys.exit(1)
    (d / "index.html").write_text(page, "utf8")
    print(f"built {(d / 'index.html').resolve()} ({len(page) // 1024} KB, {len(warns)} warnings)")
