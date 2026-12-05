"""Đợt 3: Sekiro, Black Myth: Wukong, Stellar Blade, Resident Evil 4 (Remake), FF VII Rebirth,
Cyberpunk 2077, The Witcher 3, Death Stranding."""
from guidelib import build, S, P, CL
from checklists_a import RE4_VILLAGE, RE4_CASTLE, RE4_ISLAND
from checklists_d import CP_TAROT

RE4_CASTELLANS = CL("castellans", "Clockwork Castellan (16)", ["revolution_wind_up", "revolt_against_the_revolting"], """
## Làng (Ch.1–6)
Castellan #1 – Ch.1 | Lakeside Settlement: trên mái thủng của căn nhà cạnh tên dân làng ném thuốc nổ.
Castellan #2 – Ch.2 | Abandoned Factory: trong túp lều phía bắc, nằm trên đống rơm.
Castellan #3 – Ch.3 | Quarry: trên chồng thùng gần mặt nước, phía trên một thùng phuy.
Castellan #4 – Ch.4 | Forest Altar: dưới đất sau hàng rào ở phía bắc.
Castellan #5 – Ch.5 | Village Chief's Manor: trên gác mái, đặt trên bàn cạnh cái xô.
Castellan #6 – Ch.6 | Checkpoint: bên phải qua khoảng trống, cạnh đống củi đang cháy.
## Lâu đài (Ch.7–12)
Castellan #7 – Ch.7 | Treasury: dưới hầm, trên kệ ở giữa phòng.
Castellan #8 – Ch.8 | Castle Battlements: trên đỉnh tháp, đặt trên bao cát.
Castellan #9 – Ch.9 | Courtyard: góc tây bắc, sau chồng thùng và cột đá.
Castellan #10 – Ch.10 | Depths: trên song chắn tường đối diện phòng thương nhân.
Castellan #11 – Ch.11 | Stopover: trên mái căn nhà gần đó.
Castellan #12 – Ch.12 | Clock Tower: phía bắc, trên thùng trắng dưới cầu thang.
## Đảo (Ch.13–16)
Castellan #13 – Ch.13 | Wharf: khu đông nam, cạnh xe tải đỏ gần xe nâng xanh.
Castellan #14 – Ch.14 | Campsite: trên nóc tủ trong phòng nhỏ phía tây.
Castellan #15 – Ch.15 | Specimen Storage: trên xà nhà của phòng có rương kho báu.
Castellan #16 – Ch.16 | Underground Passage: sau xe nâng xanh, trên các container ở khu phía bắc.
""", note="Mỗi chương có đúng một con; nghe tiếng lên dây cót khi lại gần. Bắn vỡ mới tính. Tiến độ cộng dồn qua các save, và cuối mỗi chương game báo đã tìm hay chưa.", expect=16)

SHURA = "Kết thúc Shura khóa nhiều khu vực và boss.;;Lấy Shura bằng save dự phòng (cloud/USB) ở quyết định với Owl, hoặc để lần chơi cuối."

# ------------------------------------------------------------------ Sekiro
build("sekiro", "Sekiro: Shadows Die Twice", "2019-03-22", P(
    7, 50, 2, False, False,
    "Khó vì boss, nhưng không có trophy độ khó. Có 4 kết thúc; dùng save dự phòng thì 2 lần chơi là đủ, không thì 4.",
    ["Ở cuộc gặp Owl tại lâu đài, chọn trung thành với Kuro để mở Purification/Return/Immortal Severance; chọn phản bội là đi Shura.",
     "Kết thúc Return cần làm chuỗi nhiệm vụ Divine Child; Purification cần Aromatic Branch từ Emma sau khi hạ Owl ở Hirata Estate."]), [
    S(1, "Lần chơi đầu", "Trung thành với Kuro, hạ mọi boss chính và phụ, thăm hết khu vực."),
    S(2, "Các kết thúc", "Backup save trước trận cuối để lấy lần lượt các kết thúc; Shura lấy bằng save dự phòng hoặc ở NG+."),
    S(3, "NG+ & dọn dẹp", "Cày kỹ năng, nâng hết công cụ prosthetic bằng Lapis Lazuli, tối đa sinh lực và bầu rượu."),
], """
3|P|Sekiro|Mở khóa tất cả trophy còn lại.
3|G|Man Without Equal|Hạ toàn bộ boss.|m=Isshin Ashina chỉ có ở Shura, các boss cuối khác chỉ có ở nhánh Kuro.;;Cần ít nhất 2 nhánh, dùng save dự phòng.
1|G|Ashina Traveler|Thăm mọi khu vực.|m=Đi Shura sẽ khóa các khu cuối.;;Đi nhánh trung thành với Kuro trước.
3|G|Master of the Prosthetic|Nâng mọi công cụ prosthetic lên tối đa.|t=Cần nhiều Lapis Lazuli; NG+ có thêm.
3|G|Height of Technique|Học mọi kỹ năng.|t=Cày điểm kinh nghiệm; NG+ nhanh hơn.
1|S|All Prosthetic Tools|Có đủ mọi công cụ prosthetic.
1|S|All Ninjutsu Techniques|Có đủ mọi Ninjutsu.|t=Ninjutsu lấy từ Genichiro, Lady Butterfly và Owl (cha).
3|S|Peak Physical Strength|Tối đa sinh lực và posture.|m=Cần kỉ vật từ boss của nhánh Kuro.;;Đừng đi Shura trước khi gom đủ.
1|S|Ultimate Healing Gourd|Nâng bầu Healing Gourd tối đa.|t=Gom Gourd Seed; mua thêm ở thương nhân.
2|S|Immortal Severance|Đạt kết thúc Immortal Severance.|h
2|S|Purification|Đạt kết thúc Purification.|h
2|S|Dragon's Homecoming|Đạt kết thúc Return.|h~t=Làm đủ chuỗi Divine Child (Frozen Tears, Fresh Serpent Viscera...).
2|S|Shura|Đạt kết thúc Shura.|h~t=Phản bội Kuro khi Owl hỏi ở lâu đài.
2|S|Sword Saint, Isshin Ashina|Hạ Sword Saint Isshin.|h~m=Chỉ có ở nhánh Kuro.;;Không đi Shura trước.
3|S|Master of the Arts|Mua kỹ năng cuối của một nhánh.|t=Nhánh Ashina Arts dễ nhất.
1|S|Lazuline Upgrade|Nâng một công cụ bằng Lapis Lazuli.
1|B|Revered Blade|Nhận Kusabimaru từ Kuro.|h
1|B|Shinobi Prosthetic|Nhận cánh tay prosthetic.|h
1|B|Memorial Mob|Gặp Memorial Mob.|t=Lều thương nhân ẩn trên núi ở Ashina Outskirts.
1|B|Resurrection|Hồi sinh một lần.
1|B|Gyoubu Masataka Oniwa|Hạ Gyoubu.|h
1|B|The Phantom Lady Butterfly|Hạ Lady Butterfly.
1|B|Genichiro Ashina|Hạ Genichiro.|h
1|B|Guardian Ape|Hạ Guardian Ape.
1|B|Guardian Ape Immortality Severed|Chém bất tử Guardian Ape bằng Mortal Blade.|h
1|B|Folding Screen Monkeys|Bắt đủ bầy khỉ bình phong.
1|B|Great Shinobi – Owl|Hạ Owl ở lâu đài.|h~m=Đi Shura sẽ khóa.;;Chọn trung thành với Kuro.
1|B|Father Surpassed|Hạ Owl ở Hirata Estate (ký ức).|h~m=Mất nếu đi Shura.;;Làm ở nhánh Kuro.
1|B|Corrupted Monk|Hạ True Corrupted Monk ở Fountainhead Palace.|h~t=Boss Corrupted Monk ở Ashina Depths không tính.~m=Mất nếu đi Shura.;;Làm ở nhánh Kuro.
1|B|Gracious Gift of Tears|Hạ Divine Dragon.|h~m=Mất nếu đi Shura.;;Làm ở nhánh Kuro.
2|B|Isshin Ashina|Hạ Isshin Ashina.|h~t=Chỉ có ở kết thúc Shura.
1|B|Demon of Hatred|Hạ Demon of Hatred.|m=Mất nếu đi Shura.;;Hạ trước khi đi Shura.
1|B|Great Serpent|Hạ Great Serpent.
1|B|Great Colored Carp|Hạ Great Colored Carp.|m=Mất nếu đi Shura.;;Làm ở nhánh Kuro.
""", ["https://www.powerpyx.com/sekiro-shadows-die-twice-trophy-guide-roadmap/"],
    platforms=("PS4",), aliases=["Sekiro Shadows Die Twice"], expect=(1, 4, 11, 18))

