"""Đợt 6 (anh yêu cầu): Phantom Blade Zero, Wuchang: Fallen Feathers, Control Resonant, Hades II, Hollow Knight: Silksong."""
from guidelib import build, S, P

# ------------------------------------------------------------------ Phantom Blade Zero
build("phantom_blade_zero", "Phantom Blade Zero", "2026-10-29", P(
    4, 35, 1, False, False,
    "4/10 ở Easy (6/10 Normal), 30–40 giờ, một lần chơi, độ khó không ảnh hưởng trophy. 7 trophy có thể bỏ lỡ, phần lớn là nhiệm vụ phụ.",
    ["Có 20 ô save tay: lưu ở đầu và cuối mỗi vùng, làm xong nhiệm vụ phụ trước khi rời vùng.",
     "Hạ boss quá sớm có thể khóa nhiệm vụ phụ vĩnh viễn.",
     "Kết thúc thật (With Heart and Blood) cần làm các nhiệm vụ có biểu tượng tím."]), [
    S(1, "Tới Mirage Estate", "Chơi bình thường, save tay mỗi vùng, xong nhiệm vụ phụ trước khi đi tiếp."),
    S(2, "Điều kiện kết thúc thật", "Khi vào được Mirage Estate (Green Serpent House ở Pangzhen), làm các nhiệm vụ tím."),
    S(3, "Kết thúc thật", "Xong Mount Soulrend, kích hoạt kết thúc thật."),
    S(4, "Dọn dẹp", "Sau trùm cuối, quay lại đi tự do (hoặc NG+) lấy phần còn thiếu."),
], """
4|P|Defy Destiny|Mở khóa tất cả trophy còn lại.
1|B|The Heart's Journey|Thoát khỏi truy binh trên Main Road.|h
3|G|With Heart and Blood|Đạt kết thúc thật.|h~m=Cần các nhiệm vụ tím trước trận cuối.;;Theo hướng dẫn kết thúc thật.
1|B|The Axe's Grudge|Hạ Axemaster Peng Meng.|h
1|B|Scarlet Wraithblade|Hạ Hua, the Bride.|t=Boss tùy chọn; nhặt Flesh Lily trong đấu trường của cô.
1|S|The Hunt|Hạ The Hunt.|h
1|B|A Thousand Cups Drained|Hạ Hua Qianxiao.|h
1|S|The Shattered Mirror|Hạ Bai Chilian.|h
1|S|Will We Meet Again?|Hạ Mu Xiaokui.|h
1|S|The Lion's Spirit Lives On|Hạ Flame.|h
1|S|Sword Against the Seven-Stars|Hạ Chief Disciple.|t=Boss tùy chọn.
1|S|Crossroads of Blood|Hạ Huangxing.|t=Boss tùy chọn.
1|S|Nothing Goes to Waste|Hạ Puppet Scavenger.|t=Khu phụ Crimson Manor.
2|S|All Return to Dust|Hạ Lei Dang.|h
1|S|The White Shadow|Hạ Blizzard Blademaster.|t=Tùy chọn, ở Meigu Lake.
3|S|Saw It Through|Hạ Saw và the Crusher.|h
3|G|All Dreams Must End|Hạ Meng Hua.|h
1|B|Master of the Misty Waters|Hạ You Loong, Yan Qiansui và One-Eyed Archer.|t=Tùy chọn, ở Meigu Lake.
3|G|The Four Freed|Hạ cả 4 Great Puppet.|c=4
1|B|The Two Blade Masters|Hạ Zhu Yuan và Bi Feng.|t=Tùy chọn.
1|B|Three Wardens Fall|Hạ 3 Shadow Warden.|c=3
1|S|Forbidden Arts Beneath the Lake|Hoàn thành "Secrets at the Heart of the Lake".|m=Nhiệm vụ phụ.;;Làm trước khi rời vùng.
1|S|Phantom and Blade|Hoàn thành "Bloodline Awakening".|t=Thắng cả 5 trận Long Pillar.
1|B|The Last of Baishan|Hoàn thành "Secrets of the Baishan Sect".|m=Nhận trước khi hạ Bai Chilian, làm tiếp trước Yubi.;;Nhận sớm.
1|B|Together Till the End|Hoàn thành "The Journey Home".|m=Nhận ở Village of Lu.;;Nhận và làm ngay.
1|B|A Wanderer's Honor|Hoàn thành "Young Master Lan".|m=Cần Lan Manor Key ở Pangzhen.;;Làm khi ở Pangzhen.
1|B|Spectral Blade|Hoàn thành "A Severed Mindseal".|m=Nhiệm vụ 3 giai đoạn.;;Theo dõi từng giai đoạn.
1|B|The Healer's Legacy|Hoàn thành 3 nhiệm vụ: Flesh Lily, Apprentice Healer, A Healer's Mercy.|m=Chuỗi nhiệm vụ thầy thuốc.;;Làm sớm.
2|B|Lost and Found|Hoàn thành mọi yêu cầu của Quick Hand Zhang.|t=Trả kho báu theo từng vùng.
2|S|Even Trees Know Sorrow|Hoàn thành "Heart of the Banyan".|t=Thắng cả 5 thử thách Banyan.
2|B|A Tempered Ten|Tôi luyện 10 vũ khí.|c=10~t=Cần Myst ở Pangzhen.
2|B|Overwhelming Force|Nâng một vũ khí lên cấp 30.|t=Cần lò rèn ở Weeping Creek Valley.
2|B|Listen to Every Flower|Hoàn thành 10 Memory Flower.|c=10
2|S|Collector's Notes|Nhặt 30 phụ kiện.|c=30~t=Có hơn 60 món, thiếu vài món vẫn được.
2|B|Phantom Arsenal|Tôi luyện 10 Phantom Edge.|c=10
2|B|Skill Over Strength|Nâng một Phantom Edge lên cấp 30.
""", ["https://powerpyx.com/phantom-blade-zero-trophy-guide-roadmap"],
    platforms=("PS5",), aliases=["Phantom Blade 0"], expect=(1, 3, 14, 18))

