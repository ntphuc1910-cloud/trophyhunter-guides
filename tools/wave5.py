"""Đợt 5: bom tấn 2025–2026 (phần A): Saros, Pragmata, Nioh 3, Silent Hill f."""
from guidelib import build, S, P

# ------------------------------------------------------------------ Saros
build("saros", "Saros", "2026-04-30", P(
    4, 25, 1, False, False,
    "Roguelite của Housemarque, 20–25+ giờ. Không có độ khó, bật Unlimited Protection Modifiers (mở sau khu 2) để dễ hơn mà không mất trophy.",
    ["Không có save tay (autosave kiểu roguelite).",
     "Có người báo bỏ qua Banyan Tree trong cốt truyện có thể lỡ Shattered Glass (chưa xác minh): vào Banyan Tree khi gặp."]), [
    S(1, "Act 1", "Hạ 2 Overlord đầu để mở Carcosan modifier; bắt đầu gom Halcyon, Integrity Augment, kill vũ khí."),
    S(2, "Cốt truyện", "Hạ các Overlord còn lại, chạy Nightmare Gate, farm Halcyon ở Yellow Shore."),
    S(3, "Epilogue & dọn dẹp", "Hoàn thành Epilogue, chạy lại biome để lấy trophy còn thiếu."),
], """
3|P|The Sun Is Forever|Mở khóa tất cả trophy còn lại.
1|S|Prophet|Hạ Overlord ở Shattered Rise.|h~t=Dùng nâng cấp Armor Matrix như Second Chance.
1|B|Bastion|Hạ Overlord ở Ancient Depths.|h~t=Dùng bệ nhảy để tránh tường Nova.
1|B|Rhabdom|Hạ Overlord ở Shattered Descent.|h
1|B|Legion|Hạ Overlord ở Blighted Marsh.|h~t=Đỡ (parry) đạn Nova bắn ngược lại boss.
2|S|Architect|Hạ Overlord ở Desecrated Fortress.|h
2|S|Shepherd|Hạ Overlord ở Acolyte's Haven.|h~t=Hấp thụ đạn xanh, đỡ đạn đỏ.
2|S|Priestess|Hạ Overlord ở Cathedral.|h~t=Rung chuông đỏ ở pha 2 và 3.
2|S|King|Hạ Overlord ở Yellow Shore.|h~t=Đánh cận chiến các khiên vàng.
3|G|Let Go|Xong Epilogue rồi hạ King lần nữa.|h~t=Đi qua cổng, đừng kết liễu hắn.
1|B|Never Let Go|Hoàn thành Act 1.|h
2|B|Into Yellow|Hoàn thành Act 2.|h
2|B|The Blazing Throne|Hoàn thành Act 3.|h
1|B|Strange Is The Night|Vào Banyan Tree một lần.|t=Mở sau Bastion.
2|S|Shattered Glass|Hoàn thành cả 4 sự kiện ở Banyan Tree.|c=4~t=Vào Banyan Tree mỗi khi xuất hiện trong cốt truyện.
3|G|Nightmare Strands|Hoàn thành cả 7 Nightmare Gate một lần.|c=7~t=Vài cổng cần Grapple.
3|S|Full Arsenal|Mọi vũ khí chính và Power Weapon, mỗi loại 25 kill.|t=Xem thanh sử dụng trong Databank.
2|S|Bullet Paradise|Hạ 1.995 địch thường.|c=1995
3|B|Carcosan Cartographer|33 chuyến thám hiểm có Carcosan modifier.|c=33~t=Shattered Descent nhanh nhất.
3|S|Soltari R&D|Bắn thử mọi trait/biến thể vũ khí.|t=Nhặt và bắn thử mọi thứ.
2|S|Break The Cycle|Hấp thụ 2.021 viên đạn bằng khiên.|c=2021
2|S|Reinforced Carapace|Nhặt 20 Integrity Augment.|c=20
2|S|Eclipse's Gift|Nhặt 70 Halcyon.|c=70~t=Luôn chọn Halcyon ở rương đỏ.
2|B|Carcosan Conqueror|Hạ 10 địch Alpha.|c=10
2|S|Catch And Release|Hấp thụ 3 thanh Power rồi hạ địch bằng Power Weapon.|t=Cần 90+ Power.
3|S|Untouchable|Qua một biome không mất máu (trừ corruption) và không mất Adrenaline.|t=Để cuối; modifier giúp dễ hơn.
1|B|Second Chance|Dùng Second Chance một lần.|t=Mua bằng 2 Halcyon ở Armor Matrix.
1|B|Approach Vector|Đánh cận chiến trên không vào địch có khiên.
2|B|OverDriven|Hạ 30 địch bằng Overdrive trong một vòng.|c=30
2|B|Countermand|Làm choáng 2 địch bằng một lần đỡ.
2|B|Enforcer|Hạ 7 địch trong 5 giây bằng Handcannon.|c=7
2|B|Relentless|50 phát Rifle trúng liên tiếp.|c=50
2|B|Spread The Cost|7 phát shotgun liên tiếp trúng hết đạn chì.|c=7
2|B|Vicious Circle|Chakram trúng 4 địch trong 2 giây.
2|B|All Shall Bow|Nỏ trúng 3 địch cùng lúc.
2|B|Broadside|Hạ 5 địch bằng một phát Prominence.
2|B|Atrophy|Hạ 5 địch cùng lúc bằng Dispiritor.
2|B|Angle Of Attack|Hạ địch bằng đạn Nova Lance bật tường.
2|B|Radiance|Hạ 3 địch cùng lúc bằng Illumine.
2|S|Fatal Triptych|Chết 3 lần trong một vòng.|t=Dùng Second Chance giữa các lần chết.
2|S|War Within|Đạt corruption tối đa và sống sót.|t=Cầm Power Weapon nhưng đừng dùng.
2|B|Never Enough|Nhặt 20 Halcyon ở Yellow Shore.|c=20
2|B|Fall From Grace|Hạ địch bằng môi trường, không bắn.|t=Đỡ đạn đỏ khi chúng đứng trên khe vực.
2|B|Vincible|Qua một biome không dùng khiên.
1|B|Come Back Stronger|Chết lần đầu tiên.
""", ["https://www.powerpyx.com/saros-trophy-guide-roadmap/"],
    platforms=("PS5",), expect=(1, 2, 16, 26))