# ------------------------------------------------------------------ Black Myth: Wukong
NGP = "Khi vào NG+ save cũ bị ghi đè.;;Dọn 100% ở lần đầu, sau boss Chương 6 chọn Continue Journey."
build("black_myth_wukong", "Black Myth: Wukong", "2024-08-20", P(
    5, 50, 2, False, False,
    "Độ khó trung bình, 40–60 giờ, có 7 trophy bỏ lỡ và bắt buộc NG+ (tối thiểu 2 lần chơi).",
    ["Sau trùm Chương 6 chọn \"Continue Journey\" để dọn dẹp, đừng chọn \"Enter a New Cycle\".",
     "Nhiều mục Journal, vật phẩm và biến hình có thể bỏ lỡ; đọc kỹ cờ missable."]), [
    S(1, "Cốt truyện", "Đi hết 6 chương, khám phá kỹ (20–30 giờ)."),
    S(2, "Dọn 100%", "Boss ẩn, trang bị, nhiệm vụ phụ, sưu tầm trước khi vào NG+ (10–20 giờ)."),
    S(3, "New Game+", "Vét các mục bỏ lỡ và nguyên liệu chế tạo chỉ có trong NG+ (khoảng 10 giờ)."),
], """
3|P|Final Fulfillment|Mở khóa tất cả trophy còn lại.
1|B|Home is Behind|Hạ Erlang ở đoạn mở đầu.|h
1|B|A Spark of Thought|Mua kỹ năng đầu tiên.
1|B|Brew of Bravery|Thêm Soak vào rượu ở thực đơn của Shen Monkey.|t=Gall Gem được tặng sẵn.
1|B|Creative Concoction|Chế tạo một loại thuốc.|t=Hạ Lang-Li-Guhh-Baw (Ch2), đưa công thức cho NPC Sói.
2|B|Happy Harvest|Thu hoạch hạt giống đã trồng ở giỏ của Chen Loong.|t=Cần nhiệm vụ Chen Loong ở Chương 3.
1|B|Pound and Perfect|Nâng một món giáp ở Yin Tiger.|t=Ở Zodiac Village.
1|B|Blazing Black Wind|Hạ Black Bear Guai.|h
2|B|Temple of Taint|Hạ boss ẩn Elder Jinchi.|t=Rung đủ 3 quả chuông trước.
1|B|A Great Gust|Hạ Yellow Wind Sage.|h
2|B|Shifting Sands|Hạ boss ẩn Fuban.|t=Chuỗi nhiệm vụ dài với Drunken Boar.
1|B|Nifty Nonsense|Hạ Yellowbrow (lần 2).|h
1|B|Behold the Betrayal|Hạ Hundred-Eyed Daoist Master.|h
2|B|The Cockerel Crowed|Hạ Duskveil ở khu bí mật Chương 4.|t=Cần đánh Venom Daoist hai lần.
1|B|Flaming Fury|Hạ Yaksha King.|h
2|B|Frost and Flame|Hạ Bishui Golden-Eyed Beast.|t=Khu bí mật Chương 5 qua nhiệm vụ Five Element Carts.
2|G|Meet the Match|Đạt kết thúc bí mật.|h
1|G|A Duel of Destiny|Hạ trùm cuối Chương 6.|h
2|B|The Clamor of Frogs|Hạ đủ 6 boss Ếch (mỗi chương một con).|c=6
2|B|The Sire and Sons|Hạ 4 boss Loong ẩn.|c=4~t=Cần lấy Loong Scales trước.
2|B|Always Accompanied|Nói chuyện với Ông Lão ở mọi địa điểm và nâng bầu lên Supreme.|m=Từng chương.;;Gặp ông lão ở mỗi chương trước khi qua chương.
2|B|Urge Unfulfilled|Nói hết thoại với NPC Ngựa ở Ch1–5, giải thoát ở Ch5 sau khi xong Ch6.|m=Từng chương.;;Nói đủ thoại ở mỗi chương.
3|G|Six Senses Secured|Bắt đầu New Game+.
2|G|Portraits Perfected|Hoàn thành Journal 100%: hạ mỗi loại yêu quái và mọi boss.|tag=grind~m=Một số mục Journal mất theo chương.;;Theo checklist từng chương.
2|S|Treasure Trove|Gom đủ 4 Vessel.|c=4
3|S|Master of Magic|Có đủ mọi phép.|t=Mở khi bắt đầu NG+.
1|S|Guardian of Gear|Nhận Jingubang ở Chương 6.|h~t=Cần lấy lại bộ giáp cốt truyện ở Chương 4.
2|S|A Curious Collection|Gom mọi Curio.|m=Curio Chương 3.;;Hạ 9 Lantern Warden trước khi đánh Captain Wise-Voice.
2|S|Medicine Meal|Nhặt 5 viên mỗi loại trong 3 loại Celestial Pill.|t=Thuốc tự chế không tính.
3|S|Staffs and Spears|Mở mọi vũ khí.|t=Cần nguyên liệu NG+.
2|S|Mantled with Might|Mở mọi bộ giáp.|m=Venomous Armguard.;;Đánh gãy 4 cánh tay của Venom Daoist trước khi hạ.
2|S|Fickle Forms|Mở mọi tinh linh và biến hình.|m=Wandering Wight, Daoist Mi, Second Rat Prince.;;Hạ/thu thập trước khi qua chương.
2|S|Brewer's Bounty|Mở mọi bầu, rượu và Soak.|t=Một Soak chỉ bán trong NG+.~m=Bầu Chương 4.;;Theo checklist.
3|B|Page Preserver|Gom mọi công thức.|t=Một công thức chỉ bán trong NG+.
2|B|Seeds to Sow|Gom mọi loại hạt giống.
2|B|Scenic Seeker|Tìm mọi điểm thiền định.
""", ["https://www.powerpyx.com/black-myth-wukong-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Black Myth Wukong", "Hắc Thần Thoại Ngộ Không"], expect=(1, 4, 9, 22))

