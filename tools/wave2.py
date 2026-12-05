"""Đợt 2: Marvel's Spider-Man (Remastered), Horizon Zero Dawn, GTA V, Bloodborne, Demon's Souls (PS5), Astro Bot."""
from guidelib import build, S, P
from checklists_a import SM_BACKPACKS, SM_LANDMARKS, SM_RESEARCH
from checklists_c import AB_ALL
from checklists_d import HZD_ALL

# ------------------------------------------------------------------ Marvel's Spider-Man
build("marvels_spider_man", "Marvel's Spider-Man Remastered", "2018-09-07", P(
    3, 25, 1, False, False,
    "Platinum dễ (khoảng 25 giờ), không bỏ lỡ và độ khó không ảnh hưởng. Phá đảo trước rồi dọn 100% các quận.",
    ["Đừng tiêu Challenge/Base Token tới khi đủ mua mọi bộ đồ. Mẹo: save tay, mua 15 nâng cấp gadget lấy trophy, tải lại save rồi mới mua bộ đồ."]), [
    S(1, "Cốt truyện", "Phá đảo 3 hồi (8–10 giờ)."),
    S(2, "100% các quận", "Ba lô, tháp, căn cứ, thử thách Taskmaster, trạm nghiên cứu, nhiệm vụ phụ."),
    S(3, "Kỹ năng & mua sắm", "Lên cấp 50 mở đủ kỹ năng, mua bộ đồ, các trophy hành động lẻ."),
], """
3|P|Be Greater|Mở khóa tất cả trophy còn lại.
3|G|Superior Spider-Man|Mở đủ 33 kỹ năng.|t=Cần nhân vật cấp 50.
2|G|I Heart Manhattan|Hoàn thành 100% mọi quận.|tag=grind
2|S|Backpacker|Nhặt đủ ba lô.|c=55
2|S|Cat Prints|Lần ra Black Cat.|t=Làm 11 lần mai phục Black Cat và nhiệm vụ "Cat's Cradle".
2|S|Inner Sanctuary|Hạ mọi kho của băng Demons.|c=5
2|S|All the King's Men|Hạ mọi sào huyệt của Fisk.|c=6
2|S|Mercenary Tactics|Hạ mọi tiền đồn Sable.|c=4
2|S|Back in the Slammer|Hạ mọi trại tù.|c=4
2|S|Neighbourhood Watch|Hoàn thành mọi loại tội phạm trong một quận.|t=5 vụ mỗi loại trong cùng một quận.
3|S|A Suit For All Seasons|Mua mọi bộ đồ.|t=Chỉ cần 23/27 bộ; dùng mẹo save ở thẻ Platinum.
2|S|Schooled|Hoàn thành mọi nhiệm vụ Sinh viên bị tha hóa.|c=5
2|B|Amazing Coverage|Kích hoạt mọi tháp giám sát.
2|B|Short Fuse|Đạt hạng Spectacular trở lên ở thử thách bom Taskmaster.|t=Bắn tơ trúng quả bom khi đang bay.
2|B|Fists of Fury|Đạt Spectacular ở thử thách chiến đấu Taskmaster.
2|B|Ninja|Đạt Spectacular ở thử thách lén lút Taskmaster.
2|B|Spy Hunter|Đạt Spectacular ở thử thách đuổi drone Taskmaster.
2|B|Challenge Finder|Đạt Amazing trở lên ở cả 16 thử thách Taskmaster.|c=16
2|B|R&D|Hoàn thành mọi trạm nghiên cứu.|c=17
1|B|Demons Emerge|Hoàn thành Hồi 1.|h
1|B|The Six Assemble|Hoàn thành Hồi 2.|h
1|B|End Game|Hoàn thành Hồi 3 – phá đảo.|h
3|B|Science FTW!|Chế tạo 15 nâng cấp gadget.|c=15~t=Mod bộ đồ không tính.
1|B|Knocking Down Kingpin|Hạ Fisk.|h
1|B|Staying Positive|Hạ Mister Negative.|h
1|B|Grounded|Hạ Electro và Vulture.|h
1|B|Sting and Smash|Hạ Scorpion và Rhino.|h
2|B|Tombstone Takedown|Hạ Tombstone.|t=Sau chuỗi nhiệm vụ phụ 3 phần.
1|B|Shock and Awe|Hạ Shocker.|h
3|B|Wing It|Làm bay 500 đàn bồ câu khi đu qua mái nhà.|c=500
3|B|King of Swing|Hoàn thành một thử thách Traversal cấp 1.
3|B|And Stay Down!|Hoàn thành một thử thách Combat cấp 1.
2|B|Pigeon Hunter|Bắt hết bồ câu của Howard.|t=Làm nhiệm vụ "Helping Howard" ở Chinatown trước.
3|B|Hug It Out|Dùng mìn tơ dính 10 cặp địch vào nhau.|c=10
2|B|Friendly Neighbourhood Spider-Man|Hoàn thành mọi nhiệm vụ phụ.
1|B|The Scientific Method|Chế tạo nâng cấp đầu tiên.
3|B|Spider-Sensible|Né hoàn hảo 10 đòn.|c=10~t=Mua kỹ năng Perfect Dodge.
3|B|Overdrive|Hạ 10 xe khi rượt đuổi.|c=10
2|B|With Great Power…|Viếng mộ chú Ben.|t=Góc tây bắc Harlem.
2|B|Hero for Higher|Đứng trên đỉnh tháp Avengers.
2|B|Sightseeing|Chụp đủ địa danh.|c=47
3|B|Born to Ride|Dịch chuyển bằng tàu điện 5 lần.|c=5
3|B|Sticky and Tricky|Nối 4 động tác trên không khác nhau trước khi tiếp đất.|c=4~t=Mua kỹ năng Air Tricks.
3|B|Snappy Dresser|Mặc 5 bộ đồ mới.|c=5
3|B|Arachnophobia|75 lần hạ gục lén.|c=75
2|B|Lost and Found|Nhặt 5 ba lô.|c=5
3|B|Spider-Man About Town|Chào 10 người dân.|c=10~t=Bấm Vuông khi đứng cạnh người dân.
1|B|Cat's Out of the Bag|Nhặt một món sưu tầm của Black Cat.
2|B|A Bit of a Fixer-Upper|Hoàn thành mọi dự án phòng thí nghiệm.|c=20
2|B|Ace the Base|Hoàn thành mọi mục tiêu trong một căn cứ.
2|S|Master of Masters|Hạ Taskmaster.|t=Mở sau khi xong cả 16 thử thách.
""", ["https://powerpyx.com/marvels-spider-man-2018-trophy-guide-roadmap"],
    platforms=("PS4", "PS5"), aliases=["Marvel's Spider-Man", "Spider-Man Remastered"], expect=(1, 2, 10, 38),
    version="0.3", checklists=[SM_BACKPACKS, SM_LANDMARKS, SM_RESEARCH])

