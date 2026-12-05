"""Checklist sưu tầm đợt C: Astro Bot (theo màn, tích khi màn đã 100%)."""
from guidelib import CL

NOTE = ("Tích khi màn đã đủ 100% bot và mảnh ghép (rê vào màn trên bản đồ để xem còn thiếu gì). "
        "Không có gì bỏ lỡ, chơi lại được mọi màn; mua vệ tinh ở đầu màn để hiện vị trí sưu tầm.")


def nebula(cid, title, trophy, levels):
    lines = []
    for grp, names in levels:
        lines.append(f"## {grp}")
        for n in names:
            lines.append(n)
    return CL(cid, title, [trophy] if trophy else [], "\n".join(lines), note=NOTE)


BOSS = " | Màn boss"
CH = " | Màn thử thách"
SEC = " | Màn ẩn (mở bằng lối Lost Galaxy hoặc sau boss)"

AB_ALL = [
    nebula("gorilla", "Gorilla Nebula", "monkey_see_monkey_rescue", [
        ("Màn chính", ["Sky Garden", "Az-Tech Trail", "Creamy Canyon", "Construction Derby", "Mighty Chewy" + BOSS]),
        ("Màn phụ", ["Apes on the Loose" + SEC, "Rolling Star Sola" + CH, "Retro Rampage 1" + CH, "Crumble Rumble 1" + CH]),
    ]),
    nebula("tentacle", "Tentacle System", "tentacular_spectacular", [
        ("Màn chính", ["Go-Go Archipelago!", "Downsize Surprise", "Trunk of Funk", "Wormy Passage", "Wako Tako" + BOSS]),
        ("Màn phụ", ["Bot of War" + SEC, "Lost Triangle Void" + SEC, "Cut 'N Grind" + CH, "Dashing Dillo" + CH,
                     "Fragile Frenzy" + CH, "Pumpkin Peril" + CH, "Retro Rampage 2" + CH, "Crumble Rumble 2" + CH]),
    ]),
    nebula("serpent", "Serpent Starway", "fangs_very_much", [
        ("Màn chính", ["Slo-Mo Casino", "Bathhouse Battle", "Free Big Brother!", "Trapped in Time", "Lady Venomara" + BOSS]),
        ("Màn phụ", ["Dude Raiding" + SEC, "Lost Circle Void" + SEC, "Rolling Rampage" + CH, "Swinging Sentries" + CH,
                     "Magnetic Mayhem" + CH, "Ropeway Rally" + CH, "Rolling Star Luna" + CH, "Retro Rampage 3" + CH,
                     "Crumble Rumble 3" + CH]),
    ]),
    nebula("camo", "Camo Cosmos", "nowhere_to_hide", [
        ("Màn chính", ["Hieroglitch Pyramid", "Bubbling Under", "Balloon Breeze", "Spooky Time", "Mecha Leon" + BOSS]),
        ("Màn phụ", ["Going Loco" + SEC, "Lost Square Void" + SEC, "Splashing Sprint" + CH, "Vertical Velocity" + CH,
                     "Follow the Light" + CH, "Boing! Bonanza" + CH, "Retro Rampage 4" + CH, "Crumble Rumble 4" + CH]),
    ]),
    nebula("feather", "Feather Cluster", "back_to_the_nest", [
        ("Màn chính", ["Djinny of the Lamp", "Frozen Meal", "Luna Sola", "Cannon Brawl", "Orbital Blitz", "Falcon McFly" + BOSS]),
        ("Màn phụ", ["Machine Learning" + SEC, "Lost Cross Void" + SEC, "Birdy Barrage" + CH, "Shocking Behavior" + CH,
                     "Slowdown Showdown" + CH, "To The Beat!" + CH, "Djinny's Revenge" + CH, "Retro Rampage 5" + CH,
                     "Crumble Rumble 5" + CH]),
    ]),
    nebula("lost_galaxy", "Lost Galaxy (màn bí mật)", "lost_and_found", [
        ("10 màn bí mật", ["Fan Club", "Funky Fungi", "Light Bulb Limbo", "Boxel Bust-Up", "Furnace Fever", "Ghouls & Bots",
                           "Rocket Pull Power!", "Danger Dojo", "High-Suction Hero", "Turtles in Trash"]),
        ("Màn cuối", ["Final Encore | Mở sau khi xong 10 màn bí mật"]),
    ]),
    nebula("deja_vu", "Déjà Vu Dimension & Crash Site", None, [
        ("Déjà Vu Dimension", ["PlaySquadron Go!", "Space Bully Nebulax", "Credits Clash"]),
        ("Crash Site", ["Crash Site | Khu trung tâm: bot và mảnh ghép rải rác", "Great Master Challenge | Thử thách cuối"]),
    ]),
]