# ------------------------------------------------------------------ Stellar Blade
PNR1 = "Điểm không thể quay lại 1: sau Abyss Levoire.;;Xong nhiệm vụ phụ và sưu tầm ở Xion trước."
PNR2 = "Điểm không thể quay lại 2: sau Spire 4, không cảnh báo.;;Xong mọi thứ và tạo save dự phòng trước khi vào."
build("stellar_blade", "Stellar Blade", "2024-04-26", P(
    3, 45, 2, False, False,
    "Dễ, 40–50 giờ, tối thiểu 2 lần chơi vì 3 kết thúc. Game chỉ autosave nên cần save dự phòng (PS+ cloud/USB).",
    ["2 điểm không thể quay lại: sau Abyss Levoire và sau Spire 4 (không báo trước)."]), [
    S(1, "Trước điểm khóa 1", "Làm nhiệm vụ phụ và sưu tầm ở Xion trước khi hạ Abyss Levoire."),
    S(2, "Trước điểm khóa 2", "Xong yêu cầu, sưu tầm, trophy chiến đấu; tạo save dự phòng rồi lấy một kết thúc."),
    S(3, "NG+", "Bỏ qua sưu tầm, lấy kết thúc còn lại (Cost of Lost Memories / Return to the Colony)."),
], """
3|P|EVE Protocol|Mở khóa tất cả trophy còn lại.
1|B|Camp Preparation|Kích hoạt trại đầu tiên.
1|B|Abaddon|Hạ Abaddon.|h
1|B|Corrupter|Hạ Corrupter.|h
1|B|Gigas|Hạ Gigas.|h
1|B|Brute|Hạ Brute.|t=Nhiệm vụ phụ ở Wasteland.
1|B|Altess Levoire|Lấy Hyper Cell ở Altess Levoire.|h
1|B|Stalker|Hạ Stalker.|h
1|B|Juggernaut|Hạ Juggernaut.|h
1|B|Tachy|Hạ Tachy.|h
1|B|Behemoth|Hạ Behemoth.|t=Nhiệm vụ phụ Encounter.
1|B|Abyss Levoire|Lấy Hyper Cell ở Abyss Levoire.|h
2|B|Belial|Hạ Belial.|h
2|B|Karakuri|Hạ Karakuri.|h
2|B|Demogorgon|Hạ Demogorgon.|h
1|B|Raven|Hạ Raven.|h
2|G|Return to the Colony|Đạt kết thúc Return to the Colony.|h~t=Từ chối bàn tay của Adam ở Nest.
3|G|Cost of Lost Memories|Đạt kết thúc Cost of Lost Memories.|h~t=Giữ thanh của Lily dưới 100%.
2|G|Making New Memories|Đạt kết thúc Making New Memories.|h~t=Thanh của Lily 100% và tới Eidos 9 trước Spire 4.
2|S|Can Collector|Gom mọi lon nước.|t=Lon cuối câu được ở Oasis.~m=Theo điểm khóa.;;Xong trước Spire 4.
2|S|Nano Suit Collector|Có 30 bộ Nano Suit.|c=30
2|S|Records Collector|Có 200 mục Data Bank.|c=200
2|S|Lonely Fisherman|Câu 20 loại cá khác nhau.|c=20
2|S|Box Hunter|Mở 200 hộp.|c=200
2|S|Naytiba Researcher|Có thông tin mọi Naytiba.|t=Vài con cuối gắn với kết thúc Colony.
2|S|Meticulous Explorer|Kích hoạt mọi trại.|t=Vài trại chỉ có ở khu cuối.
2|S|Perfect Exospine|Nâng tối đa 10 Exospine.|c=10
2|B|Perfect Blood Edge|Nâng tối đa Blood Edge.
2|B|Perfect Rechargeable Tumbler|Nâng tối đa Tumbler.|t=Expansion Module từ robot nhỏ.
2|B|Perfect Physical Enhancement|Nâng tối đa HP.|t=Dùng Body Core.
2|B|Perfect Beta Energy Enhancement|Nâng tối đa Beta Energy.
2|B|Thorough Technician|Học đủ 96 kỹ năng.|c=96~t=Cày SP ở trại Spire 4.
1|S|Beyond Fate|Hoàn thành câu chuyện của Enya và Su.|t=3 nhiệm vụ phụ.~m=Điểm khóa 1.;;Làm trước Abyss Levoire.
1|S|Sisterly Love|Hoàn thành câu chuyện của Kaya.|t=2 nhiệm vụ phụ; có thể cần thân thiết cấp 2.
1|S|Beep!|Hoàn thành câu chuyện của D1G-g2r.|t=2 nhiệm vụ phụ.
2|B|Battlefield Martial Artist|200 lần né hoàn hảo.|c=200~t=Blink/Repulse không tính.
2|B|Agile Gladiator|300 lần đỡ hoàn hảo.|c=300
2|B|Silent Executioner|50 lần hạ bằng đòn kết liễu.|c=50~t=Học kỹ năng Ambush.
2|B|Naytiba Hunter|Hạ 100 địch bằng kỹ năng Beta.|c=100
2|B|Relentless Destroyer|Hạ 50 địch bằng kỹ năng Burst.|c=50
2|B|Revenging Agent|Hạ 50 địch ở Tachy Mode.|c=50
2|B|Cold-blooded Sniper|Hạ 150 địch bằng tấn công tầm xa.|c=150
2|S|Cruel Liberator|Hạ 1.500 địch.|c=1500
""", ["https://www.powerpyx.com/?p=239838"],
    platforms=("PS5",), expect=(1, 3, 12, 27))