# ------------------------------------------------------------------ Horizon Zero Dawn
build("horizon_zero_dawn", "Horizon Zero Dawn", "2017-02-28", P(
    2, 45, 1, False, False,
    "Platinum dễ, không bỏ lỡ và độ khó không ảnh hưởng. Chủ yếu là hoàn thành hoạt động thế giới mở và sưu tầm; khó nhất là đạt Blazing Sun ở cả 15 thử thách săn.",
    ["Bộ đếm headshot có thể lỗi – nếu không nổ, bắn thêm (có thể tới ~100) hoặc cài lại game.",
     "Không cần DLC The Frozen Wilds."]), [
    S(1, "Cốt truyện", "Đi cốt truyện chính, lấy bộ giáp Shield-Weaver sớm (5 power cell) để dễ chơi."),
    S(2, "Đồng minh, sưu tầm & hoạt động", "Làm 11 nhiệm vụ phụ để có đủ đồng minh trước nhiệm vụ cuối, sưu tầm, Tallneck, Cauldron, trại cướp, vùng bị tha hóa."),
    S(3, "Thử thách săn & dọn dẹp", "Mua vũ khí tím rồi đạt Blazing Sun mọi thử thách săn, lên cấp 50, các trophy chiến đấu."),
], """
3|P|All trophies obtained|Mở khóa tất cả trophy còn lại.
3|B|Stealth killed 10 machines|Ám sát lén 10 cỗ máy.|c=10~t=Mua Silent Strike, dụ bằng đá hoặc Lure Call.
3|B|3 Strikes From Above|3 lần đâm từ trên cao xuống.|c=3
3|B|Tore off 10 components|Bắn rời 10 bộ phận máy.|c=10~t=Dùng tên Tearblast.
3|B|10 Vulnerable machine kills|Hạ 10 máy khi đang bị trạng thái chúng yếu (cháy/đóng băng).|c=10~g=Có báo cáo bộ đếm lỗi.
3|B|Tore off 5 heavy weapons|Bắn rời 5 vũ khí hạng nặng.|c=5~t=Cày Thunderjaw ở Sun Furrows bằng tên Tearblast.
2|B|7 types of machine overridden|Chiếm quyền 7 loại máy.|c=7~t=Làm Cauldron để mở thêm loại override.
3|B|Headshot 30 human enemies|Bắn trúng đầu 30 kẻ địch người.|c=30~g=Bộ đếm có thể lỗi – có thể cần nhiều hơn 30.
1|B|Downed 23 Grazer dummies|Hạ đủ 23 hình nộm Grazer ở vùng Nora.|c=23
1|B|First Modification|Gắn một coil vũ khí hoặc weave trang phục.
2|B|All Acquisition machines killed|Hạ mỗi loại máy Acquisition một con.
2|B|All Recon machines killed|Hạ mỗi loại máy Recon một con.
2|B|All Combat machines killed|Hạ mỗi loại máy Combat một con.
2|B|All Transport machines killed|Hạ mỗi loại máy Transport một con.
1|B|Reached level 10|Đạt cấp 10.|c=10
2|B|Reached level 25|Đạt cấp 25.|c=25
3|B|Reached level 40|Đạt cấp 40.|c=40
3|B|Reached level 50|Đạt cấp 50.|c=50~t=Thử thách săn đạt Blazing Sun cho nhiều XP.
3|B|All Skills learned|Học đủ 36 kỹ năng.|c=36
1|B|First Tallneck Overridden|Chiếm quyền Tallneck đầu tiên.
1|B|First Bandit Camp cleared|Dọn trại cướp đầu tiên.
1|B|First Core Overridden|Chiếm lõi Cauldron đầu tiên.
2|B|All Suns at one Ground|Đạt Half Sun trở lên cả 3 thử thách ở một bãi săn.
3|B|Blazing Suns at one Ground|Đạt Blazing Sun cả 3 thử thách ở một bãi săn.|t=Mua vũ khí tím trước.
1|B|First Corrupted Zone cleared|Dọn vùng bị tha hóa đầu tiên.
2|S|All Tallnecks Overridden|Chiếm quyền mọi Tallneck.|c=6
2|S|Cleared all the Bandit Camps|Dọn mọi trại cướp.|c=6
2|S|All Cores Overridden|Chiếm mọi lõi Cauldron.|c=4
2|S|All Suns at all Grounds|Đạt Half Sun trở lên ở mọi thử thách săn.|c=15
3|G|Blazing Suns at all Grounds|Đạt Blazing Sun ở cả 15 thử thách săn.|c=15~t=Trophy khó nhất.
2|S|All Corrupted Zones cleared|Dọn mọi vùng bị tha hóa.|c=11
2|B|All machines catalogued|Quét đủ 26 loại máy.|c=26
1|B|First Vantage found|Tìm Vantage đầu tiên.
1|B|First Metal Flower found|Tìm hoa kim loại đầu tiên.
1|B|First Banuk Figure found|Tìm tượng Banuk đầu tiên.
1|B|First Ancient Vessel found|Tìm bình cổ đầu tiên.
2|B|All Vantages found|Tìm mọi Vantage.|c=12~t=Mua bản đồ từ thương nhân.
2|B|All Metal Flowers found|Tìm mọi hoa kim loại.|c=30
2|B|All Banuk Figures found|Tìm mọi tượng Banuk.|c=6
2|B|All Ancient Vessels found|Tìm mọi bình cổ.|c=12
1|B|Got the Shield-Weaver outfit|Lấy và mặc bộ giáp Shield-Weaver.|t=Thu 5 power cell; giáp gần như bất tử – nên lấy sớm.
1|B|Followed Rost's teachings|Hoàn thành bài học của Rost.|h
1|B|Defeated the Sawtooth|Hạ Sawtooth.|h
1|B|Triumphed in the Proving|Chiến thắng trong cuộc thử thách Proving.|h
1|B|Fought back the corruption|Đẩy lùi sự tha hóa.|h
1|B|Learned of the ancient past|Biết về quá khứ cổ đại.|h
1|B|Crashed the Eclipse network|Phá mạng lưới Eclipse.|h
1|B|Discovered the truth|Khám phá sự thật.|h
1|B|Broke the siege of All-Mother|Phá vòng vây núi All-Mother.|h
1|B|Recovered a powerful weapon|Lấy lại một vũ khí mạnh.|h
2|B|All allies joined|Có đủ mọi đồng minh trong trận cuối.|t=Làm 11 nhiệm vụ phụ liên quan trước khi bắt đầu nhiệm vụ cuối The Looming Shadow.
1|G|Ended the war machine threat|Chấm dứt mối đe dọa của máy chiến tranh – phá đảo.|h
1|B|Victorious with the War-Chief|Chiến thắng cùng Thủ lĩnh.|h
1|B|Saved Meridian from its foe|Cứu Meridian.|h
2|B|Aided the defectors|Giúp nhóm đào ngũ.|t=Nhiệm vụ Traitor's Bounty và Queen's Gambit.
2|B|Hunted Redmaw with Talanah|Cùng Talanah săn Redmaw.|t=Hoàn thành chuỗi nhiệm vụ Hunter's Lodge.
""", ["https://powerpyx.com/horizon-zero-dawn-trophy-guide"],
    platforms=("PS4", "PS5"), aliases=["Horizon Zero Dawn Remastered", "Horizon Zero Dawn Complete Edition"], expect=(1, 2, 5, 48),
    version="0.2", checklists=HZD_ALL)