# ------------------------------------------------------------------ Wuchang: Fallen Feathers
build("wuchang", "Wuchang: Fallen Feathers", "2025-07-24", P(
    6, 50, 1, False, False,
    "Soulslike khó vừa, khoảng 40 giờ nếu sao lưu save (PS Plus), 60 giờ nếu không. Có 4 kết thúc; hầu hết trophy có thể bỏ lỡ, chỉ 10 boss cốt truyện là an toàn.",
    ["Không có save tay và không đi tự do sau cốt truyện: dùng sao lưu save cloud/USB để lấy cả 4 kết thúc trong một lần chơi (không sao lưu thì cần 4 lần).",
     "Nói chuyện với Storyteller ở Zhenwu Altar sẽ khóa Vùng 1.",
     "Lựa chọn thoại sai có thể khóa kết thúc. Bamboozling Return dễ bị lỗi."]), [
    S(1, "Một lần chơi đầy đủ", "Theo hướng dẫn sưu tầm từng khu, làm đúng thoại NPC, boss tùy chọn trước điểm không quay lại."),
    S(2, "Các kết thúc", "Sao lưu save trước các lựa chọn để lấy đủ 4 kết thúc."),
    S(3, "NG+ (tùy chọn)", "Vét Bamboozling và trophy còn thiếu."),
], """
3|P|Fallen Feathers|Mở khóa tất cả trophy còn lại.
2|G|Dream's Sweet Deceit|Đạt kết thúc này.|h~m=Theo lựa chọn.;;Sao lưu save trước lựa chọn cuối.
2|G|Successor of the Bo|Đạt kết thúc này.|h~m=Bỏ qua Dragon Emperor; kết thúc này khóa vài boss.;;Lấy bằng save dự phòng.
2|G|Bound by Fate's Threads|Đạt kết thúc này.|h~m=Theo lựa chọn.;;Sao lưu save trước lựa chọn cuối.
2|G|Jarful of Medicine|Đạt kết thúc này.|h~m=Theo lựa chọn.;;Sao lưu save trước lựa chọn cuối.
1|S|Sage|Trả lời đúng cả 3 cửa câu đố.|c=3~m=Sai cửa sẽ bị dịch chuyển.;;Theo đáp án hướng dẫn.
1|S|Legendary Collector|Có đủ 24 vũ khí.|c=24~m=Một số từ nhiệm vụ NPC và thương nhân.;;Làm nhiệm vụ NPC đầy đủ.
1|S|Pendant Gatherer|Tìm đủ 31 ngọc bội.|c=31~m=Một số từ địch và thương nhân.;;Theo hướng dẫn sưu tầm.
1|S|Commander – Honglan|Gặp Honglan ở Tang Palace.|h
1|S|Eternal Glory – Zhao Yun|Hạ Zhao Yun.|m=Boss ẩn qua White-Robed Elder.;;Theo hướng dẫn boss ẩn.
1|S|Perfect Bride – Fang Ling|Hạ Fang Ling.|h
1|S|Fierce Tiger – Zhang Xianzhong|Hạ Zhang Xianzhong.|h
2|S|Dragon Emperor – Zhu Youjian|Hạ Zhu Youjian.|m=Mất nếu đi kết thúc Successor of the Bo.;;Đánh ở save khác.
2|S|Feathery Ambition – Xuanyangzi|Hạ Xuanyangzi.|m=Mất nếu đi kết thúc Successor of the Bo.;;Đánh ở save khác.
1|S|Demon of Obsession|Hạ boss bí mật.|m=Rất dễ lỡ: cần trả lời câu đố đúng.;;Theo hướng dẫn chính xác.
1|S|Monstrous Toddler – Bai Kru|Hạ Bai Kru.|m=Có thể bị bỏ qua nếu đi qua Storyteller.;;Hạ trước khi gặp Storyteller.
1|B|Vermilion Feathers – Honglan|Hạ Vermilion Feathers.|m=Boss tùy chọn.;;Hạ trước điểm không quay lại.
1|B|Bo Magus|Hạ Bo Magus.|m=Boss tùy chọn.;;Hạ trước điểm không quay lại.
1|B|I Call Thee|Triệu hồi NPC vào trận boss.|t=Cần Bone Whistle và nhiệm vụ NPC.
1|B|Bamboozling Return|Hạ đủ 20 Bamboozling trong một lần chơi.|c=20~g=Hay lỗi; thử lại ở NG+.
1|B|Quelling Madness|Hạ 6 Inner Demon.|c=6~t=Inner Demon sinh ra do chết không tính.
1|B|Discerning Eye|Mở cả 7 Benediction Gate.|c=7~t=Cửa câu đố đỏ không tính.
1|B|Well Traveled|Mở đủ 17 nâng cấp Tao Qing.|c=17
1|B|Shop of Plenty|Mở đủ 9 nâng cấp Wu Gang.|c=9
1|B|Radiant Faith|Kích hoạt đủ 50 đền.|c=50~m=Vài đền ở khu phụ ẩn.;;Theo hướng dẫn sưu tầm.
1|B|Well Met, Divines|Dâng máu ở một đền.
1|B|Disciplinary Discipline|Học một kỹ năng discipline.
1|B|Overflowing Manna|Nâng tối đa dung tích Manna Vase.|c=12~t=Cần 12 Forgotten Remembrance.
1|B|Surging Manna|Nâng tối đa hiệu lực Manna Vase.|c=10~t=Cần 10 Lost Remains.
1|B|Wielder of Power|Nâng một vũ khí lên +10.|t=Cần Red Feathers; Wu Gang bán phần lớn.
1|B|Master Raider – Man-eating Dhutanga|Hạ boss.|h
1|B|Blightweaver – Great Centipede|Hạ boss.|h
1|B|Gluttonous Monstrosity – Lu Hongliu|Hạ boss.|m=Boss tùy chọn.;;Hạ trước điểm không quay lại.
1|B|Reborn Treant – Soulwood|Hạ boss.|h
1|B|Feathered Priest – Lu Bingzhang|Hạ boss.|h
1|B|General of the North – Ai Nengqi|Hạ boss.|m=Boss tùy chọn.;;Hạ trước điểm không quay lại.
1|B|Ming General – Liu Cheng'en|Hạ boss.|h
1|B|Mistress of the Night – Huang Yan|Hạ boss.|h
1|B|South General – Liu Wenxiu|Hạ boss.|h
1|B|Bo Sorcerer|Hạ boss.|m=Boss tùy chọn.;;Hạ trước điểm không quay lại.
""", ["https://www.powerpyx.com/wuchang-fallen-feathers-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Wuchang"], expect=(1, 4, 11, 24))

