#!/usr/bin/env python3
"""
Tạo index.json cho kho hướng dẫn Trophy Hunter VN từ các file trong guides/.

Cách dùng (chạy ở thư mục gốc của repo):
    python tools/build_index.py

Mỗi lần thêm/sửa file trong guides/, chạy lại script rồi commit cả index.json.
(Repo cũng có GitHub Action tự chạy script này khi đẩy lên nhánh main.)
"""
import datetime as dt
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GUIDES = ROOT / "guides"


def main() -> int:
    games, errors = [], []
    for f in sorted(GUIDES.glob("*.json")):
        try:
            g = json.loads(f.read_text(encoding="utf-8"))
            game, plat, trophies = g["game"], g.get("platinum", {}), g.get("trophies", [])
            if not game.get("id") or not game.get("title"):
                raise ValueError("thiếu game.id hoặc game.title")
            if f.stem != game["id"]:
                raise ValueError(f"tên file phải là {game['id']}.json")
            count = {k: sum(1 for t in trophies if t.get("grade") == k) for k in ("platinum", "gold", "silver", "bronze")}
            count["total"] = len(trophies)
            games.append({
                "id": game["id"],
                "title": game["title"],
                "file": f"guides/{f.name}",
                "platforms": game.get("platforms", []),
                "release_date": game.get("release_date"),
                "guide_version": game.get("guide_version"),
                "updated_at": game.get("updated_at"),
                "trophy_count": count,
                "difficulty": plat.get("difficulty"),
                "hours_estimate": plat.get("hours_estimate"),
                "has_missable": any("missable" in t.get("tags", []) for t in trophies),
                "online_required": bool(plat.get("online_required")),
                "verified": bool(game.get("verified")),
                "ai_generated": bool(game.get("ai_generated")),
                "np_communication_id": game.get("np_communication_id"),
                "aliases": game.get("aliases", []),
            })
        except Exception as e:  # noqa: BLE001
            errors.append(f"{f.name}: {e}")

    if errors:
        print("Lỗi:\n  " + "\n  ".join(errors))
        return 1

    games.sort(key=lambda x: x["title"].lower())
    index = {
        "schema_version": 1,
        "updated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "games": games,
    }
    (ROOT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"index.json: {len(games)} game")
    for x in games:
        print(f"  {x['id']:22} v{x['guide_version']}  {x['updated_at']}  {x['trophy_count']['total']} trophy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