# ------------------------------------------------------------------ Pragmata
build("pragmata", "Pragmata", "2026-04-17", P(
    6, 30, 2, False, True,
    "Khó vừa, khoảng 30 giờ, 2 lần chơi: một lần độ khó bất kỳ và một lần Lunatic (không mở trong New Game+).",
    ["You're Not Getting Away That Easy có thể bỏ lỡ: Sweeper xuất hiện ngẫu nhiên, gặp là hạ ngay.",
     "Có 10 ô save tay: giữ save trước trận cuối."]), [
    S(1, "Lần 1 + sưu tầm", "Phá đảo và gom sưu tầm (12–15 giờ)."),
    S(2, "Unknown Signal", "100% từng khu, boss mạnh hơn, 10 thử thách; lắp Black Box cho kết thúc."),
    S(3, "Lunatic", "Chơi lại cốt truyện ở Lunatic (khoảng 10 giờ, tùy kỹ năng)."),
], """
3|P|Pragmata|Mở khóa tất cả trophy còn lại.
1|B|Rendezvous|Tới Shelter.|h
1|B|Power Trip|Khôi phục điện.|h
1|B|The Purr-fect Guide|Tới Comms Tower.|h
1|B|Another Pragmata|Gặp cô bé bị mắc kẹt.|h
1|B|Entrusted Memory|Lấy mã dừng.|h
1|B|Mission Unveiled|Tới Nexus Tower.|h
1|B|Awakening|Sửa Diana.|h
1|B|Sentinel Breach|Hạ Sentinel.|h
1|G|Our Promise|Phá đảo ở độ khó bất kỳ.|h
2|G|The Right Man for the Job|Hoàn thành Unknown Signal.|t=Lắp mod Black Box cho trùm cuối.
3|G|Lunar Supremacy|Phá đảo ở Lunatic.|tag=difficulty~t=Trophy khó nhất.
1|B|Small Talk|Nói chuyện với Diana ở Shelter.
1|B|Thanks for Everything!|Nhận một bức tranh từ Diana.|t=Tặng REM cho cô bé; có 4 bức.
1|B|Peekaboo|Thắng trò trốn tìm với Diana.
1|B|For Me?|Tặng một REM làm quà.
2|B|Replicating Extraordinaire!|Hoàn thành một bộ REM.
2|S|Blackout!|Hoàn thành một Cabin Stamp Board.|t=Cần 9 Cabin Coin cho bảng đầu.
2|B|Mister Simulator|Hoàn thành mục tiêu chính của một Training Sim.
2|G|Master of the Simulator|Hoàn thành mục tiêu chính của mọi Training Sim.|c=30
2|S|Red-Zoned and Loving It|Chiếm một Red Zone.|t=Cần Red Gate Key.
1|B|You're Not Getting Away That Easy|Hạ một bot Sweeper.|m=Sweeper xuất hiện ngẫu nhiên.;;Gặp là hạ ngay.
1|B|Wall? What Wall?|Tìm một Holo-Wall.
1|B|Well Spotted!|Bắn một Mini Cabin.
2|G|Mini-Hunter Supreme|Bắn đủ 15 Mini Cabin.|c=15~t=3 cái mỗi khu, không có ở Advanced Pragmatics.
1|B|Top-Shelf Item|Nâng vũ khí bằng Pure Lunum.
1|S|Can't Stop, Won't Stop|In mọi vũ khí, node và kỹ năng trong cốt truyện.|t=Cấp 1 là đủ.
2|B|Cradle Surveyor|Đạt 100% một khu.|t=Mọi sưu tầm trừ Mini Cabin.
2|B|Escape Artist|Mở mọi cửa thoát hiểm.
2|B|A Lunar Challenge|Hoàn thành thử thách Unknown Signal đầu tiên.
1|S|Round 'Em Up|Hạ 3 địch cùng lúc bằng Lim Recycler.|t=MPA 05 hoặc Training Sim 10.
1|S|Courage in Desperation|Đẩy lùi LunaDigger ở Lunum Mines.|t=Nhảy xuống để dụ nó ra.
1|S|Can I Borrow That?|Cướp khiên của bot Defender bằng Confuse.|t=Lunum Mines 03.
1|S|Clean Up on Aisle Three|Tẩy sạch 3+ địch bị nhiễm cùng lúc.|t=Có từ Central Port.
2|S|IT'S OVER 6000!|Gây 6.000 sát thương súng trong một giây.|t=Training Mission 07.
2|S|Who Needs Guns!?|Gây 3.000 sát thương hack trong một lần hack.|t=Chip Offense Mode; trận cuối cũng được.
""", ["https://www.powerpyx.com/pragmata-trophy-guide-roadmap/"],
    platforms=("PS5",), expect=(1, 5, 9, 21))