# ------------------------------------------------------------------ Control Resonant
build("control_resonant", "Control Resonant", "2026-09-24", P(
    4, 45, 1, False, False,
    "4/10 (3/10 nếu bật Assist Mode), 40–50 giờ, một lần chơi. Chỉ 1 trophy bán bỏ lỡ; có đi tự do sau cốt truyện.",
    ["Không có save tay nhưng game giữ save sau mỗi nhiệm vụ chính và có 5 hồ sơ: nhân bản hồ sơ làm bản dự phòng.",
     "Be What You Want to Be: chọn đúng 9 lựa chọn ở đoạn karaoke; sai thì tải lại save cũ."]), [
    S(1, "Cốt truyện", "Phá đảo (20–30 giờ), mở mọi khu và khả năng di chuyển."),
    S(2, "Nội dung phụ", "Nhiệm vụ phụ, sưu tầm theo từng khu, FBC Task."),
    S(3, "Dọn dẹp", "Huấn luyện ở the Gap, chế Artifact, Aberrant Strength 100, rồi Graffiti Artist."),
], """
3|P|Interdimensional Protector|Mở khóa tất cả trophy còn lại.
3|G|Graffiti Artist|Hạ mọi Resonant và Hedron, hoàn thành bức Mural.|t=Trophy khó nhất.
1|S|Repeating, Refracting|Hạ Hedron.|h
1|B|Stop it at the Source|Cắt mọi Hedron Link.|h
1|B|The First Link|Cắt Pattern Link đầu tiên.|h
1|B|Sibling Reunion|Hoàn thành mọi Fault Ritual.|h
1|B|Enemy of My Enemy|Giúp CFD.|h
1|B|Rescue Mission|Giải cứu Arish.|h
2|B|Honorable Discharge|Hạ Resonant ở Unknown.|t=Boss khu tùy chọn.
2|B|Astral Reconfiguration|Hạ Resonant ở Underpass.|t=Cần khóa Spire.
2|B|Insidious Growth|Hạ Resonant ở Park.|t=Nhiệm vụ nấm mốc.
1|B|Thermal Termination|Hạ Resonant ở Central.|h
1|B|Curtain Fall|Hạ Resonant ở West Incursion.|h
1|B|Artistic Liberation|Hạ Resonant ở Downtown.|h
3|S|Astral Potency|Đạt Aberrant Strength 100.|c=100
2|S|Versatile Expert|Mở 30 Talent.|c=30~t=Mua ở the Gap.
2|S|Personal Development|Nhặt 12 mảnh Health Upgrade (4 nâng cấp).|c=12~t=Mở thùng hình chú hề.
2|S|Zone Warden|Mở 40 Zone Upgrade.|c=40
2|S|Astral|Nhặt 12 mảnh Power Upgrade (4 nâng cấp).|c=12~t=Mở thùng kim loại.
3|S|Combat Rediness|Trang bị kỹ năng ở cả 6 ô.|t=Cần token Pope's Research.
3|S|Paranatural Artisan|Chế tạo 30 Artifact.|c=30~t=Chế lặp món rẻ.
2|B|Diligent Consultant|Hoàn thành 20 FBC Task.|c=20~t=Bất kỳ 20 trong 42.
2|S|Form Over Function|Có 12 món trang phục.|c=12~t=Thương nhân, arcade, mã code.
2|S|Panopticon Intern|Hoàn thành 6 nhiệm vụ Altered Items.|c=6
2|B|Be What You Want to Be|Cứu mọi người ở đoạn karaoke.|m=Cần đúng 9 lựa chọn.;;Sai thì tải lại save trước đó.
2|S|Threshold Researcher|Hoàn thành Unsupervised Science, The Last Taxi, Crossing the Threshold.
2|S|Budding Analyst|Hoàn thành Pope's Research.|t=Ở khu Unknown.
2|S|Work-Life Balance|Hoàn thành đủ 11 Dylan's Sketchbook.|c=11
2|S|Dog's Best Friend|Tìm thú bông của chó ở cả 8 khu rồi tương tác ở the Gap.|c=8
2|S|Backroom Espionage|Ghé đủ 6 Secret Hideout.|c=6
2|S|Budding Mycologist|Hoàn thành chuỗi nhiệm vụ nấm mốc.
3|B|Astral Adept|Nâng tối đa một Aberrant Form.
3|B|Field Control|Đạt cấp 5 ở mọi khu.
3|B|Paranatural Craftsman|Trang bị 3 Artifact.|c=3
3|B|Psychic Domination|Điều khiển một địch Breaker.|t=Cần 3 lượt sạc.
3|B|Intense Precision|Giữ Dominance 60 giây.|t=Farm địch huấn luyện ở the Gap.
3|B|Paranatural Agility|3 lần né hoàn hảo trong 6 giây.|t=Nâng Dodge Window 400 cho dễ.
1|B|Love to Deep Dive|Vào the Gap 3 lần trong 5 phút.|c=3
2|B|SHÜM!|Chơi xong một game arcade.
3|B|Out of Uniform|Trang bị trang phục ở mọi ô.|t=Mua kính ở thương nhân Downtown.
1|B|Up to the Task|Hoàn thành một World Feat.
1|B|FBC Recruit|Hoàn thành một FBC Task.
1|B|Core Competency|Nhặt một Health hoặc Power Upgrade.
1|B|Field Work|Đạt cấp 3 ở một khu.
1|B|Finalization Protocol|Mua một Combo Finisher (Aberrant Strength 15+).|t=Cột lớn ở the Gap.
1|B|Paranatural Apprentice|Chế tạo một Artifact.|t=Giếng nhỏ ở the Gap.
1|B|Promising Recruit|Mở một Talent.|t=Vòng đá ở the Gap.
1|B|Astral Construction|Mua một Aberrant Upgrade.
1|B|Parautilitarian|Có Combat Ability đầu tiên.
1|B|Assigned to Accept|Nhận Aberrant.|h
""", ["https://powerpyx.com/control-resonant-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["CONTROL Resonant", "Control 2"], expect=(1, 1, 16, 32))

# ------------------------------------------------------------------ Hades II
build("hades_2", "Hades II", "2026-04-14", P(
    5, 70, 1, False, False,
    "Roguelite, 70+ giờ, không có trophy bỏ lỡ, không cần Death Mode (Fear). Nhiều trophy phụ thuộc may rủi (thần xuất hiện, cá ngẫu nhiên).",
    ["Mở Bề mặt (Surface) sớm: vài nguyên liệu chỉ có ở một cõi.",
     "Vài trophy cần NPC nhận quà (Bath Salts, rượu, Astragaloi); NPC không nhận thì đưa người khác.",
     "Dressed to Kill: trang phục Arachne không được vỡ trước trận cuối."]), [
    S(1, "Cốt truyện", "Phá đảo Underworld và Surface, mở các tiện ích ở Crossroads."),
    S(2, "Lời tiên tri", "Làm các Prophecy, kết bạn 10 đồng đội, câu cá, nâng Arcana và Familiar."),
    S(3, "Hậu game", "Epilogue, Vow of Rivals, Chaos Trial, Fear 8 và 16, hạ Chronos với mọi vũ khí và Arcana."),
], """
3|P|Goddess of Nightmares|Mở khóa tất cả trophy còn lại.
1|B|Witch of the Woods|Hoàn thành Erebus.|h
1|B|Witch of the Depths|Hoàn thành Oceanus.|h
1|B|Witch of the Plains|Hoàn thành Fields of Mourning.|h
1|S|Witch of the Abyss|Hoàn thành Tartarus.|h
1|B|Witch of the Outskirts|Hoàn thành City of Ephyra (Surface).|h
1|B|Witch of the Waters|Hoàn thành Rift of Thessaly (Surface).|h
1|B|Witch of the Mountains|Hoàn thành Mount Olympus (Surface).|h
1|S|Witch of the Clouds|Hoàn thành Summit (Surface).|h
2|B|So Mote It Be|Thực hiện 50 Incantation ở Crossroads Cauldron.|c=50
2|B|Soothing Soak|Đưa một đồng đội tới Hot Springs.|t=Tặng Bath Salts.
2|B|Catch of the Night|Đưa một đồng đội tới Fishing Pier.
2|B|Ambrosia for Two|Đưa một đồng đội tới Taverna.
2|B|Close Comrades|Kết bạn với 10 đồng đội.|c=10
2|B|Hand of the Fates|Hoàn thành 60 Minor Prophecy.|c=60
2|B|Mind for Magick|Đạt 30 Grasp ở Altar of Ashes.|c=30
2|B|Breadth of Knowledge|Lời tiên tri 'Breadth of Knowledge' (mở mọi Arcana).
3|B|Unassailable Insight|Nâng tối đa mọi Arcana.
2|B|The Arms of Night|Lời tiên tri 'The Arms of Night' (mở cả 6 vũ khí).|c=6
3|S|The Unseen Sentinel|Lời tiên tri 'The Unseen Sentinel' (mở và nâng tối đa mọi vũ khí).
2|B|Familiar Confidant|Lời tiên tri 'Familiar Confidant'.
2|B|Animal Whisperer|Có đủ mọi Familiar.|c=5
3|B|Beast Master|Nâng tối đa mọi Familiar.
2|B|Giving Back|Kiếm 10.000 Kudos.|c=10000
3|S|Sentimental Value|Có đủ mọi Keepsake.
3|B|Infinite Possibility|Hoàn thành 20 Chaos Trial.|c=20
3|B|Improbable Outcomes|Lời tiên tri 'Improbable Outcomes'.
3|B|Chaos in Hell|Hoàn thành Trial 'Great Chaos Below'.
2|B|Natural Talent|Lời tiên tri 'Natural Talent' (qua vùng đầu không bật Arcana).
3|B|Unfinished Business|Lời tiên tri 'Unfinished Business' (chuỗi Odysseus).
3|B|Haunted by the Past|Lời tiên tri 'Haunted by the Past' (Dora và Prometheus).
3|B|Soundest of Sleepers|Lời tiên tri 'Soundest of Sleepers' (đánh thức Hypnos).
3|B|Silk and Spitefulness|Lời tiên tri 'Silk and Spite' (chuỗi Arachne).
3|B|Voice and Vanity|Lời tiên tri 'Voice and Vanity' (Narcissus và Echo).
3|B|Denizens of the Depths|Lời tiên tri 'Denizens of the Depths' (câu 20 loại cá).|c=20
3|S|Unrivaled Prowess|Lời tiên tri 'Unrivaled Prowess' (hạ đủ 8 boss Vow of Rivals).|c=8
3|G|Sword of the Night|Lời tiên tri 'Sword of the Night' (hạ trùm cuối Surface bằng mỗi vũ khí).
3|S|Arcana of the Ages|Lời tiên tri 'Arcana of the Ages' (hạ Chronos với mỗi lá Arcana).
3|S|Bearing Dark Gifts|Lời tiên tri 'Bearing Dark Gifts'.
3|B|Born to Win|Lời tiên tri 'Born to Win'.
2|B|Fair Fight|Thắng 1.000 vàng khi thi với Nemesis.|c=1000
3|B|Unfamiliar Forms|Đổi ngoại hình mọi Familiar.
2|B|Sheep's Clothing|Hạ một Sister of the Dead khi đang bị Twilight Curse (hóa cừu).
2|B|Breaking Up the Band|Dùng Night Bloom hồi sinh một Siren.
3|B|Dressed to Kill|Tới trận cuối trong trang phục Arachne.|t=Đừng để trang phục vỡ trước trận cuối.
3|S|Behold Night's Champion|Nhận Gift of the Veil đầu tiên.|t=Qua cả Surface và Underworld với ít nhất 8 Fear.
3|S|Mercy, Night's Executioner|Nhận Gift of the Veil thứ hai.|t=Qua cả hai cõi với ít nhất 16 Fear.
3|S|Elysian Glory|Thắng Contest of Champions.
3|G|Death to Chronos|Hoàn thành sứ mệnh của Công chúa Âm phủ.|h~tag=grind
3|S|Golden Age|Tới phần kết (epilogue) của câu chuyện.|h
""", ["https://www.giga.de/games/hades-2-platin-trophaee-benoetigt-viel-zeit-und-etwas-glueck--01KP66WM96C1KN8ZZVPV1KQS7C",
      "https://store.epicgames.com/achievements/hades-ii"],
    platforms=("PS5",), aliases=["Hades 2"], expect=(1, 2, 11, 36))

# ------------------------------------------------------------------ Hollow Knight: Silksong
build("silksong", "Hollow Knight: Silksong", "2025-09-04", P(
    8, 60, 3, False, True,
    "Khó. Nên chia 3 lần chơi: một lần dưới 5 giờ (Speedrunner), một lần 100% dưới 30 giờ, một lần còn lại không tính giờ. Speedrunner là trophy khó nhất.",
    ["Speedrunner và Speed Completion tính theo giờ trong game.",
     "Các kết thúc khác nhau có trophy riêng: giữ save trước trận cuối."]), [
    S(1, "Lần 1: dưới 5 giờ", "Speedrunner và Weaver Queen, kèm Equipped, Bound, Claimed."),
    S(2, "Lần 2: 100% dưới 30 giờ", "Speed Completion và các trophy sưu tầm liên quan."),
    S(3, "Lần 3: thong thả", "Các kết thúc còn lại, nhiệm vụ phụ, Bellway, Ventrica, các trận Lace."),
], """
3|P|Pharloom's Heart|Mở khóa tất cả trophy còn lại.
1|G|Weaver Queen|Hạ Grand Mother Silk và trói sức mạnh của bà.|h
3|G|Snarled Silk|Hạ Grand Mother Silk và giam bằng Soul Snare.|h
3|G|Twisted Child|Hạ Grand Mother Silk khi đang bị nguyền.|h
3|G|Sister of the Void|Hạ Lost Lace và giải phóng Pharloom.|h
2|G|Completion|Hoàn thành 100% game.|tag=grind
2|S|Arsenal|Có mọi Tool.
2|S|Woven|Có mọi Silk Skill.
2|S|Consumed|Có mọi Crest.
2|S|Masked|Có mọi Mask Shard.
2|S|Extended|Có mọi Spool Fragment.
3|S|True Hunter|Nhận Hunter's Memento.
2|S|Fleafriend|Cứu mọi con bọ chét lạc và nhận quà cuối.
3|S|Entwined|Trói Eva.|h
3|S|Remembrance|Lấy Everbloom trong một ký ức xa xăm.|h
2|S|Passing of the Age|Thực hiện ước nguyện của Herald.
1|S|Speedrunner|Phá đảo dưới 5 giờ.|tag=grind~t=Trophy khó nhất; chạy riêng một lần.
2|S|Speed Completion|Hoàn thành 100% dưới 30 giờ.
1|B|Equipped|Có Tool đầu tiên.
1|B|Bound|Có Silk Skill đầu tiên.
1|B|Claimed|Có Crest đầu tiên.
2|B|Protected|Có 4 Mask Shard.|c=4
2|B|Restored|Có 2 Spool Fragment.|c=2
2|B|Regenerated|Có mọi Silk Heart.
2|B|Cartographer|Có bản đồ của mọi khu.
3|B|Connected|Mở mọi Bellway của Pharloom.
3|B|Transported|Mở mọi Ventrica Station của Citadel.
2|B|Keen Hunter|Thực hiện ước nguyện của Nuu.
2|B|Flea Finder|Cứu một nửa số bọ chét lạc.
3|B|Liberated|Hạ Bell Beast.|h
3|B|Pharloom's Welcome|Hạ Lace ở Deep Docks.|h
3|B|White Knight|Hạ Lace ở Cradle.|h
2|B|Granted|Thực hiện ước nguyện đầu tiên.
3|B|Harmonious|Học bài hát Threefold của Citadel.
""", ["https://game8.co/games/Hollow-Knight-Silksong/archives/546268"],
    platforms=("PS4", "PS5"), aliases=["Silksong", "Hollow Knight Silksong"], expect=(1, 5, 12, 16))
