"""Đợt 7: bom tấn 2025–2026 (tiếp)."""
from guidelib import build, S, P

# ------------------------------------------------------------------ Monster Hunter Wilds
build("monster_hunter_wilds", "Monster Hunter Wilds", "2025-02-28", P(
    4, 90, 1, True, False,
    "Dễ vừa, 75–100 giờ, không có trophy bỏ lỡ. Phần mất thời gian là săn vương miện (crown) và trophy online.",
    ["5 trophy cần online (chơi nhiều người, xem hồ sơ thợ săn, follow người chơi).",
     "Sau cốt truyện vẫn đi tự do nhưng không chơi lại được nhiệm vụ."]), [
    S(1, "Cốt truyện", "6 chương tới HR 40, làm nhiệm vụ phụ trên đường."),
    S(2, "Săn vương miện", "Dùng ống nhòm xem kích cỡ, lưu và đổi investigation, tải lại save để gặp con đúng cỡ."),
    S(3, "Dọn dẹp", "Nhiệm vụ phụ, endemic, HR 100, multiplayer, Palico, bắt sống, săn apex."),
], """
3|P|Eastward Wings|Mở khóa tất cả trophy còn lại.
1|B|Windward Lands|Hoàn thành The Desert Trotters.|h
1|B|Shadow in the Downpour|Hoàn thành Beyond the Deluge.|h
1|B|Guardians of the Forge|Hoàn thành Long-forgotten Flame.|h
1|S|Bringer of Harmony|Hoàn thành nhiệm vụ Monster Hunter.|h
1|B|New Ecosystems|Hoàn thành New Ecosystems.|h
1|B|A Bitter Environment|Hoàn thành Wyvern Sparks and Rose Thorns.|h~t=Cần HR 20.
1|B|Beyond the Black Wings|Hoàn thành A World Turned Upside Down.|h~t=Cần HR 33.
1|S|One Corner of the World|Hoàn thành What Lies Ahead.|h~t=Cần HR 40.
3|B|A True Hunter Is Never Satisfied|Hoàn thành 50 nhiệm vụ.|c=50
1|B|Let the Investigations Begin!|Hoàn thành một investigation.|t=Lưu một con quái từ bản đồ.
1|B|The Hunt Is On!|Hoàn thành một Field Survey.
1|B|A Step Toward Mutual Understanding|Hoàn thành một nhiệm vụ phụ.
3|S|East to West, A Hunter Never Rests|Hoàn thành 30 nhiệm vụ phụ khác nhau.|c=30~t=Một số cần bắt sống đặc biệt.
1|B|Angling for a Bite|Câu được cá một lần.|t=Mở qua nhiệm vụ của Kanya.
1|B|Mmm, So Tasty!|Nướng một miếng bít tết chín vừa (well-done).|t=Canh đúng lúc bấm nút.
1|B|Was It a Meal to Remember?|Nấu một bữa trên vỉ nướng.
1|B|The Bigger They Are…|Cưỡi lên một quái lớn.|t=Nhảy từ Seikret lên lưng quái.
1|B|Hunter-Assassin|Đánh lén thành công.|t=Ngồi xuống hoặc dùng Ghillie Mantle.
1|B|Hit 'Em Where It Hurts!|50 đòn trúng vết thương ở Focus Mode.|c=50
2|S|A Prize Held High|Bắt một con Curioshell Crab.|t=Có ở mọi bản đồ.
2|S|I Caught a Shooting Star!|Bắt Sandstar.|t=Ban đêm ở Windward Plains, tùy may mắn.
2|B|Monster (Squid) Hunter|Bắt một con Goliath Squid.|t=Cần mồi Tentacle Jig của Kanya và lúc mưa (Downpour).
3|B|A-fish-ionado|Câu 30 con cá lớn (Whopper).|c=30~t=Dùng đúng mồi cho từng loại.
1|B|Campmaster|Dựng 10 trại dã chiến.|c=10
1|B|Glamper|Tùy chỉnh một trại dã chiến.|t=Đổi màu trại ở Support Desk.
3|B|A Keen-eyed Observation|Thấy một vương miện vàng lớn bằng ống nhòm.|t=Nhìn từ khoảng 50 m.
1|B|Ride-or-die Companion|Tùy chỉnh Seikret.|t=Lều > Appearance Menu.
3|B|Established Hunter|Đạt Hunter Rank 100.|c=100~t=Làm các nhiệm vụ kiểm tra tiến độ.
3|B|Impregnable Defense|Rèn 5 bộ giáp Rarity 7 trở lên.|c=5
3|B|Power Is Everything|Rèn 5 vũ khí Rarity 7 trở lên.|c=5
3|B|Someone Worth Following|Hoàn thành 100 nhiệm vụ cùng Palico.|c=100~t=Đừng bắn pháo SOS.
3|S|A Legacy Restored|Có một vũ khí Artian Rarity 8.|t=Linh kiện Rarity 8 từ quái Tempered.
3|B|Bourgeois Hunter|Giữ 1.000.000 zenny.|c=1000000~t=Bán đồ trong lều.
3|B|Explorer of the Eastlands|Có 10 loại vật phẩm đặc biệt Rarity 6.|c=10~g=Có báo vài món xuất hiện thất thường.
3|S|Monster Ph.D.|Hạ đủ 29 loại quái lớn.|c=29
3|S|Seasoned Hunter|Săn 50 quái Tempered.|c=50~t=Mở sau Chương 4-3.
2|B|Miniature Crown|Có một vương miện nhỏ trong Hunting Log.
2|S|Miniature Crown Collector|Vương miện nhỏ cho 10 loại quái trở lên.|c=10
2|G|Miniature Crown Master|Vương miện nhỏ cho nhiều loại quái.|tag=grind
2|B|Giant Crown|Có vương miện bạc trở lên trong Hunting Log.
2|S|Giant Crown Collector|Vương miện vàng cho 10 loại quái trở lên.|c=10
2|G|Giant Crown Master|Vương miện vàng cho nhiều loại quái.|tag=grind
3|S|Capture Pro|Bắt sống 50 quái.|c=50~t=Bẫy + Tranq Bomb.
3|B|Monster Slayer|Săn 100 quái lớn.|c=100~t=Giết hay bắt sống đều tính.
3|B|Top of the Food Chain|Săn 50 quái apex.|c=50~t=Chỉ 4 loại apex được tính.
3|B|Hunters United|Hoàn thành một nhiệm vụ nhiều người.|tag=online
3|B|Hunters United Forever|Hoàn thành 100 nhiệm vụ nhiều người.|c=100~tag=online,grind~t=Người giúp qua SOS phải là người chơi thật.
3|B|Gossip Hunter|Xem 30 hồ sơ thợ săn.|c=30~tag=online
3|B|Newly Forged Bonds|Follow một người chơi khác.|tag=online~t=Từ Member List.
""", ["https://www.powerpyx.com/monster-hunter-wilds-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["MH Wilds", "Monster Hunter Wilds"], expect=(1, 2, 11, 36))

# ------------------------------------------------------------------ Split Fiction
build("split_fiction", "Split Fiction", "2025-03-06", P(
    3, 12, 1, False, False,
    "Dễ, khoảng 10–12 giờ, bắt buộc chơi 2 người (chung màn hình hoặc online). Hầu hết trophy bán bỏ lỡ theo chương, nhưng có Chapter Select nên lấy lại được.",
    ["Chỉ có một autosave, không save tay.",
     "Người chơi bằng Friend Pass không nhận trophy.",
     "Cold Potato khó nhất: lỡ một bom nổ là phải chơi lại cả side story Gameshow."]), [
    S(1, "Cốt truyện theo chương", "Lấy trophy trên đường đi, làm hết 12 side story."),
    S(2, "Chapter Select", "Quay lại checkpoint để lấy trophy còn sót (Cold Potato, ghế băng, bí mật Cake)."),
], """
2|P|It Took Two|Mở khóa tất cả trophy còn lại.
1|S|Are We the Baddies?|Phá cây cầu bằng quả bóng.|t=Ch.2, người chơi 2 đứng dưới cầu.
1|G|Rose's Best Friend|Nắm chân và tai con voi.|t=Ch.2, người chơi 2.
1|S|Goin' Whole Hog|Đánh rắm vào con lợn lớn.|t=Side story Farmlife.
1|S|Huffing and Puffing|Phá ngôi nhà đá từ phía sau.|t=Side story Farmlife.
1|S|Robot Revolution|Đánh con robot trong khách sạn.|t=Ch.2 "Big City Life".
1|G|You Are Not a Robot|Qua CAPTCHA trên điện thoại trong một phút.|t=Ch.2 "Gravity Bike".
1|B|A Friendly Push|Ở dạng quái vật, đẩy người chơi 2 đang đu xích đu.|t=Ch.3 "The Underlabs".
1|G|Cold Potato|Hoàn thành Gameshow không để bom nổ lần nào.|t=Trophy khó nhất; lỗi là phải chơi lại cả side story.
1|B|One Bird, Three Stones|Ném cả 3 quả cầu tuyết.|t=Ch.3 "Halls of Ice".
1|S|Potion Chef|Pha và uống mọi loại thuốc.|t=Side story Moon Market.
1|B|Chair the Load|Biến người chơi 2 thành ghế và ngồi lên.|t=Moon Market; có thể phải thử 2–3 lần.
1|G|The Cake is Not a Lie|Tìm khu vực bí mật.|t=Ch.4 "Run and Gun", nhảy tường.
1|B|Feed Me|Ăn một quả trên cây.|t=Chỉ ở Ch.5 "Water Temple".
1|G|Bookworms|Hoàn thành cả 12 side story.|c=12
1|B|We're Gonna Need a Bigger Boat|Bơi tới chỗ bong bóng để gọi cá mập.|t=Ch.6 "Hydration Facility".
1|G|Snaaaaaaaaake|Người chơi 2 trốn trong hộp, người chơi 1 bắn vào hộp.|t=Ch.6 "Prison Courtyard".
1|B|Tazed and Confused|Hạ gục người chơi 2 bằng ống sắt.|t=Ch.6 "Cell Blocks".
1|B|Locked Up|Nhốt người chơi 2 vào lồng.|t=Ch.6 "Maximum Security".
1|G|Sisters: A Tale Of Two Besties|Ngồi nghỉ trên cả 6 ghế băng.|c=6~t=Ghế băng chơi lại được bằng Chapter Select.
1|G|BFF's|Hoàn thành cốt truyện.|h~t=Mở ở credits Ch.8 sau trận Final Showdown.
""", ["https://www.powerpyx.com/split-fiction-trophy-guide-roadmap/"],
    platforms=("PS5",), expect=(1, 8, 5, 7))

# ------------------------------------------------------------------ Assassin's Creed Shadows
build("ac_shadows", "Assassin's Creed Shadows", "2025-03-20", P(
    4, 55, 1, True, False,
    "Dễ (3,5/10), khoảng 50 giờ nếu chỉ tập trung trophy (50–75 giờ đầy đủ), không có trophy bỏ lỡ, độ khó Story/Forgiving cũng được.",
    ["Mọi trophy chỉ mở khi đang kết nối mạng (máy chủ Ubisoft kiểm tra). Không cần PS Plus.",
     "Scouting Mission cần TẮT Guided Exploration.",
     "Đừng bán đồ Legendary: cần cho Better than a Bucket và Limitless."]), [
    S(1, "Cốt truyện", "Đi cốt truyện, giữ mọi đồ Legendary, gom 5 Legendary Sumi-e theo mùa (35–50 giờ)."),
    S(2, "Nhiệm vụ phụ", "Các nhiệm vụ phụ mở trophy: đồng minh, giải đấu, Twisted Tree, Seta River Killers."),
    S(3, "Sưu tầm", "Sumi-e, 22 Kuji-kiri, 1 Kata, 1 Kofun, Knowledge Rank 6."),
    S(4, "Dọn dẹp", "Trophy lẻ còn lại; trophy không mở thì khởi động lại và tải save."),
], """
4|P|Assassin's Creed Shadows|Mở khóa tất cả trophy còn lại.
1|G|Epilogue|Hoàn thành phần kết.|h~t=Nhiệm vụ "Out of the Shadows".
1|B|Prologue|Hoàn thành phần mở đầu.|h
1|B|A New League Rises|Hoàn thành Act 1.|h
1|B|An Oath Fulfilled|Hoàn thành Act 2.|h~t=Nhận "Requiem for Rokkaku".
1|B|Fall of the Shinbakufu|Hoàn thành Act 3.|h~t=Xong chuỗi nhiệm vụ của Junjiro.
1|S|Death Blossom|Hạ cả 12 thành viên Shinbakufu.|c=12
2|B|The Thief|Gặp Gennojo.|t=Chuỗi "Missing Missive".
2|B|The Toxin Master|Gặp Oni-yuri.|t=Nhiệm vụ "Sweet Lies".
2|B|The Eager Assassin|Gặp Yagoro.|t=Nhiệm vụ "A Blade in the Dark".
2|B|The Ronin|Gặp Ibuki.|t=Nhiệm vụ "Ambush Interrupted".
2|B|The Warrior Monk|Gặp Yaya.|t=Nhiệm vụ "The Fatherless Monk".
2|B|The Sharpshooter|Gặp Katsuhime.|t=Nhiệm vụ "Against the Koga-ryu".
2|B|Build Your League|Chiêu mộ đồng minh đầu tiên.|t=Nhiệm vụ trên bảng The League.
2|B|Front of the Pack|Huấn luyện tối đa một đồng minh.|t=Dojo cấp 3.
3|B|Art of Ninjutsu|Mua mọi kỹ năng Shinobi của Naoe.|t=Cần Knowledge Rank 6.
3|B|Art of Kenjutsu|Mua mọi kỹ năng Samurai của Yasuke.|t=Cần Knowledge Rank 6.
1|B|Make it Personal|Khắc (engrave) một vũ khí.|t=Lò rèn cấp 2.
1|B|Better than a Bucket|Trang bị Legendary ở 5 ô trên một nhân vật.|t=Đừng bán đồ Legendary.
3|S|Limitless|Mỗi loại vũ khí có một món Legendary, cho cả hai nhân vật.|t=Đừng bán đồ Legendary.
2|S|In Case of Trouble|Nâng tối đa Tools, Teppo và Bow.|t=Vài kỹ năng cần nhiệm vụ phụ.
2|B|Suture Self|Nâng tối đa khẩu phần (rations).|t=Zashiki, Tea Room, 16 món ăn.
1|B|Sometimes|Lộn người khi tiếp đất.|t=Naoe, kỹ năng Igan Roll.
1|B|Reeding is Fundamental|Trốn dưới nước bằng ống sậy.|t=Naoe; không làm được vào mùa đông.
1|B|Just Your Shadow|Dùng chuông đánh lạc hướng một địch 3 lần.|t=Naoe.
1|B|Hook, Line, and Swinger|Đu từ móc này sang móc khác khi đang trên không.|t=Old Kofun, Izumi Coast.
1|B|Acrobatics|Leap of faith từ cú đu móc.|t=Đống rơm gần Amagasaki Castle.
1|B|Leap of Fail|Leap of faith bằng Yasuke.|t=Sau Act 1.
1|B|Adept Shinobi|Ám sát lần đầu.|h
1|B|Master Shinobi|Ám sát xuyên qua cửa giấy shoji.|t=Naoe; Katano Castle.
2|S|Unseen|5 lần ám sát liên tiếp không bị phát hiện.|c=5~t=Chế độ stealth Forgiving giúp dễ hơn.
1|B|Giant Slayer|Hạ một lính khổng lồ (guardian) chỉ bằng một đòn.|t=Chuông báo động ở Katano Castle.
1|B|Adept Samurai|Dùng Finisher lần đầu bằng Yasuke.|h
1|B|Master Samurai|Đỡ (parry) một mũi tên.|t=Yasuke; bấm L1 khi thấy ánh lóe.
2|S|Unstoppable|Dùng Finisher sau Samurai Stand.|t=Nhiệm vụ Nobutsuna's Students.
1|B|This is Japan, Actually|Đá địch rơi từ chỗ cao.|t=Mount Koya.
2|B|Overdesign III|Finisher lên địch đang trúng độc và choáng.|t=Vũ khí gây choáng và độc.
2|B|Final Hearing|Tra vũ khí vào vỏ ngay sau khi giết bằng chảy máu.|t=Vũ khí gây chảy máu của Yasuke.
2|B|Adventurer|Bắn vào đầu gối địch.|t=Yasuke, cung từ Act 2.
2|S|Mortal Reminder|Hoàn thành bảng mục tiêu Twisted Tree.
2|S|Test Your Might|Hạ đối thủ cuối của giải đấu.|t=Nhiệm vụ The Tournament.
3|B|Kofun Raider|Hoàn thành một kofun.|t=Old Kofun.
3|B|Good Form|Hoàn thành một kata.
3|S|Zen Master|Hoàn thành mọi Kuji-kiri.|c=22
1|S|A Rare Occurrence|Hoàn thành mọi Legendary Sumi-e.|c=5~t=Mỗi bức cần đúng mùa.
3|S|Collector|Hoàn thành bộ Tea Bowls of Rikyu.|c=7
1|B|Sole Sanctum|Mở khóa Hideout.|h
2|B|Chase the Morning|Treo một bức sumi-e trong Hideout.|t=Tòa nhà Study.
2|B|Against Wood and Stone|Nâng tối đa một công trình Hideout.|t=Nâng cấp 3.
2|B|Everybody Benefits!|Nhận nuôi một con vật.|t=Menu xây dựng Hideout.
2|B|Happy Place|Đồng bộ điểm ngắm cao nhất.|t=Núi ở Yamato.
1|B|Pathfinder|Đến cả 9 tỉnh chính.|c=9
2|B|Scouting Mission|Dùng trinh sát để tìm nhiệm vụ.|t=TẮT Guided Exploration.
2|B|Would You Kindly?|Hoàn thành một hợp đồng ở mỗi tỉnh.|t=Mua một Kakurega ở mỗi tỉnh.
2|S|Made You Look!|Vào hang bí mật sau thác nước.|t=Khu Hideout, Lost Hills.
3|B|Critical Hit!|Hoàn thành Seta River Killers.|t=Thêm ở bản vá 1.008.068, miễn phí.
""", ["https://www.powerpyx.com/assassins-creed-shadows-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["AC Shadows"], expect=(1, 1, 11, 43))

# ------------------------------------------------------------------ Mafia: The Old Country
build("mafia_old_country", "Mafia: The Old Country", "2025-08-08", P(
    4, 18, 1, False, False,
    "Dễ vừa, 15–20 giờ. Chơi Hard ngay từ đầu để 1 lần là đủ. Có Chapter Replay và checkpoint để farm.",
    ["True Soldato: phải chơi cả game ở Hard từ đầu; không đổi độ khó ở chương cuối được.",
     "Salvatore's Apprentice: không mở lại bằng Chapter Replay nếu trước đó đã nhặt giấy ghi mã két.",
     "Chỉ có một autosave, không save tay, không NG+.",
     "Cáo ở cửa hàng Pasquale có thể lỗi nếu mua khi có dưới 5000 tiền."]), [
    S(1, "Cốt truyện ở Hard", "Lấy trophy theo chương và sưu tầm trên đường."),
    S(2, "Farm vũ khí", "Chapter 11 + khởi động lại checkpoint để farm kill bằng vũ khí hiếm, lựu đạn, headshot."),
    S(3, "Free-Roam", "Mở ở Ch.3: cáo, ảnh, Saints' Cards, báo cho The Collector."),
    S(4, "Dọn dẹp", "Farm tiền ở Ch.7, mua đủ xe, nhảy xe 40 m, chạy 120 km/h."),
], """
4|P|The Don|Mở khóa tất cả trophy còn lại.
1|B|Carusu|Thoát khỏi hầm mỏ (Prologue).|h
1|B|Guest of Honor|Đến ngôi nhà mới (Ch.1).|h
1|B|Forza San Celeste|Thắng cuộc đua Palio (Ch.2).|h
1|B|The Family Business|Học việc (Ch.3).|h
1|B|A Trip to the Coast|Cứu Isabella (Ch.4).|h
1|B|This Thing of Ours|Được kết nạp (Ch.5).|h
1|B|Lira for Lira|Giải thoát kẻ làm tiền giả (Ch.6).|h
1|B|Everything’s Golden|Thắng cuộc đua (Ch.7).|h
1|B|The Rat|Giết L'Ombra (Ch.8).|h
1|B|Total Shutdown|Tìm quản đốc (Ch.9).|h
1|B|No More Running|Giết kẻ thù truyền kiếp (Ch.10).|h
1|B|Neutral Ground|Mất người thầy (Ch.11).|h
1|B|Most Dutiful Soldier|Trả thù (Ch.12).|h
1|B|Everything you Deserve|Giết tàn quân Spadaro (Ch.13).|h
1|B|Only One Way Out|Kết thúc cốt truyện (Ch.14).|h
1|S|The Old Country|Hoàn thành cốt truyện ở độ khó bất kỳ.|h
1|G|True Soldato|Hoàn thành cả game ở Hard.|m=Chọn Hard từ đầu;;Không thể chỉ chơi chương cuối ở Hard.
1|B|Garden Rendezvous|Gặp riêng Isabella (Ch.3).
1|B|Salvatore's Apprentice|Mở két mà không dùng giấy ghi mã (Ch.3).|m=Ch.3;;Đừng nhặt giấy ghi mã trước; Chapter Replay không cứu được nếu đã nhặt.
1|S|Fantasma|Vào biệt thự Ludovici mà không bị phát hiện (Ch.5).|t=Có checkpoint.
1|S|Man of Honor|Bắn trượt khi Tino ra lệnh bắn (Ch.5 hoặc Ch.13).
1|B|Fastest Man in Sicily|Thắng cuộc đua dưới 8 phút (Ch.7).
1|B|Full Steam Ahead|Vượt đoàn tàu (Ch.7).
1|S|The Old Ways|Đến văn phòng quản đốc không bị phát hiện (Ch.9).
1|S|Trail of Destruction|Hạ 10 xe ở Tonnara (Ch.11).|c=10~t=Ở Hard không tự mở, phải chủ động bắn xe.
1|S|Not So Fast|Giết Caccini trước khi tới Salt Flats (Ch.13).
1|B|Silent Hunter|Giết Mazzone mà không bị phát hiện (Ch.13).
1|S|Worthy Opponent|Thắng Torrisi trong trận đấu dao không mất máu (Ch.14).|t=Có checkpoint để thử lại.
2|B|Rare Weapons Expert: Praecisione|20 kill bằng Praecisione.|c=20~t=Farm bằng khởi động lại checkpoint.
2|B|Rare Weapons Expert: Lupara|20 kill bằng Lupara.|c=20~t=Farm ở Ch.11.
2|B|Rare Weapons Expert: Pump-Action|20 kill bằng Pump-Action.|c=20~t=Farm ở Ch.11.
2|B|Rare Weapons Expert: Vendetti|20 kill bằng Vendetti.|c=20
2|B|Rare Weapons Expert: Modello|20 kill bằng Modello C96.|c=20
2|B|Rare Weapons Expert: Repeater|20 kill bằng Repeater.|c=20
2|B|Live by the Blade|Mỗi loại dao dùng 5 đòn đặc biệt.|t=Farm ở Ch.5; không cần dao Stiletto.
2|B|Bombas Away!|10 kill bằng lựu đạn.|c=10
2|B|Secret Assassin|20 lần hạ gục lén bằng dao.|c=20
2|B|Cold-Blooded|30 headshot.|c=30
3|B|Driving in Style|Mua và trang bị một kiểu xe.|t=Free-Roam, 1000 tiền.
1|B|Riding in Style|Tùy chỉnh ngựa (từ Ch.4).
1|B|Protected|Trang bị một bùa (charm).
3|B|Bona Furtuna|Tìm một đồng xu Trinacria.|t=Free-Roam.
3|B|Read All About It|Tìm một tờ báo.
3|B|Vulpi Misteriusa|Tìm một Mystery Fox.
3|S|Mystery Fox Domination|Tìm tất cả Mystery Fox.|c=50~t=Kẹt 49/50 thì kiểm tra lại cửa hàng Pasquale.
3|G|The Collector|Đủ 23 ảnh, 20 Saints' Cards, 50 báo, 50 cáo.|tag=collectible
3|B|Good as New|Sửa xe hỏng bằng tay quay.|t=Free-Roam.
3|B|The Finer Things|Mua đủ 7 xe bán được.|c=7~t=Tốn 11.000 tiền; farm tiền ở Ch.7.
3|S|Daredevil|Bay xe xa hơn 40 m.|t=Free-Roam.
3|S|Getaway Driver|Chạy 120 km/h trong 15 giây.|t=Free-Roam.
""", ["https://www.powerpyx.com/mafia-the-old-country-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Mafia Old Country"], expect=(1, 2, 10, 38))

# ------------------------------------------------------------------ Metal Gear Solid Delta
build("mgs_delta", "Metal Gear Solid Delta: Snake Eater", "2025-08-28", P(
    5, 22, 2, False, False,
    "Trung bình, 20–25 giờ, 2 lượt chơi. Lượt 1 Very Easy gom hết sưu tầm, lượt 2 Extreme lấy hạng FOXHOUND.",
    ["Rất nhiều trophy bỏ lỡ (khoảng 32) và không có free-roam sau cốt truyện: save tay thường xuyên.",
     "FOXHOUND chỉ ở Extreme/European Extreme: 0 báo động, 0 giết, 0 continue, dưới 5 giờ.",
     "Hai trophy chọn kiểu điều khiển (New Style / Legacy Style) lấy lúc bắt đầu game mới."]), [
    S(1, "Lượt 1 – Very Easy", "Gom 64 Kerotan, 64 Ga-Ko, thức ăn, camo; hạ boss không giết; làm các trophy hành động nhỏ."),
    S(2, "Lượt 2 – Extreme NG+", "Lấy FOXHOUND: không báo động, không giết, không continue, dưới 5 giờ."),
    S(3, "Dọn dẹp", "Trophy còn sót (Wax On, tsuchinoko, Mud Scientist...) rồi nhận Platinum."),
], """
3|P|Endless Battle|Mở khóa tất cả trophy còn lại.
1|B|Young Gun|Làm choáng Ocelot.|h
1|B|Pain Relief|Hạ The Pain.|h
1|B|If It Bleeds, We Can Kill It|Hạ The Fear.|h
1|B|The End|Hạ The End.|h
1|B|Houston, We HAD a Problem|Hạ The Fury.|h
1|B|River of Pain|Hạ The Sorrow.|h
1|B|Grounded|Hạ Volgin.|h
1|B|Shagadelic|Hạ Shagohod.|h
1|B|The Patriot|Hạ The Boss.|h
1|G|Like a Boss|Hoàn thành game.|h
1|B|War Has Changed|Bắt đầu game ở kiểu New Style.|t=Chọn khi tạo game mới.
2|B|Old Snake, New Tricks|Bắt đầu game ở kiểu Legacy Style.|t=Chọn khi tạo game mới (lượt 2).
1|B|Paparazzo Snake|Dùng Photo Mode.
1|B|Mama Said|Quật lính bất tỉnh bằng CQC.|m=Trước khi hết game;;Làm sớm ở khu đầu.
1|B|Tell Me Where the Bomb Is|Tra hỏi lính bằng CQC.|m=Trước khi hết game;;Khóa CQC rồi tra hỏi.
1|B|Like He Just Doesn't Care|Chĩa súng bắt lính giơ tay (hold up).|m=Trước khi hết game;;Áp sát từ sau lưng.
1|B|Don't Touch the Sides|Gắp đạn ra bằng dao.|m=Trước khi hết game;;Trong Cure, dùng dao sau cùng.
1|B|Ocelot Always Gets His Man|Nhìn thấy Ocelot ở cửa sổ sau trận The Boss.|m=Sau trận The Boss;;Save tay trước trận The Boss.
1|B|Prince Charming|Tấn công một Kerotan.|m=Trước khi hết game;;Bắn ếch xanh đầu tiên ở Dremuchij.
1|B|Ugly Duckling|Tấn công một Ga-Ko.|m=Trước khi hết game;;Ở cùng khu với Kerotan.
1|S|It Ain't Easy Being Green|Tấn công cả 64 Kerotan.|c=64~m=Theo từng khu;;Không quay lại được khu cũ sau khi đi tiếp.
1|S|It's Duck Season|Tấn công cả 64 Ga-Ko.|c=64~m=Theo từng khu;;Vài con nằm trong đoạn lái xe ở Groznyj Grad.
1|B|Ralph Called|Làm Snake nôn.|m=Trước khi hết game;;Làm được ngay khi điều khiển Snake.
1|B|Can I Keep It?|Bắt sống một con vật nhỏ.|m=Trước khi hết game;;Dùng súng gây mê.
1|B|Snake Eater|Ăn một con rắn.|m=Trước khi hết game
1|B|Foodie|Ghi một món vào Food Collection.|m=Trước khi hết game;;Kiểm tra menu.
1|G|Gastronome|Đủ 100% Food Collection.|c=48~m=Theo từng khu;;Bắt/ăn đủ 48 loại; cũng mở EZ Gun.
1|B|A Good Man Is Hard to Find|Đạt camo index 100%.|m=Trước khi hết game;;Camo Moss từ The End.
1|B|I Can Totally See You|Đạt camo index 90%.|m=Trước khi hết game;;Camo Leaf nằm trong cỏ.
1|G|A Snake Has Many Skins|Có mọi camo và sơn mặt.|c=84~m=Theo từng khu;;59 camo + 25 sơn mặt; nhiều cái từ boss non-lethal.
1|B|Time Paradox|Giết Ocelot sau cảnh với Sokolov.|m=Ngay sau cảnh;;Save rồi tải lại sau khi lấy trophy.
1|B|Taste the poison!|Ném sinh vật độc vào địch.|m=Trước khi hết game;;Tải lại save sau đó.
1|B|Cinephile|Nghe Para-Medic nói chuyện phim sau khi save.|m=Trước khi hết game;;Gọi radio save nhiều lần.
1|B|Friendly Fire|Gọi hỏa lực yểm trợ.|m=Trước khi hết game;;Cần tần số tra hỏi được từ lính.
1|B|Serenity Now|Gọi một tần số hồi máu.|m=Trước khi hết game
1|B|Beekeeper|Dùng ong tấn công địch.|m=Dolinovodno lần 2;;Lấy tổ ong ở đó.
1|B|Just Because|Cho nổ kho bằng TNT.|m=Bolshaya Past Base;;TNT ở căn cứ.
1|B|Mostly Dead|Dùng viên Fake Death.|m=Trước khi hết game;;Rồi tự hồi sinh.
1|B|You Snooze, You Lose|Hold up The End để rơi vật phẩm.|m=Trận The End
1|B|The Early End|Giết The End trước trận boss.|m=Trước trận The End;;Cần súng SVD trước.
1|B|Mud Scientist|Làm bẩn bộ đồ nhà khoa học.|m=Chyornyj Prud;;Lăn trong bùn.
1|S|Wax On, Wax Off|Đỡ cả hai kiểu CQC của The Boss.|m=Trận The Boss
1|S|Believe It or Not|Bắt một con tsuchinoko.|m=Trước khi hết game;;Đặt Mousetrap ở Graniny Gorki.
1|G|PEACE WALKER|Hoàn thành game không giết ai.|m=Cả lượt chơi;;Dùng súng gây mê, hạ boss non-lethal.
2|G|FOXHOUND|Đạt hạng Foxhound.|t=Khó nhất: Extreme, 0 báo động, 0 giết, 0 continue, dưới 5 giờ.
""", ["https://www.powerpyx.com/metal-gear-solid-3-delta-snake-eater-ps5-remake-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["MGS Delta", "MGS3 Remake", "Snake Eater"], expect=(1, 5, 4, 36))

# ------------------------------------------------------------------ DOOM: The Dark Ages
build("doom_dark_ages", "DOOM: The Dark Ages", "2025-05-15", P(
    3, 20, 1, False, False,
    "Dễ (2,5/10), khoảng 20 giờ. Không có trophy bỏ lỡ nhờ Chapter Select; độ khó không ảnh hưởng trophy.",
    ["Không save tay, chỉ một autosave.",
     "Đừng khởi động lại checkpoint ngay sau khi nhặt Demonic Essence (dễ mất).",
     "Berserker và Essentially Unstoppable có báo lỗi không mở; nên sao lưu save."]), [
    S(1, "Cốt truyện 100%", "Mỗi chương đạt 100% (sưu tầm + 48 Mission Challenge), khoảng 20 giờ."),
    S(2, "Mastery vũ khí", "Farm 11 Mastery Challenge, tốt nhất ở trận đầu Ch.20 (khoảng 2 giờ)."),
], """
2|P|Trophy Master|Mở khóa tất cả trophy còn lại.
1|B|A Dark Beginning|Hoàn thành Village of Khalim.|h
1|B|Supersized Brawl|Hoàn thành Barrier Core.|h
1|B|Bringing the House Down|Hoàn thành The Holy City of Aratum.|h
1|B|Jailbreak|Hoàn thành Spire of Nerathul.|h
1|B|Too Angry to Die|Hoàn thành Harbor of Souls.|h
1|B|Argent Return|Hoàn thành Resurrection.|h
1|S|The Only Thing They Fear|Hạ The Old One và Enhanced Ahzrak.|h~t=Boss Ch.21.
1|G|Game Complete|Hoàn thành chiến dịch ở độ khó bất kỳ.|h
1|S|Vagary Down!|Giết Vagary Champion.|h~t=Cuối Ch.4.
1|S|Agaddon Champion Down!|Giết một Agaddon Hunter.|t=Cuối Ch.8.
1|S|Komodo Champion Down!|Giết một con Komodo.|t=Đầu Ch.14.
1|B|Upgraded|Mua nâng cấp vũ khí đầu tiên.|t=Sentinel Shrine màu xanh lá.
1|B|Gimme That|Có nỏ Ballistic Force Crossbow.|h~t=Ch.14.
1|B|Ancestral Blessing|Có Shield Rune đầu tiên.|h~t=Cuối Ch.9.
1|S|Shield Adept|Mua mọi nâng cấp khiên cơ bản.
1|B|Powerful Investment|Mua mọi nâng cấp của một shield rune.
1|S|Melee Expert|Mua mọi nâng cấp cận chiến.
1|G|Berserker|Mua mọi nâng cấp khiên, rune và cận chiến.|g=Có thể không mở; giữ Gold đến khi mua đủ một lượt.
1|B|Essential Upgrade|Mua nâng cấp Demonic Essence đầu tiên.
1|S|Essential Ammo|Mua mọi nâng cấp đạn từ Essence.
1|S|Essential Armor|Mua mọi nâng cấp giáp từ Essence.
1|S|Essential Health|Mua mọi nâng cấp máu từ Essence.
1|G|Essentially Unstoppable|Mua mọi nâng cấp Essence.|c=32~g=Có báo không mở; đừng restart checkpoint ngay sau khi nhặt Essence.
1|G|Challenge Completed|Hoàn thành cả 48 Mission Challenge.|c=48~t=Ghim thử thách trong menu.
1|S|Toy Collector|Thu thập đủ 24 đồ chơi quỷ.|c=24
1|S|Lore Nerd|Thu thập đủ 26 trang Codex.|c=26
2|S|Fully Loaded|Hoàn thành Mastery Challenge của một vũ khí.|t=Cần nâng cấp đầy đủ vũ khí.
2|G|Gunpletionist|Hoàn thành mọi Mastery Challenge vũ khí.|c=11~t=Farm ở trận đầu Ch.20.
""", ["https://www.powerpyx.com/doom-the-dark-ages-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Doom Dark Ages"], expect=(1, 5, 12, 11))