# ------------------------------------------------------------------ Nioh 3
build("nioh_3", "Nioh 3", "2026-02-06", P(
    5, 50, 1, False, False,
    "Trung bình, 40–60 giờ, một lần chơi, không có trophy bỏ lỡ. Phần lớn là sưu tầm theo từng vùng (Kodama, đền, suối nước nóng, Jizo, Scampuss, Chijiko...).",
    ["Chỉ có một autosave, không save tay.",
     "Kodama đôi khi không xuất hiện: khởi động lại game hoặc đổi bản đồ."]), [
    S(1, "Cốt truyện + sưu tầm", "Gom sưu tầm từng vùng, đạt Exploration Level 4 để tự đánh dấu phần còn lại."),
    S(2, "Chiến đấu & hệ thống", "Burst Break, Ninjutsu, Arts, vũ khí Crucible, Soul Core, triệu hồi yokai."),
    S(3, "Hậu game", "Myth còn lại, boss Demon ẩn, nhiệm vụ veteran, Dung Ball để cuối."),
], """
3|P|You Are Nioh|Mở khóa tất cả trophy còn lại.
3|G|Answering to the People|Hoàn thành mọi Myth.|t=Hai Myth ẩn phải tự tìm.
1|B|Budding Talent|Đạt cấp 10.
2|B|Grizzled Veteran|Đạt cấp 100.
1|B|Wanderer in Time|Xong nhiệm vụ chính đầu tiên.|h
1|B|Guiding Mirror|Nhận Guiding Mirror từ Ii Naotora.|h
1|B|The Old Tiger Departs|Phá Crucinite của Takeda Shingen.|h
1|B|Unbreakable Cause|Phá Crucinite của Minamoto no Yoritomo.|h
1|B|The Queen's Eyes Open|Phá Crucinite của Himiko.|h
1|B|What Must Be Done|Phá Crucinite của Tokugawa Yoshinobu.|h
1|B|Delusion Destroyed|Phá Crucinite của Hiruko.|h
1|G|As Shogun|Trở thành shogun thứ ba.|h
2|B|Crucible Arts Adopter|Học Martial Art từ vũ khí Crucible.|t=Tăng độ thân thuộc vũ khí tối đa.
2|B|Arts Proficiency|10 kill bằng Strong Attack hoặc Martial Art cường hóa.|c=10
2|B|Ninjutsu|10 kill bằng Ninjutsu.|c=10~t=Đòn cuối phải là Ninjutsu.
2|B|Burst Break|10 lần Burst Break.|c=10~t=Bấm R2 đúng lúc đòn đỏ chạm tới.
1|B|Guardian Spirit's Aid|Burst Break bằng Guardian Spirit lần đầu.|t=Mở sau Takeda Shingen.
2|B|Yokai Manipulator|Triệu hồi yokai bằng Summoning Seal.|t=Cần Soul Core đã thanh tẩy.
1|S|Devotee|Mở mọi đền có tên và tượng Bồ Tát.|t=Đi gần là mở.
1|B|Explorer|Đạt Exploration Level 4 ở một vùng.
1|B|Masterful Pupil|Hạ một master.
3|S|A God Among Men|Hạ mọi master.
2|B|Armor's Real Value|Kích hoạt hiệu ứng đủ bộ giáp.
2|B|Latest Masterpiece|Rèn một món.|t=Mở Eternal Rift trước.
2|B|Match Made in Heaven|Soul Match một lần.|t=Cần Myth "A Fierce Flame".
2|B|Remodeler|Tân trang một món.|t=Thợ rèn ở Eternal Rift.
1|B|Keen-Eyed|Vuốt ve một Chijiko.
1|S|Eagle-Eyed|Vuốt ve mọi Chijiko.
1|B|Unimpeded|Dùng mọi loại Spirit Vein.
2|B|Teamwork|Xong 3 nhiệm vụ cùng NPC hoặc Expedition.|c=3~t=Acolyte tính khi chơi một mình.
2|B|A Scampuss's Best Friend|Tặng Furball cho Scampuss lớn.|t=Ở Eternal Rift.
1|B|Spa Healer|Tắm suối nước nóng đầu tiên.
1|S|Spa Lover|Tắm mọi suối nước nóng.
1|S|Kodama Leader|Dẫn mọi Kodama về nhà.|g=Kodama đôi khi không hiện; khởi động lại game.
1|S|Visiting the Six Jizo|Cầu nguyện ở cả 6 tượng Jizo.|c=6
1|S|Scampuss Enthusiast|Vuốt ve mọi Scampuss.
1|B|Soul Core Owner|Thanh tẩy một Soul Core.|t=Mang tới đền bất kỳ.
1|B|Base Captured|Chiếm một căn cứ địch.
1|S|Total Control|Chiếm mọi căn cứ địch.
1|B|Lesser Crucible Cleanser|Thanh tẩy một Lesser Crucible.
1|S|Lesser Crucible Eradicator|Thanh tẩy mọi Lesser Crucible.
3|B|Kunimatsu's Pride|Hạ Demon of Pride.|t=Boss ẩn ở Warring States; để sau cốt truyện.
3|B|Kunimatsu's Envy|Hạ Demon of Envy.|t=Boss ẩn ở Heian.
3|B|Kunimatsu's Obsession|Hạ Demon of Obsession.|t=Boss ẩn ở Bakumatsu.
3|B|Senji Toyo|Hoàn thành Myth "Memories in the Blade".|t=Tìm 3 thanh kiếm ẩn.
2|B|Ruckus in the Sanctuary|Bắn hết quạ và hạ Otoroshi.|t=Nhiệm vụ Black Feather Sanctuary; chơi lại được.
2|B|Pain, Pain, Go Away|Đẩy lùi đòn chim của Murakumo.|t=Nhiệm vụ A Sinister End.
2|B|Distant Memories|Xem cảnh suối nước nóng ở hai nhiệm vụ.|t=Dark Roots, rồi Apparition of Ryotan Temple.
3|B|Like-Minded Friends|Làm hài lòng Toriyama Sekien trong Seeking Rare Yokai.|t=Cần Yokai Horde Picture Scroll trước.
3|S|Dung Ball Roller|Tặng 30 Dung Ball cho Tatsumaro.|c=30~t=Farm ong; để cuối cùng.
3|B|Nothing Left to Learn|Hoàn thành cả hai nhiệm vụ veteran.|t=Cần xong Novice và Adept trước.
""", ["https://www.powerpyx.com/nioh-3-trophy-guide-roadmap/"],
    platforms=("PS5",), expect=(1, 2, 10, 38))