# ------------------------------------------------------------------ Resident Evil 4 (Remake)
TREASURE = "Phải gom trong cùng một lần chơi.;;Theo danh sách kho báu từng khu."
build("re4_remake", "Resident Evil 4", "2023-03-24", P(
    6, 35, 6, False, True,
    "Cần chạy S+ ở Standard và Hardcore bằng New Game (không phải NG+), Professional, và các lần chơi thử thách; thực tế khoảng 6 lần chơi.",
    ["S+ Hardcore phải là New Game, dưới 5 giờ 30.",
     "Mở Handcannon (S rank 3 map Mercenaries) và Chicago Sweeper để tiện các lần chạy nhanh."]), [
    S(1, "Lần 1: 100% Assisted", "Kho báu, yêu cầu thương nhân, Castellan, trường bắn; giữ save tay ở thương nhân Ch.16."),
    S(2, "Mercenaries", "S rank 3 map để mở Handcannon."),
    S(3, "NG+ thử thách", "Chỉ dùng súng lục/dao, không nói chuyện thương nhân, không hồi máu; Professional hạng A dưới 7 giờ."),
    S(4, "S+ New Game", "Standard dưới 5 giờ, Hardcore dưới 5 giờ 30, đều bắt đầu New Game."),
], """
4|P|Cuz Boredom Kills Me|Mở khóa tất cả trophy còn lại.
1|B|Knife Basics|Đỡ đòn bằng dao.|t=Hướng dẫn ở Ch.2.
1|B|My Preferred Piece|Nâng cấp vũ khí một lần.
1|B|A Masterpiece|Mua nâng cấp đặc biệt của một vũ khí.|t=Cần nâng đủ cấp hoặc 30 Spinel; từ Ch.7.
1|B|Nice One, Stranger!|Hoàn thành một yêu cầu của thương nhân.
1|B|Talk About Near-Death Experience!|Giải cứu Ashley khỏi địch.|t=Chờ tới khi địch bắt đầu mang cô đi.
1|B|Revolt Against the Revolting|Phá một Clockwork Castellan.
1|B|Harpoon Hurler|Hạ Del Lago.|h
1|S|Grilled Big Cheese|Hạ Bitores Méndez.|h
1|B|Wave Goodbye, Right Hand|Hạ Verdugo.|h~t=Phải giết, không chỉ chạy thoát.
1|S|No Thanks, Bro!|Hạ Ramón Salazar.|h
1|B|You Used to Be a Good Guy|Hạ Jack Krauser.|h
1|G|You're Small Time!|Hạ Osmund Saddler.|h
1|B|Shield Your Eyes|Hạ 3 địch cùng lúc bằng lựu đạn chớp.|t=Bầy quạ ở Quarry Entrance (Ch.3).
1|B|Never Heard It Coming|Hạ Garrador chỉ bằng dao.|t=Đánh từ sau lưng.
1|B|Two Bugs, One Stone|Diệt 2 ký sinh của Regenerador bằng một viên.|t=Súng bắn tỉa, Ch.13.
1|B|You Talk Too Much!|Ném lựu đạn vào miệng Salazar.|t=Ném khi miệng mở (Ch.12).
1|B|Overkill|Dùng đại bác giết một tín đồ.|t=Phải trúng địch thường.
1|B|Hope You Like Thrill Rides!|Qua 2 đoạn xe goòng không mất máu.|t=Ch.11; trúng thì tải lại autosave.
1|B|Capacity Compliance|Thang máy tháp đồng hồ không dừng lần nào.|t=Ch.12.
1|B|Smooth Escape|Thoát bằng mô tô nước không mất máu.|t=Ch.16.
1|B|Astute Appraiser|Bán một kho báu từ 100.000 ptas.|t=Gắn đủ 5 đá vào Elegant Crown.
1|B|Bandit|Gom mọi kho báu ở làng trong một lần chơi.|m=Cùng một lần chơi.;;Theo danh sách kho báu.
1|B|Raider|Gom mọi kho báu ở lâu đài trong một lần chơi.|m=Cùng một lần chơi.;;Theo danh sách kho báu.
1|B|Burglar|Gom mọi kho báu ở đảo trong một lần chơi.|m=Cùng một lần chơi.;;Theo danh sách kho báu.
2|B|Gun Fanatic|Có mọi vũ khí.|t=Gồm Handcannon và Chicago Sweeper.
1|S|Jack of All Trades|Hoàn thành mọi yêu cầu thương nhân.|m=Cùng một lần chơi.;;Làm yêu cầu ngay khi nhận.
1|S|Revolution Wind-up|Phá mọi Clockwork Castellan.|c=16~t=Tính qua nhiều save.
4|B|Promising Agent|Phá đảo ở Standard trở lên.
4|S|Mission Accomplished S+|Phá đảo Standard hạng S+.|t=Không cộng dồn với Hardcore S+.
4|S|Proficient Agent|Phá đảo ở Hardcore trở lên.
4|G|S+ Rank Investigator|Phá đảo Hardcore hạng S+.|t=New Game, dưới 5 giờ 30.
3|G|Peerless Agent|Phá đảo ở Professional.|t=Hạng A, dưới 7 giờ.
4|S|Sprinter|Phá đảo dưới 8 giờ.
3|S|Frugalist|Phá đảo không dùng vật phẩm hồi máu.|t=NG+ Assisted.
3|S|Minimalist|Phá đảo chỉ dùng dao và súng lục.
3|S|Silent Stranger|Phá đảo không nói chuyện với thương nhân lần nào.|t=Làm ở NG+.
1|B|Amateur Shooter|Hoàn thành một lượt trường bắn.
1|G|Real Deadeye|Hạng S ở mọi lượt trường bắn.|t=Bắn mục tiêu thưởng.
1|B|Trick Shot|Phá 5 mục tiêu bằng một phát.|t=Súng bắn tỉa, trường bắn Ch.14.
""", ["https://www.powerpyx.com/resident-evil-4-remake-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), aliases=["Resident Evil 4 Remake", "RE4 Remake", "Biohazard RE:4"], expect=(1, 4, 10, 25),
    version="0.3", checklists=[RE4_CASTELLANS, RE4_VILLAGE, RE4_CASTLE, RE4_ISLAND])

# ------------------------------------------------------------------ Final Fantasy VII Rebirth
build("ff7_rebirth", "Final Fantasy VII Rebirth", "2024-02-29", P(
    8, 175, 2, False, True,
    "Rất dài (150–200 giờ) nhưng không có gì bỏ lỡ vì có Chapter Select. Cần một lần phá đảo Hard và các VR mission khó.",
    ["Bản vá tháng 6/2026 (1.005) thêm tùy chọn hỗ trợ giúp dễ hơn."]), [
    S(1, "Lần 1: 100%", "Easy/Normal, theo thế giới mở và sưu tầm (100+ giờ)."),
    S(2, "Dọn dẹp", "Chapter Select: Johnny's Treasure Trove, mini game, nhiệm vụ phụ (20–30 giờ)."),
    S(3, "VR khó", "Brutal/Legendary VR Mission của Chadley (10–20+ giờ)."),
    S(4, "Hard", "Đi lại mọi chương ở Hard (khoảng 20 giờ)."),
], """
4|P|The Planet's Hope|Mở khóa tất cả trophy còn lại.
1|B|Never Meet Your Heroes|Hoàn thành Chương 1.|h
1|B|Swampy Situation|Hoàn thành Chương 2.|h
1|B|Make Mine Black|Hoàn thành Chương 3.|h
1|B|The President's Commendation|Hoàn thành Chương 4.|h
1|B|Cryptic Cameo|Hoàn thành Chương 5.|h
1|B|Fun in the Sun|Hoàn thành Chương 6.|h
1|B|The Price of Progress|Hoàn thành Chương 7.|h
1|B|Worth the Weight?|Hoàn thành Chương 8.|h
1|B|Crying Out|Hoàn thành Chương 9.|h
1|B|Stars Fell from My Eyes|Hoàn thành Chương 10.|h
1|B|You're Not Murasaki|Hoàn thành Chương 11.|h
1|B|Hearts Out, Dukes Up|Hoàn thành Chương 12.|h
1|B|I'm Here for You|Hoàn thành Chương 13.|h
1|B|Confluence of Worlds|Hoàn thành Chương 14.|h
1|B|I Got This|Thắng một trận.
1|B|Exploitative Practices|Đánh vào điểm yếu của địch.
1|B|Unfettered Friendship|Giải thoát đồng đội bị trói.
1|B|Staggered Learning|Làm choáng (stagger) một địch.
1|B|Break It Down|Dùng Limit Break.
1|B|Fledgling Summoner|Triệu hồi summon.
1|B|Team Player|Dùng Synergy Skill.
1|B|No "I" in "Synergy"|Dùng Synergy Ability.
1|B|Entering New Markets|Hoàn thành một nhiệm vụ phụ.
1|B|Weapons 101|Thành thạo tối đa một kỹ năng vũ khí.
1|B|A Materia World|Lên cấp một viên materia.
1|B|New Blood|Lên hạng Queen's Blood.
1|B|Caching In|Hoàn thành một điểm cache.
1|B|I Brake for Chocobos|Sửa 3 trạm chocobo.|c=3
1|B|Expert Ex-kweh-vator|Tìm 2 kho báu chocobo chôn.|c=2
1|B|You Work for Me Now|Hạ một summon trong Combat Sim.
1|B|Intelligence Aide|Thu World Intel ở 5 địa điểm.|c=5
1|B|Intelligence Specialist|Thu World Intel ở 50 địa điểm.|c=50
1|B|Director of Regional Intelligence|Thu hết World Intel trong một vùng.
1|B|Founder's Bonus|Lấy protorelic ở Grasslands.
1|B|Fort Condor Commander|Lấy protorelic ở Junon.
1|B|Cactuar Crusher|Lấy protorelic ở Corel.
1|B|Honorary Turk|Lấy protorelic ở Gongaga.
1|B|The Gambit Paid Off|Lấy protorelic ở Cosmo Canyon.
1|B|Professional Handler|Lấy protorelic ở Nibel.
3|S|Bladesman of Legend|Hạ Gilgamesh.|t=VR Mission khó của Chadley.
2|B|Moogle Lover|Tối đa hạng Moogle Emporium.|t=Cần 7 Moogle Intel.
3|S|Materia Completionist|Phát triển mọi materia với Chadley.
1|B|7th, Assemble!|Chiêu mộ đủ 10 đơn vị 7th Infantry.|c=10
1|B|Stealing the Show|Đạt 100.000+ điểm ở diễu hành Junon.
2|B|Card Royalty|Vô địch giải Queen's Blood.
2|B|Critically Acclaimed|Hạng S ở vở kịch Loveless.
2|B|1-Star Startup|Tặng 10 món cho Johnny.|c=10
2|B|3-Star Hotel|Tặng 30 món cho Johnny.|c=30
2|S|5-Star Hotel|Tặng 60 món cho Johnny.|c=60
2|G|7-Star Hotel|Báo Johnny đã tặng đủ 88 món.|c=88~tag=grind
2|B|Polygonal Prizefighter|Hạ Sephiroth trong 3D Brawler.
2|B|Piano Virtuoso|Hạng A ở 6 bản piano đầu.|c=6
2|B|Are You Not Entertained?|Hoàn thành mọi trận ở Musclehead Colosseum.
2|B|Hall of Famer|Thắng đủ 20 cuộc đua chocobo.|c=20
2|B|My Job Here Is Done|Hoàn thành cả 36 nhiệm vụ phụ.|c=36
2|B|Grind It Out|Một nhân vật đạt cấp 70.
1|B|Staggering Success|Gây 300%+ sát thương lên địch đang choáng.
2|B|Well-Rounded|Thành thạo mọi kỹ năng vũ khí và Limit Break.
4|S|Of Hardy Stock|Hoàn thành mọi chương ở Hard.|tag=difficulty
3|S|Virtually Renowned|Hoàn thành mọi combat sim của Chadley.|tag=grind
""", ["https://www.powerpyx.com/final-fantasy-7-vii-rebirth-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["FF7 Rebirth", "FFVII Rebirth", "Final Fantasy 7 Rebirth"], expect=(1, 1, 5, 54))

# ------------------------------------------------------------------ Cyberpunk 2077
SND = "Nhiệm vụ Search and Destroy.;;Lưu save tay trước nhiệm vụ này."
build("cyberpunk_2077", "Cyberpunk 2077", "2020-12-10", P(
    3, 85, 1, False, False,
    "Dễ nhưng dài (70–100 giờ), 14 trophy có thể bỏ lỡ. Sau trận cuối có thể quay lại nhiệm vụ cuối để lấy các kết thúc.",
    ["Lưu save tay trước nhiệm vụ \"Search and Destroy\" (cứu Takemura).", "Johnny's pants ở nhiệm vụ Psychofan có thể bỏ lỡ."]), [
    S(1, "Cốt truyện", "Phá đảo, giữ save trước Search and Destroy."),
    S(2, "Các kết thúc", "Chơi lại nhiệm vụ cuối sau credits để lấy 4 kết thúc."),
    S(3, "Sưu tầm & nhiệm vụ phụ", "Đồ của Johnny, Dataterm, Tarot, Cyberpsycho, các questline, Gig và NCPD Hustle."),
    S(4, "Dọn dẹp", "Trophy chiến đấu, Street Cred 50, mua đủ xe."),
], """
4|P|Never Fade Away|Mở khóa tất cả trophy còn lại.
1|B|The Fool|Hoàn thành phần mở đầu.|h
1|B|The Lovers|Hoàn thành sau The Heist.|h
1|B|The Hermit|Hoàn thành sau Transmission.|h
1|B|The Wheel of Fortune|Hoàn thành Life During Wartime.|h
1|B|The High Priestess|Hoàn thành Search and Destroy.|h
2|G|The World|Hoàn thành cốt truyện chính.|h
1|S|The Devil|Đạt kết thúc The Devil.|h~m=Search and Destroy.;;Cứu Takemura trong nhiệm vụ này.
2|S|The Star|Đạt kết thúc The Star (Panam).|h~m=Questline của Panam.;;Xong Life of the Road trước.
2|S|The Sun|Đạt kết thúc The Sun.|h~m=Questline Rogue/Johnny.;;Làm bạn với Rogue và Johnny.
2|S|Temperance|Đạt kết thúc Temperance.|h~m=Questline Panam/Rogue.;;Theo hướng dẫn lựa chọn.
3|B|To Protect and Serve|Hoàn thành questline của River Ward.|m=Chuỗi nhiệm vụ có lựa chọn sai là hỏng.;;Lưu save trước các lựa chọn quan trọng.
3|B|To Bad Decisions!|Hoàn thành questline của Kerry Eurodyne.|m=Chuỗi nhiệm vụ có lựa chọn sai là hỏng.;;Lưu save trước các lựa chọn quan trọng.
3|B|Judy vs Night City|Hoàn thành questline của Judy Alvarez.|m=Chuỗi nhiệm vụ có lựa chọn sai là hỏng.;;Lưu save trước các lựa chọn quan trọng.
3|B|Life of the Road|Hoàn thành questline của Panam Palmer.|m=Chuỗi nhiệm vụ có lựa chọn sai là hỏng.;;Lưu save trước các lựa chọn quan trọng.
3|B|Bushido and Chill|Hoàn thành questline của Rogue.|m=Chuỗi nhiệm vụ có lựa chọn sai là hỏng.;;Lưu save trước các lựa chọn quan trọng.
3|S|Breathtaking|Gom đủ đồ của Johnny.|m=Quần ở nhiệm vụ Psychofan.;;Nhặt trước khi xong nhiệm vụ.
3|S|It's Elementary|Xong mọi Gig và NCPD Hustle ở Watson.
3|B|I Am The Law|Xong mọi Cyberpsycho Sighting.
3|S|Greetings from Pacifica!|Xong mọi Gig và Hustle ở Pacifica.
3|S|The Wasteland|Xong mọi Gig và Hustle ở Badlands.
3|S|Little Tokyo|Xong mọi Gig và Hustle ở Westbrook.
3|S|Mean Streets|Xong mọi Gig và Hustle ở Heywood.
3|S|The Jungle|Xong mọi Gig và Hustle ở Santo Domingo.
3|S|City Lights|Xong mọi Gig và Hustle ở City Center.
4|B|Full Body Conversion|Lắp mỗi hệ cơ thể ít nhất một implant.
4|B|Gun Fu|Hạ 3 địch liên tiếp bằng súng lục/revolver.
4|B|Christmas Tree Attack|Breach Protocol kích hoạt 3 daemon.
4|B|Ten out of Ten|Nâng một kỹ năng lên cấp 20.|m=Phân bổ điểm.;;Dồn vào một kỹ năng.
4|B|Gunslinger|Bắn trúng lựu đạn đang bay bằng revolver.
4|B|Two Heads, One Bullet|Một phát súng bắn tỉa hạ 2 địch.
4|B|Rough Landing|Hạ cánh kiểu siêu anh hùng bằng Berserk, hạ 2 địch.
3|B|Stanislavski's Method|Dùng 10 lựa chọn thoại của lifepath.|c=10~m=Lựa chọn thoại.;;Chọn thoại lifepath mỗi khi xuất hiện.
4|S|Autojock|Mua mọi xe có thể mua.|t=Cần Street Cred 50.
4|B|Master Crafter|Chế tạo 3 món Legendary.|c=3~m=Cần perk chế tạo.;;Đầu tư nhánh Crafting.
4|B|Daemon In The Shell|Hạ 3 địch bằng quickhack Detonate Grenade.
4|B|The Quick and the Dead|Hạ 50 địch khi thời gian chậm lại.|c=50
4|B|Must Be Rats|Dùng Distract Enemies 30 lần không bị phát hiện.|c=30
4|B|V for Vendetta|Giết kẻ vừa hạ bạn sau khi hồi sinh bằng Second Heart.|m=Cần cyberware Second Heart.;;Mua và lắp Second Heart.
3|B|Frequent Flyer|Tìm mọi Fast Travel Dataterm.
3|S|The Wandering Fool|Tìm đủ 20 lá Tarot graffiti.|c=20
4|S|True Soldier|Hạ hoặc vô hiệu hóa 300 địch bằng súng.|c=300~t=Cảnh sát cũng tính.
4|S|True Warrior|Hạ hoặc vô hiệu hóa 100 địch bằng cận chiến.|c=100~t=Cảnh sát cũng tính.
4|B|Right Back At Ya|Hạ một địch vừa ném lựu đạn vào bạn.
4|S|Legend of The Afterlife|Đạt Street Cred tối đa (50).|c=50
""", ["https://www.powerpyx.com/cyberpunk-2077-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), aliases=["Cyberpunk"], expect=(1, 1, 17, 26),
    version="0.2", checklists=[CP_TAROT])

# ------------------------------------------------------------------ The Witcher 3
build("witcher_3", "The Witcher 3: Wild Hunt", "2015-05-19", P(
    5, 100, 1, False, True,
    "Một lần chơi trên Death March là đủ nếu giữ các trophy bỏ lỡ. Danh sách gồm 53 trophy bản gốc (DLC tính riêng).",
    ["Chọn Death March từ đầu và không hạ độ khó.",
     "Nhiều trophy theo cốt truyện và hợp đồng có thể bỏ lỡ; đua ngựa, đấu tay đôi và thẻ Gwent cần làm trước khi người chơi biến mất."]), [
    S(1, "Death March", "Cốt truyện chính trên Death March, làm luôn các quyết định cần thiết."),
    S(2, "Nội dung phụ", "Hợp đồng Witcher, Gwent, đấu tay đôi, đua ngựa, tổ quái, Places of Power."),
    S(3, "Dọn dẹp", "Chiến đấu lẻ, công thức, sách, bộ trang bị Witcher, cấp 35."),
], """
3|P|The Limits of the Possible|Mở khóa tất cả trophy còn lại.
1|B|Lilac and Gooseberries|Tìm Yennefer.|h
1|B|A Friend in Need|Tìm và giải cứu Dandelion.|h
1|B|Necromancer|Giúp Yennefer lấy thông tin từ xác Skjall.|h
1|B|Family Counselor|Tìm vợ và con gái của Bloody Baron.|h
1|B|Something More|Tìm Ciri.|h
1|B|Xenonaut|Tới Tir ná Lia và thuyết phục Ge'els phản Eredin.|h
1|S|The King is Dead|Hạ Eredin.|h
1|B|Passed the Trial|Phá đảo ở bất kỳ độ khó.|h
1|S|Ran the Gauntlet|Phá đảo ở Blood and Broken Bones hoặc Death March.|tag=difficulty
1|G|Walked the Path|Phá đảo ở Death March.|tag=difficulty
2|B|Geralt: The Professional|Hoàn thành mọi hợp đồng Witcher.|m=Một số hợp đồng biến mất theo cốt truyện.;;Làm hợp đồng ngay khi nhận.
1|B|Kingmaker|Hoàn thành mạch truyện chọn vua Skellige.|h
1|B|Assassin of Kings|Tham gia ám sát Radovid.|h~m=Theo lựa chọn ở mạch Roche/Dijkstra.;;Làm chuỗi nhiệm vụ Reason of State.
1|B|Friends with Benefits|Hoàn thành mạch truyện Keira Metz.|h
1|B|Full Crew|Mời đủ đồng minh tới Kaer Morhen.|h~m=Trước trận Kaer Morhen.;;Làm đủ nhiệm vụ phụ của từng đồng minh trước.
3|B|Dendrologist|Mở hết kỹ năng trong một nhánh.
3|B|The Enemy of My Enemy|Dùng Axii khiến địch giết nhau, 20 lần.|c=20
3|B|Humpty Dumpty|Hất 10 địch xuống vực bằng Aard.|c=10
3|B|Environmentally Unfriendly|Hạ 50 địch bằng môi trường.|c=50
3|B|Kaer Morhen Trained|10 đòn phản công hiệu quả liên tiếp.|c=10
3|B|Can't Touch This|Hạ 5 địch trong một trận không mất máu và không dùng Quen.
3|B|This is the Evilest Thing...|Đốt khí Dragon's Dream bằng địch đang cháy, 10 lần.|c=10
3|B|Mutant|Lấp đầy mọi ô mutagen.
3|S|Butcher of Blaviken|Hạ 5 địch trong dưới 10 giây.
3|B|Triple Threat|Hạ 3 địch trong một trận bằng 3 cách khác nhau.
2|S|Brawler|Hạ Olaf.
3|S|Overkill|Gây chảy máu, độc và cháy lên cùng một địch, 10 lần.|c=10
3|B|Master Marksman|Hạ 50 địch bằng headshot nỏ.|c=50
3|B|What Was That?|Đánh, phản đòn, dùng Sign và ném bom trong 4 giây.
2|S|Even Odds|Hạ 2 quái hợp đồng không dùng Sign, thuốc, mutagen, dầu hay bom.|c=2
2|B|Globetrotter|Khám phá 100 điểm dịch chuyển.|c=100
2|S|Pest Control|Phá mọi tổ quái ở Velen/Novigrad hoặc Skellige.
2|B|Card Collector|Có đủ thẻ Gwent bản gốc.|m=Một số người chơi Gwent biến mất theo cốt truyện.;;Thắng và mua thẻ từ mọi người chơi sớm.
2|B|Gwent Master|Hạ Tybalt và thắng giải Passiflora.|m=Giải Passiflora trong cốt truyện Novigrad.;;Tham gia khi được mời.
3|B|Let's Cook|Học 12 công thức thuốc.|c=12
3|B|Bombardier|Có công thức 6 loại bom.|c=6
3|B|Bookworm|Đọc 30 sách, nhật ký hoặc tài liệu.|c=30
3|S|Armed and Dangerous|Mặc đủ một bộ trang bị Witcher.
2|B|Power Overhelming|Kích hoạt cùng lúc mọi Place of Power.
2|B|Brawl Master|Hoàn thành mọi nhiệm vụ đấu tay đôi.|m=Một số đối thủ biến mất.;;Làm sớm.
2|B|Fast and Furious|Thắng mọi cuộc đua ngựa.|m=Một số cuộc đua biến mất.;;Làm sớm.
3|G|Munchkin|Đạt cấp phát triển nhân vật 35.
2|B|Fire in the Hole|Phá 10 tổ quái bằng bom.|c=10
2|B|Fist of the South Star|Thắng một trận đấu tay đôi không mất máu.|t=Làm sớm ở White Orchard/Velen.
2|B|Geralt and Friends|Thắng một ván Gwent chỉ dùng thẻ trung lập.
2|B|All In|Đánh 3 thẻ anh hùng trong một ván và thắng trận.
2|B|Shrieker|Hoàn thành hợp đồng Shrieker.
2|B|Fearless Vampire Slayer|Hoàn thành hợp đồng Sarasti.
2|B|Woodland Spirit|Hoàn thành hợp đồng Woodland Spirit.|m=Nếu không chọn đánh Leshen.;;Chọn săn Leshen.
2|B|Fiend or foe?|Hoàn thành hợp đồng Morvudd.
2|B|Ashes to Ashes|Hoàn thành hợp đồng Therazane.
2|B|The Doppler Effect|Giải quyết vụ Doppler ở Novigrad.|m=Nếu để mất dấu khi đuổi.;;Lưu save trước đoạn rượt.
""", ["https://www.gamepressure.com/thewitcher3/trophies-list/zb7875", "https://www.powerpyx.com/?p=1627"],
    platforms=("PS4", "PS5"), aliases=["Witcher 3", "The Witcher 3 Wild Hunt Complete Edition"], expect=(1, 2, 8, 42))

# ------------------------------------------------------------------ Death Stranding
build("death_stranding", "Death Stranding", "2019-11-08", P(
    3, 100, 1, True, False,
    "Dễ nhưng dài (70–130 giờ), không có gì bỏ lỡ. 6 trophy cần kết nối mạng (Social Strand).",
    ["Bật kết nối mạng khi chơi để có cấu trúc và lượt like từ người khác."]), [
    S(1, "Cốt truyện", "14 episode; độ khó đổi tự do, Hard giúp đánh giá cao hơn."),
    S(2, "Mạng lưới & giao hàng", "Kết nối 39 điểm, nâng tất cả lên 5 sao, giao hàng premium hạng cao."),
    S(3, "Sưu tầm & dọn dẹp", "56 memory chip, chế tạo đủ thiết bị, nâng cấp công trình."),
], """
3|P|Greatest of the Great Deliverers|Mở khóa tất cả trophy còn lại.
1|B|Delivering Is What I Do|Hoàn thành phần mở đầu.|h
1|B|Rebuilding America|Hoàn thành Episode 1.|h
1|B|We Need You|Hoàn thành Episode 2.|h
1|B|I Won't Break|Hoàn thành Episode 3.|h
1|B|BB...|Hoàn thành Episode 4.|h~id=bb_episode4
1|B|We're Whole Again|Hoàn thành Episode 5.|h
1|B|BBs: A Bridge Between This World and the One Beyond|Hoàn thành Episode 6.|h
1|B|"BB"|Hoàn thành Episode 7.|h~id=bb_episode7
1|B|Sixty Deaths and Sixty Births in a Day|Hoàn thành Episode 8.|h
1|B|The Particle of God|Hoàn thành Episode 9.|h
1|B|I'm Your Die-Hardman|Hoàn thành Episode 10.|h
1|B|Bring Back My Baby|Hoàn thành Episode 11.|h
1|B|She's waiting for you on the Beach.|Hoàn thành Episode 12.|h
1|B|Thank You, Sam|Hoàn thành Episode 13.|h
1|S|Thanks for Everything|Hoàn thành Episode 14.|h
1|B|Everyday Delivery|Hoàn thành một đơn hàng thường.
2|B|Deliveries Done|Hoàn thành 36 đơn hàng thường khác nhau.|c=36
2|B|Birth of a Legend|10 đơn premium đạt Legend trở lên ở mọi mục.|c=10
2|G|Growth of a Legend|20 đơn premium đạt Legend of Legends ở mọi mục.|c=20~t=Hạng S ở độ khó Hard.~tag=grind
1|B|A Helping Hand|Gửi một yêu cầu tiếp tế.|tag=online
2|B|The Automation Revolution|Hoàn thành một đơn hàng bằng robot giao hàng.
1|B|Apprentice Builder|Xây công trình đầu tiên.
3|B|Master Builder|Xây mỗi loại công trình một lần.
1|B|A New Day for the UCA|Kết nối điểm liên kết mới đầu tiên.
2|B|In Sam We Trust|Kết nối mọi cơ sở vào UCA.
2|B|Well Connected|Đạt kết nối cấp 3 với một cơ sở.
2|S|Best Beloved|Tối đa kết nối với mọi cơ sở.|tag=grind
1|B|Like and Be Liked|Tặng like đầu tiên.
2|B|The People's Porter|Đạt tổng 2.400 like.|c=2400
2|B|The World's Most Popular Porter|Đạt tổng 50.000 like.|c=50000
1|B|Good Samaritan|Giao một kiện hàng thất lạc.
1|B|Giver of Gifts|Tặng món đầu tiên vào tủ chung.|tag=online
1|B|Chiral Crafter|Tái chế tinh thể chiral lần đầu.
1|B|A Thirst for Knowledge|Phục hồi memory chip đầu tiên.
3|B|Fount of Knowledge|Phục hồi mọi memory chip.|c=56
1|B|The Custom Kid|Nhận dữ liệu tùy chỉnh đầu tiên.
1|B|Soak and Sigh|Tắm suối nước nóng.
2|B|The Post Guides the Present|Đọc 100 thư.|c=100
2|B|The Past Guides the Present|Đọc 100 bài phỏng vấn.|c=100
2|B|Pathfinder|Làm choáng mọi địch trong một trại MULE.
2|B|Childminder|Tối đa kết nối với BB.
1|B|A Baby Blessing|Nhận một like từ BB.
2|B|Prominent Porter|Đạt cấp 10 ở một mục đánh giá.
2|B|Great Deliverer|Đạt cấp 60 ở mọi mục đánh giá.|tag=online,grind
1|B|Catcher Crusher|Hạ một Catcher.
1|B|Snooze 'n' Soothe|Hồi phục bằng cách ngủ.
1|B|Boots Are a Porter's Best Friend|Thay giày.
2|B|Hooked on Delivering!?|Giao 700 kiện hàng.|c=700
2|B|Pumped Porter|Giao tổng 3.000 kg.|c=3000
2|B|Well-Traveled|Đi tổng 80 km rồi hoàn thành một đơn hàng.|c=80
1|B|God Particle Go-Getter|Tìm nhà của Higgs.
1|B|Rest In Pieces|Cắt dây rốn trong vùng BT mà không bị phát hiện.
1|B|Any Porter in a Storm|Giao dịch với một porter NPC.
1|B|Sleep Tight, Little BB|Dỗ BB tới khi ngừng khóc.
1|B|A Shout in the Dark|Được người chơi khác hét đáp lại.|tag=online
3|B|Public Service Porter|Thả hàng nhiễm độc xuống hồ miệng núi lửa.
3|B|Trail-Blazer|Nâng mọi loại công trình lên tối đa.|t=Nâng công trình của người khác cũng tính.
1|B|I Couldn't Hold it In!|Đi tiểu ngoài trời.
2|B|All Roads Lead to the UCA|Hoàn thành con đường đầu tiên.
1|B|Soothing Sounds|Dùng máy nghe nhạc.
2|B|Building Bridges|Đạt Bridge Link Grade 1.|tag=online
3|B|Homo Faber|Chế tạo mọi vũ khí và thiết bị.
""", ["https://powerpyx.com/death-stranding-trophy-guide-roadmap"],
    platforms=("PS4", "PS5"), aliases=["Death Stranding Director's Cut"], expect=(1, 1, 2, 59))
