"""Thư viện soạn hướng dẫn: viết mỗi trophy một dòng, tự sinh JSON schema v1.

Dòng trophy:  bước | hạng | Tên trophy (tiếng Anh, đúng PSN) | Mô tả tiếng Việt | cờ
  hạng: P G S B
  cờ (phân tách bằng ~):  h (ẩn/spoiler)  c=100 (bộ đếm)  t=mẹo  g=ghi chú lỗi
                         m=hạn chót;;cách tránh (missable)  tag=story,grind,online,...
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAGS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tags.json"), encoding="utf-8"))
GRADE = {"P": "platinum", "G": "gold", "S": "silver", "B": "bronze"}


def slug(s):
    s = s.lower()
    for a, b in (("é", "e"), ("è", "e"), ("ō", "o"), ("à", "a"), ("ü", "u"), ("ö", "o"), ("ó", "o"), ("ð", "d"), ("á", "a"), ("ú", "u"), ("…", "")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def parse(lines):
    out = []
    for raw in lines.strip().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        parts = [p.strip() for p in raw.split("|")]
        step, g, name, desc = parts[:4]
        flags = parts[4] if len(parts) > 4 else ""
        t = {"id": slug(name), "name": name, "grade": GRADE[g], "hidden": False,
             "desc_vi": desc, "tags": [], "step": int(step)}
        for f in [x.strip() for x in flags.split("~") if x.strip()]:
            if f == "h":
                t["hidden"] = True
                if "story" not in t["tags"]:
                    t["tags"].append("story")
            elif f.startswith("c="):
                t["counter"] = int(f[2:].replace(".", ""))
            elif f.startswith("t="):
                t["tip_vi"] = f[2:]
            elif f.startswith("g="):
                t["glitch_vi"] = f[2:]
                t["tags"].append("glitch")
            elif f.startswith("m="):
                dl, _, how = f[2:].partition(";;")
                t["missable"] = {"deadline_vi": dl, "how_to_avoid_vi": how}
                t["tags"].append("missable")
            elif f.startswith("id="):
                t["id"] = f[3:]
            elif f.startswith("tag="):
                for x in f[4:].split(","):
                    if x and x not in t["tags"]:
                        t["tags"].append(x)
            else:
                raise ValueError(f"cờ lạ '{f}' ở dòng: {raw}")
        out.append(t)
    return out


def CL(cid, title, trophies, text, note=None, expect=None):
    """Checklist sưu tầm. text: dòng '## Tên nhóm' mở nhóm mới; dòng vật phẩm 'Tên | Gợi ý vị trí | cờ'.
    cờ: m (có thể bỏ lỡ), v=videoId@giây (video hướng dẫn đúng đoạn)."""
    groups, n = [], 0
    for raw in text.strip().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#") and not raw.startswith("##"):
            continue
        if raw.startswith("##"):
            groups.append({"title_vi": raw[2:].strip(), "items": []})
            continue
        if not groups:
            groups.append({"title_vi": "", "items": []})
        parts = [x.strip() for x in raw.split("|")]
        n += 1
        it = {"id": str(n), "name": parts[0]}
        if len(parts) > 1 and parts[1]:
            it["hint_vi"] = parts[1]
        for f in [x.strip() for x in (parts[2] if len(parts) > 2 else "").split("~") if x.strip()]:
            if f == "m":
                it["missable"] = True
            elif f.startswith("v="):
                vid, _, start = f[2:].partition("@")
                it["video"] = {"id": vid, "start": int(start or 0)}
            else:
                raise ValueError(f"cờ checklist lạ '{f}' ở: {raw}")
        groups[-1]["items"].append(it)
    if expect:
        assert n == expect, f"checklist {cid}: {n} món, cần {expect}"
    c = {"id": cid, "title_vi": title, "trophies": list(trophies), "groups": groups}
    if note:
        c["note_vi"] = note
    return c


def build(gid, title, release, plat, steps, trophies_text, refs, platforms=("PS5",), aliases=(),
          expect=None, updated="2026-12-05", version="0.1", checklists=()):
    trophies = parse(trophies_text)
    ids = [t["id"] for t in trophies]
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"{gid}: trùng id {dup}"
    step_ids = {s["id"] for s in steps}
    for t in trophies:
        assert t["step"] in step_ids, f"{gid}: {t['name']} bước {t['step']} không có"
    count = {g: sum(1 for t in trophies if t["grade"] == g) for g in ("platinum", "gold", "silver", "bronze")}
    count["total"] = len(trophies)
    if expect:
        got = (count["platinum"], count["gold"], count["silver"], count["bronze"])
        assert got == tuple(expect), f"{gid}: số trophy {got} khác {expect}"
    plat = dict(plat)
    plat.update({
        "trophy_count": count,
        "hidden_count": sum(1 for t in trophies if t["hidden"]),
        "difficulty_source": "tham_khao",
        "has_missable": any("missable" in t["tags"] for t in trophies),
        "has_glitch": any("glitch" in t["tags"] for t in trophies),
    })
    steps = [dict(s, trophies=[t["id"] for t in trophies if t["step"] == s["id"]]) for s in steps]
    g = {
        "schema_version": 1,
        "game": {
            "id": gid, "title": title, "platforms": list(platforms), "np_communication_id": None,
            "release_date": release, "guide_version": version, "updated_at": updated,
            "authors": ["Trophy Hunter VN"], "verified": False, "references": refs,
            "aliases": list(aliases),
        },
        "platinum": plat,
        "tags": TAGS,
        "steps": steps,
        "trophies": trophies,
    }
    tids = {t["id"] for t in trophies}
    for c in checklists:
        for x in c["trophies"]:
            assert x in tids, f"{gid}: checklist {c['id']} trỏ tới trophy lạ {x}"
    if checklists:
        g["checklists"] = list(checklists)
    path = os.path.join(ROOT, "guides", f"{gid}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
    print(f"{gid:28} {count}")


def S(i, title, note):
    return {"id": i, "title_vi": title, "note_vi": note}


def P(diff, hours, plays, online, diffreq, summary, warnings=()):
    assert isinstance(diff, int) and isinstance(hours, int), "độ khó và số giờ phải là số nguyên (app bản cũ chỉ đọc số nguyên)"
    return {"difficulty": diff, "hours_estimate": hours, "min_playthroughs": plays, "online_required": online,
            "difficulty_setting_required": diffreq, "summary_vi": summary, "warnings_vi": list(warnings)}
