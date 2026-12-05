#!/usr/bin/env python3
"""Sinh file hướng dẫn JSON (schema v1) cho nhóm game 1. Mô tả tiếng Việt tự soạn."""
import json, re, sys, os

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
os.makedirs(OUT, exist_ok=True)
TODAY = "2026-12-05"

TAGS = json.load(open(os.path.join(os.path.dirname(__file__), "tags.json")))


def slug(s):
    s = s.lower().replace("é", "e").replace("ō", "o").replace("à", "a")
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def T(name, grade, step, desc, tags=(), counter=None, hidden=False, miss=None, tip=None, glitch=None):
    t = {"id": slug(name), "name": name, "grade": grade, "hidden": hidden,
         "desc_vi": desc, "tags": list(tags), "step": step}
    if counter:
        t["counter"] = counter
    if tip:
        t["tip_vi"] = tip
    if miss:
        if "missable" not in t["tags"]:
            t["tags"].append("missable")
        t["missable"] = {"deadline_vi": miss[0], "how_to_avoid_vi": miss[1]}
    if glitch:
        if "glitch" not in t["tags"]:
            t["tags"].append("glitch")
        t["glitch_vi"] = glitch
    return t


def build(gid, title, release, plat, steps, trophies, refs, hidden_note=None):
    ids = [t["id"] for t in trophies]
    assert len(ids) == len(set(ids)), f"{gid}: trùng id"
    step_ids = {s["id"] for s in steps}
    for t in trophies:
        assert t["step"] in step_ids, f"{gid}: {t['name']} bước sai"
    count = {g: sum(1 for t in trophies if t["grade"] == g) for g in ("platinum", "gold", "silver", "bronze")}
    count["total"] = len(trophies)
    plat = dict(plat)
    plat.update({
        "trophy_count": count,
        "hidden_count": sum(1 for t in trophies if t["hidden"]),
        "difficulty_source": "tham_khao",
        "has_missable": any("missable" in t["tags"] for t in trophies),
        "has_glitch": any("glitch" in t["tags"] for t in trophies),
    })
    for s in steps:
        s["trophies"] = [t["id"] for t in trophies if t["step"] == s["id"]]
    g = {
        "schema_version": 1,
        "game": {
            "id": gid, "title": title, "platforms": ["PS5"], "np_communication_id": None,
            "release_date": release, "guide_version": "0.1", "updated_at": TODAY,
            "authors": ["Trophy Hunter VN"], "verified": False, "references": refs,
        },
        "platinum": plat,
        "tags": TAGS,
        "steps": steps,
        "trophies": trophies,
    }
    if hidden_note:
        g["hidden_trophies_note_vi"] = hidden_note
    path = os.path.join(OUT, f"{gid}.json")
    json.dump(g, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{path}: {count}")
    return count


P, G, S, B = "platinum", "gold", "silver", "bronze"
REPLAY = "Lỡ thì chơi lại nhiệm vụ bằng Mission Select (giường trong Nightmare Cabin)."

# =================================================================== WOLVERINE
wol_steps = [
    {"id": 1, "title_vi": "Cốt truyện + nhặt đồ sưu tầm",
     "note_vi": "Chơi cốt truyện, nhặt hết 102 món: 68 thùng vật liệu, 20 chai whisky, 14 Nightmare Door. Làm luôn các trophy gắn với nhiệm vụ khi đi qua."},
    {"id": 2, "title_vi": "Nightmare Trials",
     "note_vi": "Đạt ít nhất hạng Đồng ở mọi thử thách để mở thử thách ẩn thứ 15, sau đó lần theo mùi hương bên ngoài để mở ký ức ẩn."},
    {"id": 3, "title_vi": "Dọn dẹp",
     "note_vi": "Chơi lại các nhiệm vụ đông địch để cày XP lên cấp 36 và các bộ đếm hạ địch."},
]
story = lambda n, g, d: T(n, g, 1, d, ["story"], hidden=True)
wol = [
    T("I'm The Best There Is", P, 3, "Mở khóa tất cả trophy còn lại."),
    story("Hot Head", B, "Lên Rage cấp 3 – tự có trong nhiệm vụ A Debt Repaid."),
    story("Omega Dead", S, "Hạ Omega Red trong cốt truyện."),
    story("Road Rage", B, "Hoàn thành màn rượt đuổi trên cao tốc Canada."),
    story("Hell Raisers", B, "Phá hủy nhà máy lọc dầu trong cốt truyện."),
    story("Berserker Unleashed", B, "Lần đầu vào trạng thái Berserker Rage."),
    story("Kicked the Bucket", S, "Hạ nguyên mẫu Sentinel trong cốt truyện."),
    story("A Firm Handshake", B, "Chạm trán nhóm The Hand lần đầu."),
    story("Crash Course", B, "Sống sót sau vụ rơi máy bay."),
    story("Careful What You Wish For", B, "Giải cứu Walter trong cốt truyện."),
    story("Struck Dead", S, "Hạ Deathstrike trong cốt truyện."),
    story("The Monster In Me", B, "Vượt qua cỗ máy Helix trong cốt truyện."),
    story("Undercover", B, "Cải trang thành Patch – đầu nhiệm vụ Roll The Dice."),
    story("A Previous Life", B, "Biết được sự thật về quá khứ của Logan."),
    story("Had To Put Him Down", S, "Hạ Sabretooth trong cốt truyện."),
    story("Small Mercies", B, "Trả tự do cho Walter trong cốt truyện."),
    story("A Sinister End", S, "Hạ Essex – trận cuối."),
    T("One More Story", G, 1, "Phá đảo cốt truyện chính.", ["story"], hidden=True),
    T("Suit Up", B, 1, "Chế tạo bộ đồ đầu tiên – có hướng dẫn ở Canada.", ["story"]),
    T("Waking Nightmare", B, 1, "Tìm thấy một Nightmare Door ngoài thế giới – tự có ở cửa thứ hai.", ["story"]),
    T("Ground Control", B, 1, "Đẩy 3 địch ra khỏi máy bay.",
      tip="Nhiệm vụ Jetlag (Nhật Bản): đánh địch đứng gần lỗ thủng thân máy bay để gió hút ra. " + REPLAY),
    T("That's Cheating", B, 1, "Phá hết máy gắp thú để giải cứu thú bông.",
      tip="Nhiệm vụ In the Shadows: sau trận đánh trong khu trò chơi, đánh vỡ tất cả máy gắp thú. " + REPLAY),
    T("Poseidon's Kiss", B, 1, "Bấm vào bồn cầu 'hôn' trong nhà vệ sinh quán bar Tokyo.",
      tip="Nhiệm vụ Get Angry: vào nhà vệ sinh quán Sleepy Kiss, tương tác với khuôn mặt trên tường. " + REPLAY),
    T("Saturn Slam", B, 1, "Thả mô hình sao Thổ đè lên The Hand.",
      tip="Nhiệm vụ We Were Wrong (Nhật Bản): chém đứt dây treo mô hình hành tinh khi có địch bên dưới. " + REPLAY),
    T("Harmer's Market", B, 1, "Phá hết sạp hàng trong trận đánh Sabretooth.",
      tip="Nhiệm vụ Red Right Hand: vừa vào trận là chém hết các sạp ở chợ. " + REPLAY),
    T("Shish Kebab", B, 1, "Đẩy địch đâm vào vật nhọn trong môi trường.",
      tip="Dễ nhất: đá địch vào càng xe nâng trong nhiệm vụ The One That Got Away (Canada)."),
    T("Greased", B, 1, "Đọc nhật ký của Callisto trong gara ở Vancouver.",
      tip="Nhiệm vụ The One That Got Away: phá các tấm biển 'Do not enter' trong khu công nghiệp rồi đọc nhật ký. " + REPLAY),
    T("Recycled", B, 1, "Hạ một Reaver bằng kim loại nóng chảy.",
      tip="Nhiệm vụ Raise Some Hell: đá Reaver vào thùng kim loại nóng chảy. Có người báo phải đẩy loại Reaver hai lưỡi vào hố dung nham tròn mới nhận."),
    T("Crate Collector", S, 1, "Nhặt đủ thùng vật liệu.", ["grind"], counter=68),
    T("But a Dram", B, 1, "Nhặt chai whisky đầu tiên."),
    T("Full Barrel", S, 1, "Nhặt đủ chai whisky.", counter=20),
    T("Pathways of the Mind", S, 1, "Tìm tất cả Nightmare Door.", counter=14),
    T("Adamantium Armory", G, 1, "Chế tạo đủ bộ đồ để nâng tối đa máu.", ["grind"], counter=20,
      tip="Cần 20 bộ đồ thường, vật liệu lấy từ 68 thùng. Bộ đồ DLC của bản Deluxe không được tính."),
    T("Secondary Mutations", G, 1, "Đạt Adaptation cấp 10.",
      tip="Lên cấp nhờ Nightmare Door và chai whisky; khoảng 15/20 chai và 10/14 cửa là đủ."),
    T("Adamantium Dreams", B, 2, "Đạt hạng Adamantium ở một Nightmare Trial bất kỳ."),
    T("Repressed Memories", G, 2, "Mở ký ức ẩn trong Nightmare Trials.", hidden=True,
      tip="Tìm đủ 14 cửa và đạt hạng Đồng mọi thử thách, rồi đạt Đồng ở thử thách ẩn 'Best There Is'."),
    T("Ultimate Predator", S, 3, "Đạt cấp nhân vật 36.", ["grind"], counter=36,
      tip="Phá đảo thường được cấp 34–36; thiếu thì chơi lại nhiệm vụ đông địch."),
    T("Cut Just As Deep", B, 3, "Hạ 100 địch bằng Helix Claws.", ["grind"], counter=100,
      tip="Helix Claws mở cuối nhiệm vụ Death Comes to Death – dùng thường xuyên."),
    T("Cache Crusher", B, 3, "Phá 100 rương XP.", counter=100),
    T("Parry Perfected", B, 3, "Đỡ đòn (parry) 500 lần.", ["grind"], counter=500,
      tip="Bấm L1 khi đòn đánh phát sáng xanh; thường tự có khi chơi xong cốt truyện."),
    T("Spiral Cut", B, 3, "Hạ 75 địch bằng Tornado Spin.", counter=75,
      tip="Đòn kết liễu phải là Tornado Spin."),
    T("Blindsided", B, 3, "Ám sát 10 địch đang bị Jean làm mù.", counter=10,
      tip="Kỹ năng của Jean mở cuối nhiệm vụ We Were Wrong; cày ở nhiệm vụ Hell Followed With Him."),
]
build("marvels_wolverine", "Marvel's Wolverine", "2026-09-15", {
    "difficulty": 2, "hours_estimate": 18, "min_playthroughs": 1, "online_required": False,
    "difficulty_setting_required": False,
    "summary_vi": "Platinum dễ, chỉ cần một lần chơi, không có trophy độ khó và không có gì bỏ lỡ được – mọi nhiệm vụ chơi lại được ở Nightmare Cabin. Phần chính là nhặt đủ đồ sưu tầm.",
    "warnings_vi": ["Bộ đồ DLC (bản Deluxe) không tính vào trophy chế tạo 20 bộ đồ."],
}, wol_steps, wol, ["https://www.powerpyx.com/marvels-wolverine-trophy-guide-roadmap/"])

# =================================================================== RE REQUIEM
req_steps = [
    {"id": 1, "title_vi": "Lần 1: Casual + toàn bộ sưu tầm",
     "note_vi": "Khoảng 10–15 giờ. Không có chọn chương: tạo save tay ở đầu mỗi khu vực (có 12 ô save). Làm hết trophy gắn với địa điểm khi đi qua."},
    {"id": 2, "title_vi": "Lần 2: Speedrun Casual",
     "note_vi": "Phá đảo dưới 4 giờ, KHÔNG dùng thảo dược/thuốc tiêm và KHÔNG nhặt Blood Collector. Ba trophy vàng/bạc cùng lúc."},
    {"id": 3, "title_vi": "Lần 3: Insanity",
     "note_vi": "Mua đạn vô hạn và súng RPG từ lần trước để qua nhanh (~3 giờ). Trophy độ khó cộng dồn: Insanity cho luôn Modern và Classic."},
    {"id": 4, "title_vi": "Mua phần thưởng & kết thúc",
     "note_vi": "Dùng điểm mua và xem toàn bộ concept art và mô hình trong Bonus Menu."},
]
st = lambda n, d: T(n, B, 1, d, ["story"], hidden=True)
req = [
    T("Requiem", P, 4, "Mở khóa tất cả trophy còn lại."),
    st("Déjà vu", "Chứng kiến dịch bùng phát ở Wrenwood."),
    st("Descent Into Darkness", "Xuống được tầng hầm trung tâm chăm sóc."),
    st("It's Been a Long Night", "Tới sân trong của trung tâm chăm sóc."),
    st("A Harsh Reality", "Thoát khỏi trung tâm chăm sóc."),
    st("Going Down?", "Xuống mặt đất bằng thang treo."),
    st("The Hero Returns", "Tới đồn cảnh sát R.P.D."),
    st("I Remember That, Too", "Hạ Super Tyrant."),
    st("Umbrella's Legacy", "Tìm thấy ARK."),
    st("The Final Mission", "Bắt đầu khám phá tầng dưới ARK."),
    T("Hope and Requiem", B, 1, "Phá đảo bằng kết thúc giải phóng Elpis.", ["story"], hidden=True,
      miss=("Lựa chọn cuối game", "Chọn 'Release Elpis' ở cảnh cuối. Save tay trước đoạn kết.")),
    T("Rookie Agent", B, 1, "Phá đảo ở độ khó Casual (hoặc cao hơn)."),
    T("Rising Agent", B, 3, "Phá đảo ở Standard (Modern) trở lên.", ["difficulty"]),
    T("Resolute Agent", S, 3, "Phá đảo ở Standard (Classic) trở lên.", ["difficulty"]),
    T("Remarkable Agent", G, 3, "Phá đảo ở độ khó Insanity.", ["difficulty"],
      tip="Insanity mở sau lần phá đảo đầu. Mua đạn vô hạn + RPG trước khi chơi."),
    T("Out of Sight, Out of Mind", B, 1, "Cất đồ vào hòm đồ khi chơi Grace.",
      miss=("Phần của Grace", "Dùng hòm đồ ở phòng save đầu tiên của trung tâm chăm sóc.")),
    T("The Ol' Fashioned Way", B, 3, "Save ở máy đánh chữ bằng ruy băng mực.",
      tip="Chỉ có ruy băng mực ở Standard Classic hoặc Insanity – làm trong lần 3."),
    T("Like Mother, Like Daughter", B, 1, "Mở ngăn kéo khóa bằng đồ mở khóa.",
      miss=("Trung tâm chăm sóc (Grace)", "Dùng lockpick lên ngăn kéo khóa đầu tiên gặp được.")),
    T("Fatal Dose", B, 1, "Hạ zombie bằng ống tiêm tan máu.",
      miss=("Cánh Đông trung tâm chăm sóc", "Lẻn ra sau lưng zombie và dùng ống tiêm.")),
    T("Science!", B, 1, "Mở công thức chế tạo bằng máy phân tích.",
      miss=("Phòng thí nghiệm máu (Grace)", "Giải câu đố máy Analyzer.")),
    T("The Power of Blood", B, 1, "Chế tạo đồ bằng Blood Collector.",
      tip="Chỉ làm ở lần 1 – lần speedrun không được nhặt Blood Collector."),
    T("Blood! More Blood!", B, 1, "Dùng 300 mẫu máu nhiễm để chế tạo.", counter=300,
      tip="Cộng dồn; thiếu thì cày bằng cách load lại save."),
    T("Bring Out the Big Guns", B, 1, "Bắn choáng 'The Girl' bằng súng Requiem.",
      miss=("Nhà máy xử lý nước", "Bắn cô ta trong lúc bật các cầu dao điện.")),
    T("The Hunt Begins", B, 1, "Phá một tượng Mr. Raccoon."),
    T("Untouchable", B, 1, "Đỡ đòn (parry) một đòn của địch.",
      tip="Chơi Leon có rìu, bấm L1 ngay trước khi bị đánh."),
    T("Can I Borrow This?", B, 1, "Ném vũ khí địch đánh rơi.",
      tip="Chơi Leon, nhặt vũ khí cận chiến rơi ra rồi ném – cơ hội đầu ở Wrenwood."),
    T("Chop Chop", B, 1, "Kết liễu zombie bằng rìu 3 lần.", counter=3),
    T("Retail Therapy", B, 1, "Mua đồ ở hộp tiếp tế.",
      tip="Lần đầu có ở điểm save Central Camp (Leon)."),
    T("Tailor Made", B, 1, "Nâng cấp một vũ khí.",
      tip="Gắn Compensator (trong tủ trên gác) vào súng lục của Leon."),
    T("Road Rage", B, 1, "Chặn một đòn tấn công của Victor trên cao tốc.",
      miss=("Đoạn chạy mô tô", "Bắn Victor khi hiện mũi tên đỏ.")),
    T("Master Craftsman", B, 1, "Chế tạo mọi món có thể với Leon.", counter=9,
      miss=("Trung tâm Raccoon City (Leon)", "Chế đủ 9 công thức trước khi rời khu vực.")),
    T("Bang For Your Buck", B, 1, "Một phát súng Requiem xuyên trúng 3 địch.",
      tip="Dụ 3 zombie xếp hàng trong hành lang hẹp rồi bắn."),
    T("Cat Got Your Tongue?", B, 1, "Chặt lưỡi Licker β2 bằng rìu.",
      miss=("ARK (Leon)", "Bấm L1 phản đòn đúng lúc Licker phóng lưỡi.")),
    T("Order Up!", B, 1, "Hạ đầu bếp ở trung tâm chăm sóc.",
      miss=("Nhà bếp trung tâm chăm sóc", "Hạ gã đầu bếp, bằng Grace hay Leon đều được.")),
    T("Deadly Duet", B, 1, "Hạ hai ca sĩ zombie trong cốt truyện.",
      miss=("Bar & Lounge và Phòng hội nghị", "Hạ cả hai zombie đang hát – mỗi chỗ một con.")),
    T("Grace and Goliath", B, 1, "Hạ một Chunk khi chơi Grace.",
      miss=("Cánh Đông (Grace)", "Con Chunk xuất hiện sau khi có vòng tay ID cấp 1.")),
    T("Internal Dispute", B, 1, "Khiến zombie này tấn công zombie khác.",
      miss=("Phòng chờ khu bệnh (Grace)", "Ném chai thu hút zombie mù lao vào con khác.")),
    T("Seasoned Pro", B, 1, "Hạ tổng cộng 300 địch.", ["grind"], counter=300),
    T("Not Today, Buds!", B, 1, "Diệt hết mầm Plant 43.", counter=9,
      miss=("Raccoon City sau trận Super Tyrant (Leon)", "Tìm đủ 9 mầm cây trước khi đi tiếp.")),
    T("No Safe is Safe", B, 1, "Mở mọi két sắt.", counter=5,
      miss=("Các khu của Grace", "Cả 5 két đều ở phần chơi Grace – xem mã trong hướng dẫn sưu tầm.")),
    T("Crate Expectations", B, 1, "Mở mọi thùng BSAA.", counter=3,
      miss=("Đông Raccoon City (Leon)", "Cả 3 thùng đều ở khu này.")),
    T("Case Closed", B, 1, "Đọc mọi tài liệu cốt truyện.", ["grind"], counter=75,
      miss=("Toàn game", "Theo dõi số tài liệu trong menu Files; thiếu ở khu nào thì load save đầu khu đó.")),
    T("You Little Rascal!", B, 1, "Phá hết tượng Mr. Raccoon.", counter=25,
      miss=("Toàn game", "Đánh hoặc bắn tượng khi thấy; giữ save đầu mỗi khu để quay lại.")),
    T("Speed Demon", S, 2, "Phá đảo (giải phóng Elpis) trong vòng 4 giờ.",
      tip="Chơi Casual ở lần 2, bỏ qua sưu tầm."),
    T("Credit Where Credit Is Due", S, 2, "Kiếm tổng 200.000 điểm.", counter=200000,
      tip="Cộng dồn, thường tự có trong lần chơi thứ hai."),
    T("Bloodlust", S, 1, "Thu thập tổng 5.000 mẫu máu nhiễm.", ["grind"], counter=5000,
      tip="Cày bằng túi truyền máu (Transfusion Bag) rồi load lại save."),
    T("Model Mania", S, 4, "Xem tất cả mô hình.", counter=44,
      tip="Để cuối cùng, sau Insanity, khi đã đủ điểm."),
    T("Curator", S, 4, "Xem tất cả concept art.", counter=56,
      tip="Để cuối cùng, sau Insanity, khi đã đủ điểm."),
    T("Never Touch the Stuff", G, 2, "Phá đảo không dùng thảo dược hay thuốc tiêm.",
      tip="Làm cùng lần speedrun. Lỡ dùng một lần là hỏng cả lượt."),
    T("Minimalist", G, 2, "Phá đảo mà Grace không dùng Blood Collector.",
      tip="Trong lần speedrun, đừng nhặt Blood Collector ở phòng thí nghiệm máu."),
]
build("re_requiem", "Resident Evil Requiem", "2026-02-27", {
    "difficulty": 4, "hours_estimate": 20, "min_playthroughs": 2, "online_required": False,
    "difficulty_setting_required": True,
    "summary_vi": "Một trong những Platinum Resident Evil dễ nhất, nhưng gần như mọi trophy không phải cốt truyện đều có thể bỏ lỡ vì không có chọn chương. Cần ít nhất 2 lần chơi (khuyên 3): sưu tầm, speedrun, và Insanity.",
    "warnings_vi": [
        "Không có chọn chương và không tự do khám phá sau khi phá đảo – luôn giữ save tay ở đầu mỗi khu vực.",
        "Lần speedrun: không hồi máu, không nhặt Blood Collector, dưới 4 giờ.",
    ],
}, req_steps, req, ["https://www.powerpyx.com/resident-evil-requiem-trophy-guide-roadmap/"])

# =================================================================== 007
b_steps = [
    {"id": 1, "title_vi": "Cốt truyện + sưu tầm + trophy chiến đấu",
     "note_vi": "Khoảng 20 giờ. Nhặt đủ 92 món sưu tầm và làm các trophy chiến đấu khi gặp tình huống phù hợp. Có chọn chương sau khi phá đảo."},
    {"id": 2, "title_vi": "TacSim (cần online)",
     "note_vi": "Khoảng 30 phút: hoàn thành một Operation, một Escalation (cả 3 tầng) và lên cấp độ 3."},
]
bs = lambda n, g, d: T(n, g, 1, d, ["story"], hidden=True)
bond = [
    T("The name's Bond. James Bond", P, 2, "Mở khóa tất cả trophy còn lại."),
    bs("Icebreaker", B, "Sống sót sau vụ rơi trực thăng (chương 1)."),
    bs("From Malta with love", B, "Hoàn thành huấn luyện tân binh ở Malta."),
    bs("Shaken not stirred", B, "Hoàn thành nhiệm vụ đầu tiên ở hộp đêm."),
    bs("I expect you to die", B, "Sống sót qua vụ nổ khách sạn ở Slovakia."),
    bs("Skyfall", S, "Nhảy khỏi máy bay ở Slovakia."),
    bs("Win, lose or die", B, "Thắng buổi đấu giá (luôn thắng)."),
    bs("Nobody lives forever", B, "Tìm thấy thi thể của 009."),
    bs("Trigger Mortis", S, "Thoát khỏi cuộc phục kích."),
    bs("A hard man to kill", B, "Sống sót qua vụ ám sát."),
    bs("You only live twice", S, "Hạ gã sát thủ."),
    bs("Agent under fire", B, "Trốn thoát bằng xe rác."),
    bs("All time high", B, "Đột nhập căn penthouse của Nicholas Webb."),
    bs("No time to die", S, "Trốn thoát bằng trực thăng."),
    bs("Double or die", B, "Cứu Theresa Lorca."),
    bs("You know my name", S, "Hạ Damien Webb."),
    bs("Solo", B, "Rời MI6, trở thành điệp viên tự do."),
    bs("The writing is on the wall", S, "Bắt được Isola."),
    T("For king and country", G, 1, "Bảo vệ MI6 – phá đảo cốt truyện.", ["story"], hidden=True),
    T("The world is not enough", S, 1, "Nhặt đủ bưu thiếp.", counter=10),
    T("For your eyes only", S, 1, "Mở khóa mọi hồ sơ MI6 (Intel).", counter=23),
    T("Recovered assets", S, 1, "Nhặt đủ kỷ vật (Memento).", counter=14),
    T("Casino Royale", S, 1, "Nhặt đủ lá bài.", counter=36),
    T("A legacy of spycraft", S, 1, "Tìm tất cả vật phẩm di sản.", counter=9),
    T("A collector's habit", G, 1, "Tìm tất cả đồ sưu tầm.", ["grind"], counter=92,
      tip="Nên backup save lên PS Plus trước khi nhặt món cuối mỗi loại – trophy có thể nổ trễ."),
    T("Soft landing", B, 1, "Vật địch cùng rơi qua mép vực.",
      tip="Giữ R2 vào địch đứng sát mép đến khi cả hai cùng rơi. Có chỗ dễ ở chương 5."),
    T("Sleight of hand", B, 1, "Bắn rơi vũ khí trên tay địch.",
      tip="Bắn vào tay cầm súng khi địch đang ngắm (học ở huấn luyện chương 3)."),
    T("Positively shocking", B, 1, "Khiến địch bắn súng điện trúng đồng đội.",
      tip="Giữ R2 kéo một tên vào đường bắn của tên cầm súng điện – phòng giặt chương 8."),
    T("Short fuse", B, 1, "Bắn địch ngay lúc hắn đang ném lựu đạn.",
      tip="Chỗ dễ: phục kích chương 10, triển lãm Webb chương 11."),
    T("He'll live", B, 1, "Hạ gục địch bằng cách bắn vào chân.",
      tip="Phát cuối cùng phải trúng chân."),
    T("Firestarter", B, 1, "Đẩy địch vào bình chữa cháy.",
      tip="Giữ R2 đẩy địch vào bình trên tường – phòng giặt chương 8."),
    T("Damp squib", B, 1, "Hack lựu đạn trước khi nổ.",
      tip="Giữ L1 mở Q-Watch nhắm vào lựu đạn vừa ném. Chỗ dễ: chương 10, 11."),
    T("Disarming personality", B, 1, "Tước vũ khí địch bằng tia laser.",
      tip="Trang bị Laser Strap (từ chương 9), cần pin xanh, bắn địch đang ngắm."),
    T("Always have an exit plan", B, 1, "Dùng gadget để thoát một cuộc đối đầu.",
      tip="Khi bị chất vấn, giữ L1 và dùng gadget gây xao nhãng (mở ở chương 4)."),
    T("What if…?", S, 2, "Hoàn thành một Operation trong TacSim.", ["online"],
      tip="Mở sau cốt truyện, Operation đầu mất khoảng 3 phút."),
    T("A change of pace", S, 2, "Hoàn thành một Escalation trong TacSim.", ["online"],
      tip="Escalation mở sau chương 6, khoảng 1 phút."),
    T("Keep moving forward", S, 2, "Đạt cấp độ thông hành 3.", ["online"], counter=3,
      tip="Kiếm XP trong TacSim; trophy có thể nổ trễ ở lần lên cấp sau."),
    T("The readiness is all", G, 2, "Vượt tầng 3 của một Escalation trong TacSim.", ["online"],
      tip="Chơi tiếp cả 3 tầng của Escalation đầu tiên, mỗi tầng khoảng 1 phút."),
]
build("007_first_light", "007 First Light", "2026-05-27", {
    "difficulty": 2, "hours_estimate": 20, "min_playthroughs": 1, "online_required": True,
    "difficulty_setting_required": False,
    "summary_vi": "Platinum dễ, một lần chơi, không có trophy bỏ lỡ được (có chọn chương). Độ khó không ảnh hưởng – chơi Novice cũng được. Phần lớn là 92 món sưu tầm và vài trophy chiến đấu; 5 trophy TacSim cần mạng nhưng chỉ mất khoảng 30 phút.",
    "warnings_vi": [
        "Không có save tay, chỉ một autosave – dùng hồ sơ (profile) khác nếu muốn chơi lại từ đầu.",
        "Backup save lên PS Plus trước món sưu tầm cuối mỗi loại phòng trophy không nổ.",
    ],
}, b_steps, bond, ["https://www.powerpyx.com/007-first-light-trophy-guide-roadmap/"])

# =================================================================== CRIMSON DESERT
cd_steps = [
    {"id": 1, "title_vi": "Chuẩn bị & mở bản đồ",
     "note_vi": "Gõ 8 chuông để xóa sương mù, kích hoạt điểm dịch chuyển, nâng cấp trang bị và nhặt 141 Sealed Abyss Artifact – đây là thứ mở khóa các thử thách (Challenges)."},
    {"id": 2, "title_vi": "Cốt truyện + thử thách (ưu tiên missable)",
     "note_vi": "Đi cốt truyện, làm thử thách trong Journal > Challenges ngay khi mở được, đặc biệt 5 nhóm có thể bỏ lỡ."},
    {"id": 3, "title_vi": "Chuyển trại Greymane về Pailune",
     "note_vi": "Sau chương 7: làm 6 chuyến tái thiết Pailune và hoàn thành nhiệm vụ Greymane."},
    {"id": 4, "title_vi": "Dọn thử thách & nhiệm vụ còn lại",
     "note_vi": "Phần dài nhất (hàng trăm giờ): khám phá, câu đố, mini game, thành thạo vũ khí, và các nhiệm vụ chính còn lại."},
]
CD_MISS = "Chưa rõ mốc chính xác – làm ngay khi thử thách mở khóa."
cd = [
    T("Pywel Legend", P, 4, "Mở khóa tất cả trophy còn lại."),
    T("Novice Adventurer", B, 2, "Hoàn thành chương 1 cốt truyện.", ["story"]),
    T("Master Camper", B, 2, "Kích hoạt trại Howling Hill (chương 3).", ["story"]),
    T("Protector of Pailune", S, 2, "Hoàn thành chương 7 cốt truyện.", ["story"]),
    T("Expert Storyteller", G, 4, "Hoàn thành mọi nhiệm vụ chính.", ["story", "grind"],
      tip="Nổ sau nhiệm vụ Epilogue đầu tiên; một trong những trophy khó nhất."),
    T("Relentless Warrior", B, 2, "Hoàn thành mọi thử thách huấn luyện.", counter=10),
    T("Battlefield Conqueror", B, 2, "Hoàn thành mọi thử thách chiến trường.", ["unconfirmed"], counter=10,
      miss=(CD_MISS, "Thử thách Battle 6 có thể bỏ lỡ – làm ngay khi có.")),
    T("Brilliant Tactician", B, 2, "Hoàn thành mọi thử thách chiến dịch (Operation).", ["unconfirmed"], counter=10,
      miss=(CD_MISS, "Operation 7 cần nhóm Jackals ở Pailune – để ý khi tiến tới phần Pailune.")),
    T("Shadowlord", B, 2, "Hoàn thành mọi thử thách 'Above the Law'.", ["unconfirmed"], counter=10,
      miss=(CD_MISS, "Thử thách Back Alley Cleanup có thể bỏ lỡ – làm sớm.")),
    T("Grand Collector of Arms", S, 2, "Hoàn thành mọi thử thách vũ khí đặc biệt.", ["unconfirmed"], counter=10,
      miss=("Bất cứ lúc nào", "Không bán hoặc làm hỏng 10 vũ khí đặc biệt.")),
    T("Unvanquished Strategist", G, 4, "Hoàn thành mọi thử thách thành thạo (Mastery).", ["grind", "unconfirmed"],
      miss=("Liên quan vũ khí đặc biệt", "Gồm thành thạo mọi loại vũ khí, vũ khí đặc biệt và ngựa – giữ lại vũ khí đặc biệt.")),
    T("Proud Returnee", S, 3, "Chuyển trại Greymane về Pailune.",
      tip="Cần xong chương 7, 6 chuyến tái thiết và chuỗi nhiệm vụ Greymane."),
    T("Lord of Honor", B, 3, "Hoàn thành mọi thử thách 'Challenges and Changes'.", counter=9),
    T("Maze Pathfinder", B, 4, "Hoàn thành mọi thử thách mê cung.", counter=4),
    T("Conqueror of Spires", B, 4, "Hoàn thành mọi thử thách tháp.", counter=8),
    T("Navigator of the Stars", B, 4, "Hoàn thành mọi thử thách chòm sao.", counter=13),
    T("Master of Swords", B, 4, "Hoàn thành mọi thử thách kiếm.", counter=6),
    T("Master of Shields", B, 4, "Hoàn thành mọi thử thách khiên.", counter=6),
    T("Master of Bows", B, 4, "Hoàn thành mọi thử thách cung.", counter=6),
    T("Master of Spears", B, 4, "Hoàn thành mọi thử thách giáo.", counter=5),
    T("Master of Two-Handed Weapons", B, 4, "Hoàn thành mọi thử thách vũ khí hai tay.", counter=6),
    T("Master of Artillery", B, 4, "Hoàn thành mọi thử thách đại bác.", counter=5),
    T("Master of Rapiers", B, 4, "Hoàn thành mọi thử thách kiếm liễu + khiên.", counter=5),
    T("Master of Firearms", B, 4, "Hoàn thành mọi thử thách súng.", counter=5),
    T("The Golden Merchant", B, 4, "Hoàn thành mọi thử thách buôn bán.", counter=5),
    T("Beast Slayer", B, 4, "Hạ toàn bộ boss 'New Power'.", counter=7),
    T("Pilgrim of Wonders", S, 4, "Tìm mọi địa điểm bí mật.", ["grind"], counter=60),
    T("Puzzle Solver", S, 4, "Giải mọi câu đố Ancient Ruins.", ["grind"], counter=37),
    T("Lightbringer", S, 4, "Hoàn thành mọi thánh điện (Sanctum).", counter=16),
    T("Tamer of Legends", S, 4, "Hoàn thành mọi thử thách ngựa.", counter=10),
    T("True Gamer", S, 4, "Hoàn thành mọi thử thách mini game.",
      tip="Gồm 5 nhóm: bắn súng, thử sức mạnh, đấu tay đôi, đua, trò chơi trí tuệ."),
    T("Ultimate Hunter", S, 4, "Hoàn thành mọi thử thách săn bắn.", counter=11),
    T("Natural Collector", S, 4, "Hoàn thành mọi thử thách đời sống.", ["grind"], counter=12,
      tip="Có các thử thách thu thập cộng dồn – làm dần trong lúc chơi."),
    T("Conqueror of the Abysses", G, 4, "Hoàn thành mọi thử thách Abyss.", ["grind"], counter=40),
    T("Expert Explorer", G, 4, "Hoàn thành mọi thử thách khám phá.", ["grind"],
      tip="Gồm 9 nhóm khám phá; một trong những trophy khó nhất."),
]
build("crimson_desert", "Crimson Desert", "2026-03-19", {
    "difficulty": 7, "hours_estimate": 250, "min_playthroughs": 1, "online_required": False,
    "difficulty_setting_required": False,
    "summary_vi": "Platinum rất dài (200–300+ giờ) và khó: boss khó, nhiều câu đố và mini game. Mọi trophy gắn với hệ thống Challenges trong Journal. Độ khó không ảnh hưởng – chơi Easy (khoảng 6/10) được. Có 5 trophy có thể bỏ lỡ.",
    "warnings_vi": [
        "Sau cốt truyện vẫn tự do khám phá nhưng KHÔNG chơi lại được nhiệm vụ.",
        "Không bán hay làm hỏng vũ khí đặc biệt.",
        "Game cập nhật thường xuyên – yêu cầu thử thách có thể thay đổi theo bản vá.",
    ],
}, cd_steps, cd, ["https://www.powerpyx.com/crimson-desert-trophy-guide-roadmap/"])

# =================================================================== GHOST OF YOTEI
gy_steps = [
    {"id": 1, "title_vi": "Cốt truyện + nhiệm vụ phụ",
     "note_vi": "Đi cốt truyện, làm nhiệm vụ phụ (tale) trên đường. Không có gì bỏ lỡ – mọi thứ làm được sau khi phá đảo."},
    {"id": 2, "title_vi": "Nhiệm vụ phụ & sensei",
     "note_vi": "Hoàn thành các chuỗi sensei (Yari, Kusarigama, Odachi…) và nhiệm vụ phụ còn lại."},
    {"id": 3, "title_vi": "Săn tiền thưởng",
     "note_vi": "Hoàn thành đủ 31 bounty – trophy khó nhất của game."},
    {"id": 4, "title_vi": "Sưu tầm & trại Yōtei Six",
     "note_vi": "Giải phóng 22 trại, nhặt đồ sưu tầm, giải câu đố. Không cần Ainu Items, Pillars of the Fallen và chỉ cần 30/61 Altar."},
    {"id": 5, "title_vi": "Kỹ năng chiến đấu & dọn dẹp",
     "note_vi": "Các trophy hành động lẻ – mua kỹ năng ở Altar rồi làm, khoảng 1 giờ."},
]
gs = lambda n, d, step=1: T(n, B, step, d, ["story"], hidden=True)
gy = [
    T("The Legendary Onryō", P, 5, "Mở khóa tất cả trophy còn lại."),
    T("The Onryō Rests", G, 1, "Phá đảo cốt truyện chính.", ["story"], hidden=True),
    gs("The Snake", "Gạch tên đầu tiên trên thắt lưng (phần mở đầu)."),
    gs("The Oni", "Hạ lãnh chúa Oni trong cốt truyện."),
    gs("The Kitsune", "Hạ tay chân do thám của Saito."),
    gs("The Dragon", "Hạ người con cả trong 'The Saito Brothers'."),
    gs("The Spider", "Hạ con trai của bạo chúa (trận Spider thứ hai)."),
    gs("The Woman Behind the Mask", "Tha mạng cho con gái chủ quán trọ."),
    gs("Twin Wolves", "Gặp lại một bóng ma từ quá khứ."),
    gs("Wrath of the Onryō", "Hồi tưởng Đêm Cây Cháy (sau trận Spider đầu)."),
    T("Master Bounty Hunter", G, 3, "Hoàn thành mọi bounty.", ["grind"], counter=31,
      tip="Trophy khó nhất. Bounty nhận ở các bảng thông báo và quán trọ."),
    T("Way of the Yari", S, 2, "Giúp sensei Takahashi bảo vệ võ đường.",
      tip="Xong 3 nhiệm vụ sensei Yari ở Ishikari Plain."),
    T("Way of the Kusarigama", S, 2, "Giúp sư phụ Enomoto đối mặt với cháu trai.",
      tip="Xong 3 nhiệm vụ sensei Kusarigama ở Teshio Ridge."),
    T("Way of the Odachi", S, 2, "Bảo vệ võ đường của sư phụ Yoshida trong trận cuối.",
      tip="Xong 2 nhiệm vụ sensei Odachi ở Tokachi Range."),
    T("Kunai Defender", B, 2, "Giúp Hana bảo vệ trang trại.", tip="Nhiệm vụ sensei 'The Winter Farms'."),
    T("Sitturaynu", B, 2, "Chia sẻ bữa ăn với huci.", tip="Xong 'The Heart of an Ainu' và 'The Load We Bear'."),
    T("Unrivaled", B, 2, "Hạ Takezo the Unrivaled trên núi Yōtei.", tip="Xong 2 Mythic Tale bắt đầu từ Takezo."),
    T("Naming a Friend", B, 2, "Đặt tên cho ngựa.", tip="Nhiệm vụ phụ 'Old Trails'."),
    T("Gift for Destruction", B, 2, "Giúp Ina chống lại toán Oni Raiders.", tip="Xong 'The Bomb Maker' và 'Fight Fire With Fire'."),
    T("From One Ghost to Another", B, 2, "Lấy thanh kiếm của một anh hùng huyền thoại.", tip="Nhiệm vụ phụ 'The Storm Blade'."),
    T("Body, Mind, and Spirit", S, 4, "Hoàn thành mọi Bamboo Strike, Shrine Climb và Hot Spring.",
      tip="Gồm 15 Bamboo Strike, 13 Shrine Climb, 16 Hot Spring."),
    T("For All Occasions", S, 4, "Sở hữu toàn bộ giáp.", counter=12,
      glitch="Có người báo bị kẹt ở 90% – chưa xác nhận. Kiểm tra lại đủ 12 bộ giáp."),
    T("For the Living", S, 4, "Giải phóng mọi trại Yōtei Six.", counter=22,
      glitch="Có báo cáo một cửa trại bị lỗi không mở – thử load lại save."),
    T("Moments of Reflection", S, 4, "Tìm 30 Altar of Reflection.", counter=30, tip="Chỉ cần 30 trên tổng 61."),
    T("Inheritance", B, 4, "Lấy bùa của cha mẹ trên đỉnh núi Yōtei.", tip="Leo Shrine núi Yōtei và cầu nguyện ở đỉnh."),
    T("Gifts for a Ghost", B, 4, "Nhặt 8 món quà dâng cho onryō.", counter=8, tip="Sau cốt truyện, lấy ở bàn thờ quà của một quán trọ."),
    T("Trickster Fox", B, 4, "Giải mọi hộp câu đố Nine Tails.", counter=12),
    T("An Artist's Eye", B, 4, "Hoàn thành mọi tranh sumi-e.", counter=15, tip="Cần 15/18 – 3 bức trong nhiệm vụ phụ không bắt buộc."),
    T("Guardian of Inari", B, 4, "Nhận Mặt nạ Cáo sau khi xong mọi Fox Den.", counter=11),
    T("Like Mother, Like Daughter", B, 4, "Học mọi bài shamisen.", counter=8),
    T("Wolves of Ezo", B, 4, "Hoàn thành mọi Wolf Den.", counter=10),
    T("Child of the Mountain", B, 4, "Giải mọi câu đố Mountain Reliquary.", counter=5),
    T("Speaking with the Land", B, 4, "Cúi chào hoặc chơi shamisen ở 10 địa điểm đặc biệt.", counter=10),
    T("Tools of a Warrior", B, 4, "Sở hữu mọi vũ khí cận chiến.", counter=5),
    T("Take Aim", B, 4, "Sở hữu mọi vũ khí tầm xa.", counter=4),
    T("Quick Draw", B, 4, "Sở hữu mọi vũ khí ném nhanh.", counter=5),
    T("Like Father, Like Daughter", B, 4, "Nâng cấp tối đa Wolf Blade.",
      tip="4 lần nâng cấp, cần kim loại, mặt nạ Oni, Shinobi Steel và kim loại hiếm."),
    T("Purely Decorative", B, 4, "Sở hữu 30 món đồ trang trí.", counter=30),
    T("Charming", B, 4, "Nâng cấp 10 bùa khác nhau ít nhất một lần.", counter=10),
    T("A Moment to Breathe", B, 5, "Đạt điểm tuyệt đối trò ku-e-shinok.",
      tip="Bắn trúng cả 6 vòng trong một lượt bắn cung ở Ainu Hunting Grounds."),
    T("The Owl's Talon", B, 5, "Ám sát từ xa bằng Kusarigama.", tip="Mua 2 kỹ năng ở Altar rồi ám sát từ khoảng cách."),
    T("From the Hip", B, 5, "Đỡ đòn bằng súng lục trong Standoff.",
      tip="Xong 'Guns and Consequences', mua 2 kỹ năng Altar, rồi dùng súng trong Standoff."),
    T("The Horror", B, 5, "Khiến 20 địch ngã quỵ vì sợ bằng Onryō's Howl.", counter=20, tip="Cộng dồn cả game."),
    T("Wolf Bait", B, 5, "Ném bình sake rỗng để sói hạ địch.", tip="Sau khi xong 2 Wolf Den, ném bình sake vào địch."),
    T("Two as One", B, 5, "Standoff hoặc ám sát cùng đồng đội.", tip="Thường tự có trong nhiệm vụ; Wolf Den là phương án dự phòng."),
    T("Brush Fire", B, 5, "Hạ địch bằng cách đốt cỏ cao.", tip="Mua cung Hankyu, chế tên lửa rồi bắn vào bãi cỏ cao."),
    T("Sake Flight", B, 5, "Thu thập 10 bình sake đầy.", counter=10, tip="Uống bớt sake để trống chỗ; trại địch thường có bình."),
    T("Very Persuasive", B, 5, "Tra hỏi 10 địch.", counter=10),
    T("Sayonara", B, 5, "Hất địch rơi xuống vực bằng huých vai hoặc đá xoáy.",
      tip="Mở kỹ năng ở nhiệm vụ Yari hoặc Altar; vách đá Teshio Ridge là chỗ dễ."),
    T("You Dropped This", B, 5, "Tước vũ khí địch rồi hạ hắn bằng chính vũ khí đó.",
      tip="Mua kỹ năng tước vũ khí ở Altar; cú ném vũ khí phải là đòn kết liễu."),
    T("Spear Fishing", B, 5, "Dùng giáo xiên 5 con cá.", counter=5, tip="4 con tự có trong nhiệm vụ Yari; xiên thêm một con cá đang nhảy."),
    T("Good with Coins", B, 5, "Thắng bùa trong trò zeni hajiki.", tip="Chơi ở bất kỳ sòng bạc nào."),
    T("Fireside Performance", B, 5, "Chơi shamisen khi cắm trại."),
    T("Memento", B, 5, "Tùy chỉnh một cảnh trong Photo Mode.", tip="Mở Photo Mode, đổi một thiết lập bất kỳ rồi thoát."),
]
build("ghost_of_yotei", "Ghost of Yōtei", "2025-10-02", {
    "difficulty": 3, "hours_estimate": 60, "min_playthroughs": 1, "online_required": False,
    "difficulty_setting_required": False,
    "summary_vi": "Platinum thư thả, một lần chơi, không có gì bỏ lỡ và độ khó không ảnh hưởng. Cần khoảng 85% hoàn thành: đủ nhiệm vụ phụ, 31 bounty, 22 trại và phần lớn đồ sưu tầm (không cần Ainu Items, Pillars of the Fallen, chỉ 30/61 Altar).",
    "warnings_vi": ["Không cần DLC (Legends, Echoes of Sekigahara) cho Platinum."],
}, gy_steps, gy, ["https://www.powerpyx.com/ghost-of-yotei-trophy-guide-roadmap/"])