# ------------------------------------------------------------------ Silent Hill f
build("silent_hill_f", "Silent Hill f", "2025-09-25", P(
    6, 35, 3, False, True,
    "Khó vừa, 30–40 giờ, 3 lượt chơi đầy đủ + 1 lượt ngắn. 36 trophy có thể bỏ lỡ (mọi trophy ngoài cốt truyện), 5 kết thúc.",
    ["Trophy độ khó hành động cộng dồn (Lost in the Fog gồm cả Story/Hard), nhưng độ khó giải đố thì không: phải xong từng mức.",
     "Có 10 ô save tay + 3 autosave: luôn lưu file Clear sau mỗi kết thúc.",
     "Một số trophy có thể không mở khi chơi offline."]), [
    S(1, "Lượt 1 (NG)", "Action Story + Puzzle Story; sưu tầm NG, kết thúc 1, lưu file Clear."),
    S(2, "Lượt 2 (NG+)", "Puzzle Hard; sưu tầm NG+, kết thúc 2, 3 và 5; lưu file Clear sau kết thúc 2 và 3."),
    S(3, "Lượt 3 (NG+2)", "Action và Puzzle Lost in the Fog; kết thúc 4 và tài liệu còn lại."),
    S(4, "Dọn dẹp", "Chơi lại từ file Clear NG+2 để lấy trophy lẻ còn thiếu."),
], """
4|P|I Still Have Wings|Mở khóa tất cả trophy còn lại.
1|B|Surrounded by Fog|Cốt truyện.|h
1|B|The Fox's Guidance|Cốt truyện.|h
1|B|Scarecrows' Whispers|Cốt truyện.|h
1|B|Cleansed|Cốt truyện.|h
1|B|On the Way to School|Cốt truyện.|h
1|B|Shell of the Past|Cốt truyện.|h
1|B|The Farewell Party|Cốt truyện.|h
1|B|A Dangerous Path|Cốt truyện.|h
1|B|Plucked Wings|Cốt truyện.|h
1|B|Parting on Good Terms|Cốt truyện.|h
1|B|Solar & Lunar Eclipse|Cốt truyện.|h
1|B|The Path of Self-Preservation|Cốt truyện.|h
1|B|The Path of Exultation|Cốt truyện.|h
1|B|Coming Home to Roost|Đạt kết thúc 1.|h
2|S|Fox's Wedding|Đạt kết thúc 2.|h~t=Không dùng Red Capsule, lấy Sacred Sword (thanh tẩy hoặc bỏ lại), nhặt Agura no Hotei-sama.
2|S|The Fox Wets Its Tail|Đạt kết thúc 3.|h~t=Không dùng Red Capsule, lấy Sacred Sword nhưng không thanh tẩy.
3|G|Ebisugaoka in Silence|Đạt kết thúc 4.|h~t=Cần save đã có 2 kết thúc, không Red Capsule, thanh tẩy kiếm, dâng Brooch cho Ancient Jizo.
2|B|The Great Space Invasion!|Đạt kết thúc 5 (UFO).|h~t=Nghe phát thanh UFO, đọc áp phích và bài review. Không tính trophy độ khó.
1|B|Thankful to Be Here|Phá đảo Action Story trở lên.|tag=difficulty
2|B|Grateful for a Worthy Foe|Phá đảo Action Hard trở lên.|tag=difficulty
3|S|Clear Skies|Phá đảo Action Lost in the Fog.|tag=difficulty~t=Đừng hạ độ khó khi game gợi ý sau nhiều lần chết.
1|B|Intellectual Pursuits|Phá đảo Puzzle Story.|tag=difficulty
2|B|Wise Researcher|Phá đảo Puzzle Hard.|tag=difficulty
3|S|Puzzle Master|Phá đảo Puzzle Lost in the Fog.|tag=difficulty
1|B|Like the Fleeing Hare|Thoát Fog Monster ở Ebisugaoka không bị trúng đòn.|m=;;Thoát lại nếu bị trúng (tải checkpoint).
1|B|Untouchable|Mở Shrine Vault không bị trúng đòn.|m=Boss Shrine Path.;;Dễ hơn ở NG+.
1|B|Acupuncture Specialist|Giải câu đố bù nhìn không sai lần nào.|m=;;Sai thì thoát ra và làm lại từ đầu khu.
1|B|A Federal Offense|Mở hộp thư nhà Igarashi.|m=;;Chìa khóa gần Sennensugi Shrine.
1|B|The Sound of Silence|Hạ Sakuko không trúng đòn chuông suzu.|m=;;Đâm để ngắt mỗi lần lao tới.
1|B|Go Away! You'll Ruin the Shop's Reputation!|Hạ quái khổng lồ ở cửa hàng tạp hóa.|m=;;Dụ quái nhỏ ra trước.
1|B|No One Left Behind|Chặn 8 địch hồi sinh dưới ánh đèn lồng xanh.|c=8~m=Đoạn Eastern Worship Hall.;;Lưu trước đoạn này.
1|B|Agile Escape|Thoát Fog Monster ở Sugisato không bị trúng đòn.|m=;;Thoát ra và làm lại trước các con hét.
1|B|Echoes of Jealousy|Hạ Rinko mà không bị con rối gây sát thương.|m=;;Diệt nhanh con rối khi chúng chậm lại.
1|B|O Divine Tree|Tìm cây tuyết tùng ngàn năm.|m=Lần ghé thứ 4 hoặc 5.;;Theo hướng dẫn sưu tầm.
1|B|Just Shut Up for Once, Dad!|Hạ người cha trước người mẹ.|m=;;Bỏ qua boss nhỏ hơn.
1|B|Sly Like the Fox|Giải câu đố Inari không sai lần nào.|m=Treasure Hall.;;Sai thì làm lại.
1|B|Where Are You Going?|Đuổi kịp Fog Monster 3 lần.|c=3~m=Lần ghé Ebisugaoka thứ 6.;;Lưu trước đoạn này.
1|S|The Bird that Flies Highest|Hạ Shiromuku mà không chết.|m=Chỉ ở kết thúc 1.;;Blessed Hand Mirror giúp ích.
2|S|Fox Tamer|Hạ mọi quái triệu hồi trước Shichibi.|m=Trận ở kết thúc 2.;;Lưu trước trận.
2|S|Puppetmaster|Hạ Tsukumogami không trúng mũi tên.|m=Trận ở kết thúc 2.;;Lưu trước trận.
3|S|God Slayer|Hạ cả hai boss trong 10 phút.|m=Trận cuối kết thúc 4.;;Chết ở checkpoint vẫn được.
1|S|Winners Don't Do Drugs|Tới nhà Iwai mà không dùng capsule nào.|m=;;Vứt capsule, không nhặt ở xưởng.
2|B|The Malevolent Blade Never Rusts|Lấy Sacred Sword.|m=Cần NG+ và 5 lần dâng lễ Jizo.;;Theo lộ trình NG+.
2|B|Treasured Belonging|Lấy Agura no Hotei-sama.|m=Main Hall ở NG+, kết thúc 2.;;Nhặt trong lượt NG+.
2|B|Be Free of Your Hatred|Thanh tẩy Sacred Sword.|m=Câu đố Crimson Water, kết thúc 2 và 4.;;Giải câu đố khi tới.
3|B|A Gift I Cannot Accept|Dâng Brooch cho Ancient Jizo.|m=Lần ghé thứ 5 ở NG+2.;;Theo lộ trình NG+2.
2|B|Close to the Sun|Tối đa Health, Sanity, Stamina.|t=Cần 18 Ema và 22.500 Faith.
2|B|Fervent Collector|Có đủ 6 nâng cấp túi đồ.|c=6~m=Vật phẩm chia theo NG và NG+.;;Nhặt đủ ở cả hai lượt theo hướng dẫn sưu tầm.
2|B|Omamori Collector|Rút đủ mọi Omamori ở Hokora.|c=23~t=23 lần rút, tổng 20.200 Faith.
2|B|Omamori Sage|Tìm đủ 17 Omamori ẩn.|c=17~m=Vật phẩm chia theo NG và NG+.;;Nhặt đủ ở cả hai lượt theo hướng dẫn sưu tầm.
2|B|Inari-sama's Secrets|Mở 4 cửa và 7 hộp.|m=Cần Brooch, NG+.;;Theo lộ trình NG+.
1|B|The Truth about the Tsuneki Family|Tìm 14 tài liệu gia đình.|c=14~m=Chỉ ở NG.;;Nhặt đủ ở lượt đầu.
2|B|Fate of the Apostate|Tìm 6 Diary of Revenge.|c=6~m=NG+, trong hộp Inari.;;Nhặt ở NG+.
3|B|A Miko Possessed|Tìm 8 trang nhật ký của Sakuko.|c=8~m=Worship Hall qua NG, NG+, NG+2.;;Nhặt ở mỗi lượt.
3|B|Fires of Jealousy|Tìm 5 trang nhật ký của Rinko.|c=5~m=Worship Hall ở NG+2.;;Nhặt ở NG+2.
3|B|Good Intentions…|Tìm 3 trang Clinical Trial.|c=3~m=Lần ghé Ebisugaoka thứ 5, mỗi lượt một trang.;;Nhặt ở mỗi lượt.
""", ["https://www.powerpyx.com/silent-hill-f-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["SILENT HILL f"], expect=(1, 1, 9, 46))