# ------------------------------------------------------------------ GTA V
GTA_C = "Chọn kết thúc C (Deathwish) ở nhiệm vụ cuối để còn làm được sau cốt truyện."
build("gta5", "Grand Theft Auto V", "2013-09-17", P(
    5, 150, 1, True, False,
    "Platinum dài (~150 giờ): 50–60 giờ chơi đơn + hơn 100 giờ GTA Online (17 trophy online, cấp 100). Có 6 trophy bỏ lỡ được. Dùng cheat sẽ khóa trophy.",
    ["Luôn giữ save tay; chọn kết thúc C để không mất trophy của Trevor."]), [
    S(1, "Cốt truyện (chú ý missable)", "Làm Three Man Army trước 5 nhiệm vụ cuối; giữ cơ hội Altruist và bắt tội phạm sống; chọn kết thúc C."),
    S(2, "100% & huy chương vàng", "Sưu tầm, hoạt động, Strangers & Freaks, 70 huy chương vàng, mở bản đồ."),
    S(3, "GTA Online", "Lên cấp 100 và các hoạt động online."),
], """
3|P|Los Santos Legend|Mở khóa tất cả trophy còn lại.
1|B|Welcome to Los Santos|Hoàn thành nhiệm vụ "Franklin and Lamar".|h
1|B|A Friendship Resurrected|Hoàn thành "Fame or Shame".|h
1|B|A Fair Day's Pay|Hoàn thành "Caida Libre".|h
1|B|The Moment of Truth|Hoàn thành "Bury the Hatchet".|h
1|S|To Live or Die in Los Santos|Hoàn thành nhiệm vụ cuối.|h~t=""" + GTA_C + """
1|B|Diamond Hard|Hoàn thành "The Jewel Store Job".|h
1|B|Subversive|Hoàn thành "The Merryweather Heist".|h
1|B|Blitzed|Hoàn thành "Blitz Play".|h
1|B|Small Town, Big Job|Hoàn thành "The Paleto Score".|h
1|B|The Government Gimps|Hoàn thành "The Bureau Raid".|h
1|B|The Big One!|Hoàn thành "The Big Score".|h
2|G|Solid Gold, Baby!|Đạt 70 huy chương vàng nhiệm vụ.|c=70~tag=grind~t=Nhiệm vụ Strangers & Freaks ngắn hơn.
2|G|Career Criminal|Đạt 100% hoàn thành.|tag=grind
2|S|San Andreas Sightseer|Khám phá ~95% bản đồ.|t=Bay máy bay phản lực; vùng biển cũng tính.
2|B|All's Fare in Love and War|Mua Downtown Cab Co. và chở một khách riêng.
2|B|TP Industries Arms Race|Mua sân bay McKenzie và làm 10 nhiệm vụ buôn lậu (Trevor).|c=10~m=Kết thúc game;;""" + GTA_C + """
2|B|Multi-Disciplined|Đạt huy chương vàng ở mỗi loại sở thích/giải trí.|t=Trường bắn là khó nhất.
2|B|From Beyond the Stars|Nhặt và trả đủ mảnh tàu vũ trụ.
2|B|A Mystery, Solved|Tìm 50 mảnh thư rồi hoàn thành nhiệm vụ "Killer".|c=50
2|B|Waste Management|Mua bến tàu cũ và vớt hết chất thải hạt nhân.
2|B|Red Mist|Hoàn thành 5 Rampage (Trevor).|c=5~m=Kết thúc game;;""" + GTA_C + """
2|B|Show Off|Hoàn thành mọi cú nhảy stunt.|tag=grind
2|S|Kifflom!|Hoàn thành chuỗi Epsilon (Michael).|m=Kết thúc game;;""" + GTA_C + """~g=Có rủi ro lỗi ở bước 7.
1|B|Three Man Army|Sống sót 3 phút ở mức truy nã 3 sao với cả ba nhân vật.|m=Trước 5 nhiệm vụ cuối;;Làm trước khi vào chuỗi nhiệm vụ cuối của cốt truyện.
2|B|Out of Your Depth|Bị cá mập giết.|t=Bơi ra vùng nước sâu và chờ.
1|B|Altruist Acolyte|Chở một người quá giang tới giáo phái Altruist (Trevor).|m=Số lần có hạn;;Save tay trước; đừng chở mọi người quá giang về nhà.
2|B|A Lot of Cheddar|Tiêu tổng 200 triệu $ cho cả ba nhân vật.|t=Mua bán cổ phiếu LCN nhanh.
2|B|Trading Pure Alpha|Bán cổ phiếu có lãi.
2|B|Pimp My Sidearm|Độ full một khẩu súng lục.
1|B|Wanted: Alive or Alive|Giao một mục tiêu tiền thưởng còn sống (Trevor).|m=Số lần có hạn;;Làm choáng hoặc đánh nhẹ, đừng giết; save tay trước.
2|B|Los Santos Customs|Độ full xe Weeny Issi.
2|B|Close Shave|Hoàn thành mọi thử thách bay dưới cầu và Knife Flight.
3|B|Off the Plane|Hoàn thành phần mở đầu GTA Online.|tag=online
3|B|Three-Bit Gangster|Đạt cấp 25 online.|c=25~tag=online
3|S|Making Moves|Đạt cấp 50 online.|c=50~tag=online
3|G|Above the Law|Đạt cấp 100 online.|c=100~tag=online,grind
3|B|Numero Uno|Thắng 15 kiểu trận đối kháng.|c=15~tag=online
3|B|The Midnight Club|Thắng 5 cuộc đua bằng xe tự độ.|c=5~tag=online
3|B|Unnatural Selection|Sống sót đủ 10 đợt Survival.|tag=online
3|B|Backseat Driver|Thắng một cuộc đua Rally với vai trò lái phụ.|tag=online
3|B|Run Like The Wind|Sống sót 24 giờ trong game khi bị treo thưởng.|tag=online
3|B|Clean Sweep|Hoàn thành Gang Attack không chết, hạ 10+ địch.|tag=online
3|S|Decorated|Đạt 30 giải Platinum Award.|c=30~tag=online
3|B|Stick Up Kid|Cướp đủ 20 cửa hàng.|c=20~tag=online
3|B|Enjoy Your Stay|Hoàn thành 10 hoạt động ở Los Santos.|c=10~tag=online
3|B|Crew Cut|Hoàn thành một Job cùng thành viên Crew.|tag=online
3|B|Full Refund|Hạ kẻ cướp do Lamar sai tới.|tag=online
3|B|Dialling Digits|Gọi trực thăng hỗ trợ của Merryweather.|tag=online
3|B|American Dream|Sở hữu căn hộ, gara và xe có bảo hiểm.|tag=online
3|B|A New Perspective|Chơi 15 giờ ở góc nhìn thứ nhất.|c=15~tag=online
""", ["https://www.powerpyx.com/gta-v-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), aliases=["GTA V", "GTA 5", "Grand Theft Auto 5"], expect=(1, 3, 5, 42))

# ------------------------------------------------------------------ Bloodborne
BB_END = "Mỗi kết thúc khóa các kết thúc còn lại – backup save (USB/PS Plus) trước trận Gehrman."
build("bloodborne", "Bloodborne", "2015-03-24", P(
    7, 50, 1, False, False,
    "Platinum khó (7/10), ~50 giờ. Một lần chơi nếu backup save trước kết thúc để lấy cả 3 kết thúc; phải làm Chalice Dungeon tới boss Yharnam.",
    ["Không cần DLC The Old Hunters cho Platinum.",
     "Kết thúc Childhood's Beginning cần ăn 3 Umbilical Cord trước trận Gehrman."]), [
    S(1, "Hành trình chính & boss", "Hạ boss, vào Cainhurst, Nightmare Lecture Building, Choir; nhặt vũ khí và công cụ thợ săn."),
    S(2, "Chalice Dungeon", "Lấy các chén thánh, tìm Blood Gem cấp 15+, hạ Yharnam, Pthumerian Queen."),
    S(3, "Ba kết thúc", "Backup save trước Gehrman, lấy lần lượt 3 kết thúc."),
], """
3|P|Bloodborne|Mở khóa tất cả trophy còn lại.
1|B|Cleric Beast|Hạ Cleric Beast.
1|B|Father Gascoigne|Hạ Father Gascoigne.
1|B|Blood-starved Beast|Hạ Blood-starved Beast.
1|B|Vicar Amelia|Hạ Vicar Amelia.
1|B|The Witch of Hemwick|Hạ phù thủy Hemwick.
1|B|Shadow of Yharnam|Hạ Shadow of Yharnam.
1|B|Rom, The Vacuous Spider|Hạ Rom.
1|B|The One Reborn|Hạ The One Reborn.
1|B|Micolash, Host of the Nightmare|Hạ Micolash.
1|B|Mergo's Wet Nurse|Hạ Mergo's Wet Nurse.
1|B|Darkbeast Paarl|Hạ Darkbeast Paarl.
1|B|Amygdala|Hạ Amygdala.
1|B|Martyr Logarius|Hạ Martyr Logarius.
1|B|Celestial Emissary|Hạ Celestial Emissary.
1|B|Ebrietas, Daughter of the Cosmos|Hạ Ebrietas.
2|B|Chalice of Pthumeru|Lấy chén thánh Pthumeru.
2|B|Chalice of Ailing Loran|Lấy chén thánh Ailing Loran.
2|B|Chalice of Isz|Lấy chén thánh Isz.
1|B|Blood Gem Contact|Nhặt Blood Gem đầu tiên.
1|B|Rune Contact|Nhặt Caryll Rune đầu tiên.
1|S|Cainhurst|Vào lâu đài Cainhurst.|t=Lấy thư mời Cainhurst Summons ở phòng khám đầu game, rồi đi xe ngựa ở Hemwick Charnel Lane.
1|S|Nightmare Lecture Building|Vào tòa giảng đường Byrgenwerth trong cơn ác mộng.
1|S|The Choir|Vào lãnh địa của Choir.|t=Lấy Upper Cathedral Key ở Yahar'gul, mở cổng tháp Cathedral Ward.
1|S|The Source of the Dream|Tìm xưởng cũ bị bỏ hoang.|t=Sau khi hạ Blood-starved Beast.
2|S|Blood Gem Master|Có Blood Gem cấp 15 trở lên.|t=Rơi ngẫu nhiên từ boss đầu dungeon Ailing Loran.
1|S|Rune Master|Có Caryll Rune quý hiếm (Formless Oedon).|t=Nhảy qua cửa sổ sau thang máy Cathedral Ward.
2|S|Weapon Master|Nâng một vũ khí lên +10.|t=Blood Rock là vật liệu khó kiếm nhất.
2|G|Hunter's Essence|Có đủ 26 vũ khí thợ săn.|c=26~m=Một số vũ khí;;Blade of Mercy và Burial Blade có thể lỡ – xem kỹ hướng dẫn; Burial Blade mua ở New Game+.
1|G|Hunter's Craft|Có đủ công cụ thợ săn đặc biệt.|c=9~t=Gom trước khi hạ boss cuối.
2|G|Yharnam, Pthumerian Queen|Hạ Yharnam ở tầng cuối Chalice Dungeon Pthumeru Ihyll.
3|G|Yharnam Sunrise|Kết thúc: chấp nhận yêu cầu cuối của Gehrman.|h~m=Kết thúc game;;""" + BB_END + """
3|G|Honoring Wishes|Kết thúc: hạ Gehrman.|h~m=Kết thúc game;;""" + BB_END + """
3|G|Childhood's Beginning|Kết thúc: ăn 3 Umbilical Cord rồi hạ Gehrman và Moon Presence.|h~m=Kết thúc game;;Ăn đủ 3 Umbilical Cord trước trận. """ + BB_END + """
""", ["https://powerpyx.com/guides/bloodborne.html", "https://www.gamepressure.com/bloodborne/list-of-all-trophies/z7aad1"],
    platforms=("PS4",), expect=(1, 6, 7, 20))

# ------------------------------------------------------------------ Demon's Souls
DS = "Không có chọn màn sau cốt truyện – làm trong lượt chơi hiện tại hoặc ở NG+."
build("demons_souls", "Demon's Souls", "2020-11-12", P(
    6, 50, 2, True, False,
    "Platinum khó vừa (5/10 nếu đã quen Soulsborne, ~7/10 nếu chưa), 2 lần chơi nếu dùng mẹo save. Gần như mọi trophy đều có thể bỏ lỡ; 2 trophy cần chơi online.",
    ["Chọn Providential Ring làm quà khởi đầu – cần cho trophy King of Rings.",
     "Nhiều nhẫn, phép phụ thuộc World/Character Tendency – xem kỹ trước khi đi tiếp."]), [
    S(1, "Lần 1 – boss & NPC", "Hạ boss theo thứ tự khuyến nghị, cứu Yuria, Sage Freke, Saint Urbain; làm các thử thách boss đặc biệt."),
    S(2, "NG+ & sưu tầm", "Gom đủ nhẫn, phép, phép lành; Northern Regalia; các kết thúc."),
    S(3, "Online", "Giúp người khác hạ boss và xâm nhập hạ một người chơi."),
], """
2|P|Slayer of Trophies|Mở khóa tất cả trophy còn lại.
1|B|Phalanx's Trophy|Hạ Phalanx.|t=Yếu với lửa.
1|B|Tower Knight's Trophy|Hạ Tower Knight.|t=Đánh mắt cá cho ngã rồi đánh đầu.
1|B|Penetrator's Trophy|Hạ Penetrator.
1|B|False King's Trophy|Hạ False King.
1|B|Armor Spider's Trophy|Hạ Armor Spider.
1|B|Flamelurker's Trophy|Hạ Flamelurker.|t=Yếu với phép.
1|B|Dragon God's Trophy|Hạ Dragon God.|t=Dùng cả hai nỏ lớn.
1|B|Fool's Idol's Trophy|Hạ Fool's Idol.|t=Hạ kẻ đang cầu nguyện trước.
1|B|Maneater's Trophy|Hạ hai con Maneater.
1|B|Old Monk's Trophy|Hạ Old Monk.
1|B|Adjudicator's Trophy|Hạ Adjudicator.
1|B|Old Hero's Trophy|Hạ Old Hero.|t=Hắn bị mù – đi chậm hoặc đeo Thief's Ring.
1|B|Storm King's Trophy|Hạ Storm King.|t=Dùng kiếm Storm Ruler ở cuối đấu trường.
1|B|Leechmonger's Trophy|Hạ Leechmonger.|t=Yếu với lửa.
1|B|Dirty Colossus' Trophy|Hạ Dirty Colossus.
1|B|Maiden Astraea's Trophy|Hạ Maiden Astraea.
3|S|Return to Form|Giúp người khác hạ một boss.|tag=online~t=Dùng Blue Eye Stone đặt dấu triệu hồi.
3|S|Unwelcome Guest|Xâm nhập và hạ một người chơi khác.|tag=online~t=Dùng Black Eye Stone, phải ra đòn cuối.
1|S|One Shall Fall|Hạ Tower Knight mà không giết cung thủ.|m=Trận Tower Knight;;Bỏ qua cung thủ, chỉ đánh boss.
1|B|Brother-in-Arms|Hạ Penetrator cùng Biorr.|m=Trận Penetrator;;Cứu Biorr ở Inner Ward trước.
1|B|Fists of Legend|Hạ Dragon God bằng Hands of God.|m=Trận Dragon God;;Trang bị Hands of God khi đánh.
1|S|Time for Rolling|Lăn né qua các loạt tên ở khu đầu Tower of Latria.
1|S|Not Fooled|Hạ Fool's Idol mà không đánh trúng bản sao.|m=Trận Fool's Idol;;Bản thật bắn tia linh hồn dày hơn.
1|S|One Shall Stand|Hạ Adjudicator mà không làm hắn ngã.|m=Trận Adjudicator;;Chỉ đánh vào đầu.
1|S|May you be unharmed|Hạ Maiden Astraea mà không giết Garl Vinland.|m=Trận Astraea;;Bắn cung từ xa vào Astraea.
2|G|Seekest soul power|Nhận sức mạnh của Old One ở kết thúc.|h~m=Kết thúc game;;Backup save, lấy kết thúc này rồi tải lại để lấy kết thúc còn lại.
1|B|A Dash of Sage|Cứu Sage Freke.|m=Prison of Hope;;Lấy Special Key sau lưng kẻ đang cầu nguyện.
1|B|Umbasa|Cứu Saint Urbain.|m=Shrine of Storms;;Patches đạp bạn xuống hố sau cầu thang khu 2.
1|S|Worthy of the Sword|Mang kiếm Makoto cho Satsuki.|m=Gặp Satsuki;;Đừng trang bị Makoto khi nói chuyện, nếu không hắn tấn công.
1|B|Road to Possibilities|Đưa Searing Demon Soul cho thợ rèn Ed.|t=Sau khi hạ Flamelurker.
2|S|One of the few|Có kiếm Istarelle.|m=World Tendency;;Đưa Valley of Defilement về Pure White trước.
1|B|Witch in the Tower|Cứu Yuria.|t=Bản PS5 cần mặc đủ bộ Official, không chỉ mũ.
2|G|Legacy of the Kings|Có Northern Regalia.|t=Rèn từ ba món ở chỗ Ed.
2|G|Sage's Trophy|Có mọi phép thuật.|tag=grind
2|G|Saint's Trophy|Có mọi phép lành (miracle).|tag=grind
2|G|King of Rings|Có mọi nhẫn.|tag=grind~t=Cần Providential Ring – chọn làm quà khởi đầu.
""", ["https://www.powerpyx.com/demons-souls-ps5-remake-trophy-guide-roadmap/"],
    aliases=["Demon's Souls Remake", "Demon's Souls PS5"], expect=(1, 5, 9, 22))

# ------------------------------------------------------------------ Astro Bot
build("astro_bot", "Astro Bot", "2024-09-06", P(
    3, 15, 1, False, False,
    "Platinum vui, không bỏ lỡ (có chọn màn sau cốt truyện), ~15 giờ. Khó nhất là The Golden Bot – cần đủ 120 mảnh ghép và 300 bot.",
    ["Không có save tay. Cần 15.000 xu để quay đủ 150 món ở Gatcha Lab – chơi lại màn để cày xu."]), [
    S(1, "Cốt truyện & giải cứu", "Đi 5 tinh vân, giải cứu bot, nhặt mảnh ghép, làm các trophy trong màn."),
    S(2, "Crash Site & dọn dẹp", "Mở các khu ở Crash Site, Gatcha, chụp ảnh, các trophy tương tác với bot khách mời; Great Master Challenge."),
], """
2|P|Astro-nomical!|Mở khóa tất cả trophy còn lại.
1|S|Unforgettable!|Lấy lại bộ nhớ của tàu mẹ – sau tinh vân Gorilla.
1|S|Solid Performance|Lấy lại SSD của tàu mẹ.
1|S|Doing It For You|Lấy lại GPU của tàu mẹ.
1|S|Keep It Cool|Lấy lại quạt tản nhiệt.
1|S|Take Cover!|Lấy lại vỏ bảo vệ.
1|G|A Lot To Process|Cứu CPU Kid – phá đảo.|h
1|B|One Bot Down...|Giải cứu bot đầu tiên.
1|S|Monkey See, Monkey Rescue|Cứu hết bot ở Gorilla Nebula.
1|S|Tentacular Spectacular|Cứu hết bot ở Tentacle System.
1|S|Fangs Very Much!|Cứu hết bot ở Serpent Starway.
1|S|Nowhere To Hide|Cứu hết bot ở Camo Cosmos.
1|S|Back To The Nest|Cứu hết bot ở Feather Cluster.
2|S|Lost And Found|Cứu hết bot ở Lost Galaxy (màn bí mật).
2|G|The Golden Bot|Giải cứu Special Master Bot.|t=Cần đủ 120 mảnh ghép và 300 bot để xây tường ở Tượng Vàng, rồi hoàn thành Great Master Challenge.
1|B|A Puzzling Start|Nhặt mảnh ghép đầu tiên.
2|S|Licence To Spend|Mở Gatcha Lab.|c=16~t=Cần 16 mảnh ghép.
2|S|Animal Attraction|Mở Safari Park.|c=64~t=Cần 64 mảnh ghép.
2|S|Splash My Dash|Mở gara Dual Speeder.|c=32~t=Cần 32 mảnh ghép.
2|S|Time For A Change|Mở Phòng thay đồ.|c=48~t=Cần 48 mảnh ghép.
2|S|Monumental Achievement|Mở Tượng Vàng.|c=120~t=Cần đủ 120 mảnh ghép.
2|B|First Prize|Quay được món Gatcha đầu tiên.
2|S|Money Well Spent|Có 150 phần thưởng Gatcha.|c=150~tag=grind~t=Mỗi lượt 100 xu.
2|B|Strike A Pose!|Chụp ảnh ở điểm chụp ảnh.|t=Lấy máy ảnh ở Safari Park, dùng các điểm phát sáng xanh ở Crash Site.
2|B|SingStars|Xem các bộ phận tàu cùng hát.|t=Sau cốt truyện, leo thang bên trái tàu PS5 rồi chờ.
1|B|What Is He Saying?|Bắn nước vào mặt Papa Tree khi ông hát.|t=Màn Trunk of Funk (Tentacle System).
1|B|Um Jammer Slammy|Úp rổ trong màn Construction Derby.|t=Gorilla Nebula.
1|B|Net Profit|Bắt bướm vàng.|t=Màn Apes On The Loose – đánh bụi cây xanh rồi bắt.
1|B|Eyes Of The All-Father|Hạ cả 8 con quạ.|c=8~t=Màn Bot of War (Tentacle System).
1|B|The Lost Eggacy|Nhặt đủ 3 hiện vật quả trứng.|c=3~t=Màn Dude Raiding (Serpent Starway).
1|B|What A Trip!|Hạ 7 địch bằng Tripcaster trong một mạng.|c=7~t=Màn Machine Learning (Feather Cluster).
1|B|Double Dug-in|Hạ hai Wormy cùng lúc.|t=Màn Wormy Passage, dùng Froggy Gloves.
1|B|Time To Cash In!|Trúng jackpot cả 4 máy đánh bạc.|c=4~t=Màn Slo-Mo Casino, dùng năng lực Slo-Mo.
1|B|Jumping Through Hoops|Nhảy qua vòng.|t=Màn Bubbling Under, dùng năng lực chim cánh cụt gần đàn cá heo.
2|B|Thick As Thieves|Chụp ảnh bot Drake và Lara Croft cùng nhau.
2|B|Thaw, God of Thunder!|Làm Kratos đóng băng bằng chính rìu của anh ta.|t=Cần bot Kratos, Thor và món Campfire của Kratos ở Crash Site.
2|B|Royally Stuck|Bị quả bóng dính lăn qua người.|t=Cần bot The Prince và món Rolling Star; tát anh ta.
2|B|Let's Twist Again|Nhảy cùng Crash Bandicoot.|t=Bấm Xuống cạnh Crash sau khi có món của anh ấy.
2|B|Deep-Pocket Dragon|Khiến Kazuma Kiryu rơi hết đồ.|t=Cần món Iconic Gate; tát liên tục.
2|B|KO!|Cho Ryu và Ken đánh nhau.|t=Đứng giữa hai người ở Crash Site.
2|B|Wall Buster|Phá một bức tường bot.
2|B|Keep It Together!|Đánh văng một bot khỏi tháp mà tháp không đổ.
2|B|Bot Bot Revolution|Nhảy cùng 100 bot.|c=100~t=Huýt sáo (Tam giác) rồi bấm Xuống.
2|B|At The Top Of My Game|Leo lên đỉnh tàu mẹ.|t=Sau 5 tinh vân, leo giàn giáo bên phải tàu PS5.
""", ["https://www.powerpyx.com/astro-bot-trophy-guide-roadmap/"],
    expect=(1, 2, 17, 24), version="0.2", checklists=AB_ALL)
