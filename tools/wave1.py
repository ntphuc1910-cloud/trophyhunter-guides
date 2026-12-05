"""Đợt 1: TLOU Part I, TLOU Part II, God of War (2018), God of War Ragnarök, Spider-Man 2,
Ghost of Tsushima, Elden Ring, Red Dead Redemption 2."""
from guidelib import build, S, P
from checklists_b import GOT_ALL
from checklists_d import ER_ALL, GOW_VALKYRIES

CS = "Lỡ thì chơi lại bằng Chọn chương."

# ------------------------------------------------------------------ TLOU Part I
build("tlou_part1", "The Last of Us Part I", "2022-09-02", P(
    3, 25, 1, False, False,
    "Platinum dễ, một lần chơi (gồm cả Left Behind), không có trophy độ khó – chơi mức dễ nhất cũng được. Không có gì bỏ lỡ vì có Chọn chương; phần lớn là nhặt đồ sưu tầm và vài tình huống đặc biệt.",
    ["Tải lại chương cũ sẽ khóa các chương sau – hãy save tay ở Epilogue trước khi dùng Chọn chương."]), [
    S(1, "Cốt truyện + sưu tầm", "Chơi Part 1 và Left Behind, nhặt hết mặt dây Firefly, truyện tranh, tài liệu, sách hướng dẫn, công cụ, bàn chế tạo; làm các tình huống đặc biệt khi đi qua."),
    S(2, "Dọn dẹp bằng Chọn chương", "Bổ sung đồ còn thiếu, hội thoại tùy chọn và câu đùa của Ellie."),
], """
2|P|It Can't Be for Nothing|Mở khóa tất cả trophy còn lại.
1|G|No Matter What|Phá đảo Part 1.|h
1|G|Don't Go|Phá đảo Left Behind.|h
1|G|Look for the Light|Tìm đủ mặt dây chuyền Firefly.|c=30~tag=grind
1|G|Endure and Survive|Nhặt đủ truyện tranh.|c=13
1|G|Chronicles|Tìm đủ ghi chú và hiện vật.|c=97~tag=grind
2|G|Getting to Know You|Hoàn thành mọi hội thoại tùy chọn.|c=60~t=Nhấn Tam giác khi hiện gợi ý trò chuyện. Theo dõi trong Chọn chương.
2|G|That's All I Got|Nghe hết các câu đùa của Ellie.|c=6~t=Một số câu phải đứng chờ đúng chỗ. Trophy chỉ đếm 3 câu cuối.
1|S|Something to Fight For|Tìm đủ sách hướng dẫn kỹ năng.|c=12
1|S|Combat Ready|Nâng cấp tối đa một vũ khí.|t=Súng lục ổ quay là rẻ nhất.
1|S|Master of Unlocking|Mở mọi cửa khóa bằng dao găm (Shiv).|c=13
1|S|Prepared for the Worst|Tìm mọi bàn chế tạo vũ khí.|c=11
1|S|Sticky Fingers|Mở mọi két sắt.|c=4
1|S|Sharpest Tool in the Shed|Tìm đủ bộ công cụ chế tạo.|c=5
1|S|Build 'Em Up, Break 'Em Down|Nâng cấp rồi dùng gãy 5 loại vũ khí cận chiến.|c=5~t=Gậy gỗ, gậy bóng chày, ống chì, dao rựa, rìu. Hai loại sắc xuất hiện ở khu Suburbs.
1|B|Fallen Firefly|Tìm một mặt dây Firefly.
1|B|Self Help|Tìm một sách hướng dẫn.
1|B|Savage Starlight Fan|Tìm một cuốn truyện tranh.
1|B|Geared Up|Chế tạo đủ 6 loại vật phẩm.|c=6~t=Bộ y tế, bom xăng, dao găm, nâng cấp cận chiến, bom đinh, bom khói.
1|B|In Memorium|Nhặt lại tờ ghi chú Frank vứt đi.|t=Chương High School Escape: nhặt thư, đợi Frank ném đi rồi nhặt lại. """ + CS + """
1|B|Lights Out|Tắt đèn pha mà không bị phát hiện.|t=Chương Escape the City, đoạn ban đêm cùng Henry. """ + CS + """
1|B|Waterlogged|Đi thiết bị dưới cống cùng Henry và Sam.|t=Chương Sewers: chở Ellie qua rồi nhảy lên thật nhanh. """ + CS + """
1|B|Left Hanging|Từ chối đập tay với Ellie.|t=Chương Hydroelectric Dam, trên cây cầu – đừng bấm nút. """ + CS + """
1|B|Who's a Good Boy?|Vuốt ve chú chó Buckley.|t=Chương Hydroelectric Dam khi Tommy dẫn đi tham quan. """ + CS + """
1|B|Nobody's Perfect|Tương tác với máy chơi Jak X.|t=Left Behind, khu trò chơi của Raja.
1|B|Brick Master|Thắng trò ném gạch.|t=Left Behind, Mallrats – save trước khi bắt đầu.
1|B|Angel Knives|Thắng mini game của Black Fang mà không mất máu.|t=Máy The Turning ở Left Behind; cần Nobody's Perfect trước.
1|B|Skillz|Thắng trò đấu súng nước.|t=Left Behind, chơi trốn tìm 3 ván thắng 2.
1|B|Live Bait|Dụ người nhiễm bệnh tấn công lũ cướp bằng gạch/chai.|t=Chương Enemy of My Enemy, trong cửa hàng thể thao.
""", ["https://pushsquare.com/guides/the-last-of-us-1-trophy-guide-all-trophies-and-how-to-get-the-platinum"],
    aliases=["TLOU Part 1", "The Last of Us Remake", "TLOU 1"], expect=(1, 7, 7, 14))

# ------------------------------------------------------------------ TLOU Part II
build("tlou_part2", "The Last of Us Part II", "2020-06-19", P(
    3, 30, 1, False, False,
    "Platinum dễ, không có trophy độ khó và không bỏ lỡ (có Chọn chương / New Game+). Thường cần New Game+ để đủ thực phẩm bổ sung và linh kiện cho trophy nâng cấp tối đa của cả Ellie và Abby.",
    ["Bản Remastered PS5 có thêm trophy chế độ Grounded/Permadeath nhưng không bắt buộc cho Platinum."]), [
    S(1, "Cốt truyện + sưu tầm", "Nhặt mọi bài huấn luyện, bàn chế tạo, thẻ bài, đồng xu, hiện vật, két sắt; ghé đủ địa điểm ở Downtown Seattle."),
    S(2, "New Game+ & dọn dẹp", "Chơi New Game+ để đủ tài nguyên nâng cấp toàn bộ kỹ năng và vũ khí; Chọn chương để bổ sung."),
], """
2|P|Every Last One of Them|Mở khóa tất cả trophy còn lại.
1|G|What I Had to Do|Phá đảo cốt truyện.|h
2|G|Survival Expert|Học mọi nâng cấp của Ellie và Abby.|tag=grind~t=Thường cần New Game+ để đủ thực phẩm bổ sung (Supplements).
2|G|Arms Master|Nâng cấp tối đa mọi vũ khí của Ellie và Abby.|tag=grind~t=Thường cần New Game+ để đủ linh kiện (Spare Parts).
1|G|Archivist|Tìm mọi hiện vật và nhật ký.
1|G|Master Set|Tìm đủ thẻ bài sưu tầm (Ellie).
1|G|Numismatist|Tìm đủ đồng xu (Abby).
1|G|Prepared for the Worst|Tìm mọi bàn chế tạo.
1|S|Mechanist|Nâng cấp tối đa một vũ khí.
1|S|Specialist|Học hết một nhánh kỹ năng.
1|S|Safecracker|Mở mọi két sắt.
1|S|Sightseer|Ghé 10 địa điểm ở Downtown Seattle.|c=10~g=Có báo cáo trophy không nổ – làm lại đoạn Downtown bằng Chọn chương hoặc New Game+.
1|S|Journeyman|Tìm mọi sách huấn luyện.
2|S|Survival Training|Học 25 nâng cấp nhân vật.|c=25
1|S|High Calibre|Tìm mọi vũ khí của Ellie và Abby.
1|S|In the Field|Tìm 12 bàn chế tạo.|c=12
1|B|Tools of the Trade|Chế tạo mọi loại vật phẩm.|t=Vài món cần học kỹ năng trước.
1|B|Tinkerer|Nâng cấp vũ khí lần đầu.
1|B|Apprentice|Học một nâng cấp nhân vật.
1|B|Starter Set|Tìm 5 thẻ bài.|c=5
1|B|Mint Condition|Tìm 5 đồng xu.|c=5
1|B|Looks Good on You|Đội mũ cho Joel.|t=Chương Birthday Gift (hồi tưởng).
1|B|Sharpshooter|Thắng cuộc thi bắn súng.|t=Chương Stadium, thi với Manny.
1|B|Put My Name Up|Lập kỷ lục trò bắn cung.|t=Chương Winter Visit.
1|B|Relic of the Sages|Tìm hiện vật kỳ lạ (Easter egg).
1|B|So Great and Small|Tìm chiếc nhẫn khắc chữ.|t=Easter egg ở chương Downtown.
""", ["https://www.pushsquare.com/guides/the-last-of-us-2-trophy-guide-all-trophies-and-how-to-get-the-platinum"],
    platforms=("PS4", "PS5"), aliases=["TLOU Part 2", "The Last of Us Part II Remastered", "TLOU 2"], expect=(1, 7, 8, 10))

# ------------------------------------------------------------------ God of War (2018)
build("god_of_war_2018", "God of War", "2018-04-20", P(
    4, 35, 1, False, False,
    "Platinum một lần chơi, không có gì bỏ lỡ – mọi thứ làm được sau cốt truyện. Độ khó không ảnh hưởng. Trophy khó nhất là hạ đủ 9 Valkyrie.",
    ["Không cần DLC cho Platinum."]), [
    S(1, "Cốt truyện", "Chơi cốt truyện, nhặt đồ trên đường."),
    S(2, "Khám phá & Favor", "Hoàn thành các Favor, khám phá hết vùng, giết quạ Odin, giải phóng rồng, mở Muspelheim/Niflheim."),
    S(3, "Valkyrie & dọn dẹp", "Nâng cấp trang bị rồi hạ 9 Valkyrie, hoàn thành Thử thách Muspelheim."),
], """
3|P|Father and Son|Mở khóa tất cả trophy còn lại.
1|G|Last Wish|Rải tro cốt của Faye – phá đảo.|h
2|G|Darkness and Fog|Lấy hết kho báu ở phòng trung tâm Workshop (Niflheim).
3|G|Fire and Brimstone|Hoàn thành mọi Thử thách Muspelheim.
2|G|Like Oil and Water|Hoàn thành mọi Favor của Brok và Sindri.
3|G|Chooser of the Slain|Hạ cả 9 Valkyrie.|c=9~t=Trophy khó nhất; nâng trang bị đủ mạnh trước.
2|S|Quick Tempered|Nâng tối đa thanh Rage.|c=9
2|S|Idunn's Orchard|Nâng tối đa máu.
2|S|The Truth|Đọc mọi đền thờ Jötnar.
2|S|Treasure Hunter|Đào mọi kho báu theo bản đồ.
2|S|Unfinished Business|Giúp mọi linh hồn lang thang.
2|S|Allfather Blinded|Giết mọi con quạ của Odin.|tag=grind
2|S|Curator|Nhặt đủ hiện vật.
2|S|Dangerous Skies|Giải phóng mọi con rồng.
3|S|All Will Fall|Hạ 1.000 kẻ địch.|c=1000
1|B|Dwarven Ingenuity|Nâng cấp một món giáp.
2|B|Worthy|Nâng tối đa rìu Leviathan.
1|B|A New Friend|Sống sót khỏi Rừng Phù thủy.|h
1|B|Feels Like Home|Giúp tộc Light Elf trở về nhà.|h
1|B|Round 2|Giải cứu Atreus.|h
1|B|Past Haunts|Lái thuyền rời Helheim.|h
1|B|Twilight Beckons|Hạ Baldur.|h
2|B|Primordial|Có bộ giáp Ancient.
2|B|Path of the Zealot|Có bộ giáp Traveler.
2|B|Why Fight It?|Nâng tối đa Blades of Chaos.
2|B|The Best Moves|Nâng tối đa một Runic Attack.
1|B|Nice Moves|Nhận một viên Runic Attack.
1|B|Troubling Consequences|Hạ Magni và Modi.|h
2|B|Beneath the Surface|Khám phá hết Hồ Chín Cõi.
1|B|Dragon Slayer|Hạ rồng trên núi.|h
2|B|Death Happened Here|Khám phá hết Veithurgard.
1|B|Promise Fulfilled|Chữa bệnh cho Atreus.|h
1|B|Enchanted|Gắn bùa phép vào giáp.
1|B|Best Dressed|Chế tạo trang phục cho Atreus.
1|B|The Journey Begins|Bảo vệ nhà khỏi Kẻ lạ mặt.|h
2|B|Trilingual|Học ngôn ngữ của Muspelheim và Niflheim.
1|B|Hello, Old Friend|Lấy lại Blades of Chaos.|h
""", ["https://powerpyx.com/god-of-war-2018-trophy-guide-roadmap", "https://www.gamepressure.com/god-of-war/trophies/z4ad78"],
    platforms=("PS4",), aliases=["God of War 2018", "God of War 4", "GoW 2018"], expect=(1, 5, 9, 22),
    version="0.2", checklists=[GOW_VALKYRIES])

# ------------------------------------------------------------------ God of War Ragnarök
build("god_of_war_ragnarok", "God of War Ragnarök", "2022-11-09", P(
    4, 50, 1, False, False,
    "Platinum gần như là 100% hoàn thành, một lần chơi, không có gì bỏ lỡ và độ khó không ảnh hưởng (40–50 giờ ở mức Story).",
    ["Không cần DLC Valhalla cho Platinum."]), [
    S(1, "Cốt truyện", "Phá đảo cốt truyện (~20 giờ)."),
    S(2, "100% & Favor", "Nhặt đồ sưu tầm, làm mọi Favor, săn ở Crater, hạ King Hrólf và Gná sau cốt truyện."),
], """
2|P|The Bear and the Wolf|Mở khóa tất cả trophy còn lại.
2|B|The Florist|Hái một bông hoa ở mỗi cõi trong 9 cõi.|c=9~t=Favor Nine Realms in Bloom.
2|B|The Librarian|Nhặt đủ sách.|c=14
2|B|The Curator|Nhặt đủ hiện vật.|c=38
1|B|How It Started|Trang bị một bùa phép (Enchantment).
1|B|Spit Shine|Nâng cấp một món giáp.
1|S|Spartan Ways|Học mọi kiểu Spartan Rage.|h
2|S|Full Belly|Ăn đủ 15 táo Idunn và 15 sừng rượu Blood Mead.|t=Đều nằm trong rương Nornir (35 rương).
1|B|Knock off the Rust|Mua một kỹ năng.
1|B|A Grizzly Encounter|Hạ con gấu Bjorn.|h
1|B|Blood Debt|Hạ Thor (trận đầu).|h
1|B|Backyard Brawl|Hạ Vanadis.|h
1|B|Root of the Problem|Hạ Níðhöggr.|h
1|B|The Cauldron|Phá vạc của Grýla.|h
1|B|Off the Leash|Hạ Garm.|h
1|B|Comeuppance|Hạ Heimdall.|h
1|B|Better Together|Hạ Hrist và Mist.|h
2|S|Phalanx|Có đủ 5 loại khiên.|c=5
2|S|Collector|Có đủ thánh tích và chuôi kiếm.|c=14~g=Có báo cáo lỗi không đếm đủ – kiểm tra lại các món chế tạo cần Lost Pages.
2|S|Dragon Slayer|Chế tạo bộ giáp Vảy Rồng.|t=Mở qua Favor For Vanaheim; không cần nâng cấp.
2|S|How It's Going|Sửa hoàn toàn bùa Yggdrasil.|t=Cần đủ ngọc Jewel of Yggdrasil.
2|S|Funeral for a Friend|Dự tang lễ – Favor A Viking Funeral sau cốt truyện.|h
2|B|Rebel Leader|Trả búa cho quân nổi dậy – Favor Spirit of Rebellion.
2|B|New Friends|Lấy quả cầu cho Lunda – Favor The Mysterious Orb.
2|S|Full Gufa|Giải phóng Hafgufa – Favor Secret of the Sands và Song of the Sands.
2|S|Making Amends|Giải phóng Lyngbakr – Favor The Weight of Chains.
2|S|It Was a Good Day|Lấy lại Mardoll – Favor Freya's Missing Peace.
2|S|Invasive Species|Hoàn thành mọi cuộc săn ở Crater.|c=9
2|S|Besties|Vuốt ve Speki và Svanna – Favor Animal Instincts.
2|S|Rightful Place|Trả đủ 6 Lindwyrm cho Ratatoskr.|c=6
2|S|Pure of Hart|Trả 4 con hươu bốn mùa – Favor A Stag for All Seasons.
2|S|Trials by Fire|Hoàn thành Thử thách Muspelheim.|t=Cần ghép đủ hai nửa hạt giống Muspelheim.
2|G|Ready for Commitment|Nâng tối đa một bộ giáp (cấp 9).
1|G|Ragnarok|Hạ Odin.|h
2|G|Grave Mistake|Hạ King Hrólf.|t=Xuất hiện sau khi xong mọi bia mộ Berserker.
2|G|The True Queen|Hạ Gná.|t=Boss tùy chọn sau cốt truyện.
""", ["https://pushsquare.com/guides/god-of-war-ragnarok-trophy-guide-all-trophies-and-how-to-unlock-the-platinum",
      "https://www.powerpyx.com/god-of-war-ragnarok-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), aliases=["God of War Ragnarok", "GoW Ragnarok"], expect=(1, 4, 15, 16))

# ------------------------------------------------------------------ Spider-Man 2
build("marvels_spider_man_2", "Marvel's Spider-Man 2", "2023-10-20", P(
    2, 38, 1, False, False,
    "Platinum dễ, một lần chơi, không bỏ lỡ và không có trophy độ khó. Sau cốt truyện vẫn làm được mọi hoạt động phụ và sưu tầm.",
    ["Hai trophy đếm số địch hạ gục sẽ khó hơn ở độ khó cao."]), [
    S(1, "Cốt truyện", "Phá đảo 33 nhiệm vụ chính, làm hoạt động phụ trên đường."),
    S(2, "100% các quận", "Hoàn thành mọi hoạt động, sưu tầm, căn cứ Hunter, tổ Symbiote."),
    S(3, "Trophy kỹ năng", "Các trophy combo, lượn, bắn tơ – làm bất cứ lúc nào."),
], """
2|P|Dedicated|Mở khóa tất cả trophy còn lại.
2|G|Superior|Hoàn thành 100% mọi quận.|tag=grind
1|G|Heal the World|Phá đảo cốt truyện.|h
2|S|To the Max|Mua mọi nâng cấp Gadget.
2|S|Kitted Out|Mua mọi bộ đồ có sẵn.
2|S|Behind the Masks|Hoàn thành "Grand Finale" (sau mọi Mysterium).
2|S|Amazing|Đạt cấp tối đa.|c=60
2|S|Data Collector|Hoàn thành "Target Identified".
2|S|Crimson Hour|Hoàn thành "It Was Meant for Me" – nhiệm vụ cuối chuỗi The Flame.
2|S|Exterminator|Phá mọi tổ Symbiote.
2|S|Grains of Sand|Nhặt đủ ký ức của Marko.
1|S|Leave Us Alone|Hoàn thành "Don't Be Scared".|h
1|S|The Great Hunt|Hoàn thành "Anything Can Be Broken".|h
2|S|Seek and Destroy|Hoàn thành mọi căn cứ Hunter.
2|S|Friendly Neighborhood Spider-Man|Hoàn thành mọi yêu cầu trên app FNSM.
1|S|Medicine|Hoàn thành "It Chose You".|h
3|S|Surge|Dùng kỹ năng Symbiote 25 lần trong Symbiote Surge.|c=25~t=Bật Surge bằng L3+R3.
2|S|Foundational|Hoàn thành mọi thí nghiệm EMF.
3|S|Evolved|Hạ 100 địch bằng kỹ năng Evolved Venom (Miles).|c=100
3|S|Armed and Dangerous|Hạ 100 địch bằng kỹ năng Spider Arm (Peter).|c=100
1|B|Another Way|Hoàn thành "No Escape".|h
2|B|Fully Loaded|Mua mọi nâng cấp Suit Tech.
2|B|Brooklyn Pride|Hoàn thành "A Gift" – nhiệm vụ cuối Brooklyn Visions.
2|B|My Community|Hoàn thành "Hard Bop".
1|B|I Quit|Hoàn thành "This Isn't You".|h
2|B|Funky Wireless Protocols|Tìm mọi Spider-Bot.
1|B|Stylish|Trang bị một kiểu dáng bộ đồ.
3|B|Slack Line|25 lần hạ gục lén từ dây tơ.|c=25
3|B|Hang Ten|30 động tác trên không liên tiếp không chạm đất.|c=30~t=Đu dọc các đại lộ dài cạnh Central Park.
3|B|Overdrive|Miles kéo 6+ địch cùng lúc bằng Reverse Flux.|c=6
2|B|Home Run!|Chạy quanh các gôn ở sân Big Apple Ballers.
2|B|Just Let Go|Miles tìm chiếc cúp khoa học của Miles và Phin.
2|B|You Know What to Do|Peter viếng mộ dì May.
3|B|Soar|Lượn từ Financial District tới Astoria chỉ bằng Web Wings.|t=Được dùng luồng gió.
3|B|Splat|Thất bại một động tác trước khi tiếp đất.|t=Buông tơ, giữ Vuông rồi để nhân vật rơi xuống đất.
2|B|A New Adventure|Giúp Howard (yêu cầu FNSM).
3|B|Resourceful|Thu tổng 10.000 Tech Parts.|c=10000
2|B|Co-Signing|Hoàn thành mọi Tech Stash (Prowler).
1|B|You're Gonna Need Help|Hoàn thành "Surface Tension" – nhiệm vụ đầu.|h
2|B|New York, New York|Hoàn thành mọi Photo Op.
1|B|Antidote|Hạ Symbiote khi có trạng thái Anti-Venom.|h
1|B|A New Suit|Nhận Bộ đồ đen.|h
""", ["https://www.pushsquare.com/guides/marvels-spider-man-2-trophy-guide-all-trophies-and-how-to-get-the-platinum"],
    aliases=["Spider-Man 2", "Spiderman 2"], expect=(1, 2, 17, 22))

# ------------------------------------------------------------------ Ghost of Tsushima
build("ghost_of_tsushima", "Ghost of Tsushima", "2020-07-17", P(
    3, 50, 1, False, False,
    "Platinum thư thả, một lần chơi, không có gì bỏ lỡ và độ khó không ảnh hưởng. Phần chính: 61 Tales, giải phóng toàn đảo, sưu tầm.",
    ["Có báo cáo lỗi tiến trình – nên save tay sau mỗi nhiệm vụ.",
     "Chuyển save từ PS4 sang PS5 (Director's Cut) tự mở khóa trophy, trừ trophy Photo Mode."]), [
    S(1, "Cốt truyện", "Ba hồi của cốt truyện chính."),
    S(2, "Tales & giải phóng đảo", "Tales của đồng minh, Mythic Tales, 61 Tales of Tsushima, giải phóng mọi vùng chiếm đóng."),
    S(3, "Sưu tầm & kỹ năng", "Đền thờ, suối nước nóng, haiku, tre, đèn biển; các trophy chiến đấu."),
], """
3|P|Living Legend|Mở khóa tất cả trophy còn lại.
1|B|Gathering Storm|Lấy lại thanh katana nhà Sakai.|h
1|B|Point of No Return|Phá bỏ quy tắc để giúp người bạn mới.|h
1|B|Company of Wolves|Chiêu mộ ronin Nón Rơm.|h
1|B|Stoking the Flame|Giải cứu Taka.|h
1|B|Family Reunion|Giải thoát Lãnh chúa Shimura.|h
1|B|Leader of the People|Tập hợp nông dân Yarikawa.|h
1|B|Birthright|Lấy lại bộ giáp của cha.|h
1|B|Dying Embers|Diệt trừ kẻ phản bội.|h
1|B|The Ghost|Chấp nhận danh phận mới.|h
1|B|The Exiled Alliance|Đoàn tụ đồng minh ở phương bắc băng giá.|h
1|B|Sovereign End|Đối đầu Khan.|h
1|G|Mono No Aware|Phá đảo cốt truyện.|h
2|S|The Warrior Monk|Hoàn thành mọi Tale của Norio.|c=9
2|S|The Vengeful Warrior|Hoàn thành mọi Tale của Masako.|c=9
2|S|The Unbending Archer|Hoàn thành mọi Tale của Ishikawa.|c=9
2|S|The Headstrong Thief|Hoàn thành mọi Tale của Yuna.|c=4
2|S|Teller of Tales|Hoàn thành mọi Mythic Tale.|c=7
2|G|Helping Sword Hand|Hoàn thành mọi Tales of Tsushima.|c=61~tag=grind
3|B|Flash of Steel|Hạ 20 địch bằng phản đòn sau Perfect Parry.|c=20~t=Mua kỹ năng Perfect Parry trước.
3|B|Witness Protection|Bắn hạ một kẻ địch đang sợ hãi bỏ chạy.
3|B|All in the Wrist|Hạ 5 địch trong một lần Standoff.|c=5~t=Nâng giáp Sakai và mua kỹ năng Standoff Streak.
3|B|Open for Business|Làm choáng địch 50 lần.|c=50~t=Thế Water, giữ Tam giác.
2|B|There Can Be Only One|Thắng mọi trận đấu tay đôi.|c=25
3|S|Have a Nice Fall|Đá địch rơi khỏi gờ cao.|t=Cần kỹ năng đá; làm sớm ở các trại cố định.
3|B|Haunting Precision|Hạ 20 địch bằng Ghost Stance.|c=20
2|B|The Ghost of Legend|Đạt danh hiệu Huyền thoại Bóng ma.
1|B|Quick Study|Học đủ 4 thế kiếm.|c=4
3|B|Every Trick in the Book|Học các kỹ thuật vũ khí ném Ghost Weapon.
3|B|The Perfect Storm|Nâng tối đa thanh kiếm.|t=Dành dụm vật liệu.
3|B|A Charming Man|Trang bị bùa ở đủ 6 ô.|c=6~t=Làm đền Inari để mở ô.
3|B|Gifted|Nhặt 10 món quà ở bàn thờ quà.|c=10
3|B|Slay|Có 30 món trang trí.|c=30
3|B|Light the Way|Thắp sáng 8 ngọn hải đăng.|c=8~t=Một ngọn cần tiến tới hồi 3.
1|B|Den of Thieves|Khám phá Umugi Cove.|h
3|B|Favor of the Kami|Viếng đủ 16 đền Thần đạo.|c=16
3|B|Honor the Unseen|Cúi chào 10 bàn thờ ẩn.|c=10~t=Không đánh dấu trên bản đồ.
3|B|Lost and Found|Tìm một Pillar of Honor và lấy bộ kiếm.
3|B|Monochrome Masters|Mua đồ từ thương nhân nhuộm Đen hoặc Trắng.
3|S|Cooper Clan Cosplayer|Hóa trang thành tên trộm huyền thoại (Sly Cooper).
3|B|Dirge of the Fallen Forge|Thổi bài "Lament of the Storm" ở mộ một người bạn.|t=Cần 5 con dế hát và tiến tới hồi 2.
3|B|A Moment in Time|Tùy chỉnh một cảnh trong Photo Mode.
3|B|Avid Reader|Nhặt 20 tài liệu.|c=20
3|B|Know Your Enemy|Nhặt 20 hiện vật Mông Cổ.|c=20
3|S|Body, Mind, and Spirit|Hoàn thành mọi suối nước nóng, haiku, đền Inari và chém tre.|g=Có báo cáo lỗi đếm – kiểm tra kỹ từng loại.
2|B|Hero of the People|Giải phóng 12 vùng chiếm đóng ở Izuhara.|c=12
2|B|A Fight For The Isle…|Giải phóng mọi vùng chiếm đóng ở Izuhara.
2|B|Good Riddance|Giải phóng 8 vùng chiếm đóng ở Toyotama.|c=8
2|B|Securing Sanctuary…|Giải phóng mọi vùng chiếm đóng ở Toyotama.
2|B|Mass Eviction|Giải phóng 7 vùng chiếm đóng ở Kamiagata.|c=7
2|B|A New Safe Haven|Giải phóng mọi vùng chiếm đóng ở Kamiagata.
2|S|Master Liberator|Giải phóng toàn đảo Tsushima.
""", ["https://www.powerpyx.com/ghost-of-tsushima-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), aliases=["Ghost of Tsushima Director's Cut"], expect=(1, 2, 9, 40),
    version="0.2", checklists=GOT_ALL)

# ------------------------------------------------------------------ Elden Ring
ER_END = "Mỗi kết thúc khóa các kết thúc còn lại – backup save (USB/PS Plus) ngay trước khi chạm vào ngai/hành động cuối, rồi tải lại để lấy kết thúc khác."
build("elden_ring", "Elden Ring", "2022-02-25", P(
    7, 80, 1, False, False,
    "Platinum khó vừa (6–7/10), một lần chơi nếu backup save trước kết thúc. Gồm nhiều boss tùy chọn, sưu tầm vũ khí/bùa/phép huyền thoại và 3 kết thúc.",
    ["Có 5 trophy có thể bỏ lỡ: 3 kết thúc, Legendary Armaments và Lichdragon Fortissax.",
     "Người chơi khác có thể thả đồ huyền thoại cho bạn nếu lỡ."]), [
    S(1, "Hành trình chính & boss", "Hạ các boss chính và tùy chọn trên đường, khôi phục Great Rune, đốt Erdtree."),
    S(2, "Sưu tầm huyền thoại & nhiệm vụ NPC", "Gom đủ vũ khí, bùa, phép, tro huyền thoại; làm chuỗi nhiệm vụ Ranni và Fia trước khi tới Farum Azula."),
    S(3, "Ba kết thúc", "Backup save trước trận cuối, lấy lần lượt cả 3 kết thúc."),
], """
3|P|Elden Ring|Mở khóa tất cả trophy còn lại.
3|G|Elden Lord|Đạt kết thúc Elden Lord.|h~m=Kết thúc game;;""" + ER_END + """
3|G|Age of the Stars|Đạt kết thúc Age of the Stars.|h~m=Chuỗi nhiệm vụ Ranni;;Làm hết chuỗi nhiệm vụ của Ranni và không giết Renna/Ranni. """ + ER_END + """
3|G|Lord of Frenzied Flame|Đạt kết thúc Lord of Frenzied Flame.|h~m=Kết thúc game;;""" + ER_END + """
1|S|Shardbearer Godrick|Hạ Godrick ở lâu đài Stormveil.
1|S|Shardbearer Radahn|Hạ Radahn ở lâu đài Redmane.
1|S|Shardbearer Morgott|Hạ Morgott ở Kinh đô Hoàng gia.|h
1|S|Shardbearer Rykard|Hạ Rykard ở Volcano Manor.
1|S|Shardbearer Malenia|Hạ Malenia ở Haligtree – một trong những boss khó nhất.
1|S|Shardbearer Mohg|Hạ Mohg ở cung điện Mohgwyn.
1|S|Maliketh the Black Blade|Hạ Maliketh ở Farum Azula.|h
1|S|Hoarah Loux the Warrior|Hạ Hoarah Loux ở ngai Elden.|h
1|S|Dragonlord Placidusax|Hạ Placidusax ở Farum Azula (tùy chọn, ẩn).
2|S|God-Slaying Armament|Nâng một vũ khí lên tối đa.|t=Vũ khí thường +25, vũ khí đặc biệt +10.
2|S|Legendary Armaments|Có đủ 9 vũ khí huyền thoại.|c=9~m=Khi Kinh đô bị biến đổi;;Lấy Bolt of Gransax trong Kinh đô trước khi tới Farum Azula.
2|S|Legendary Ashen Remains|Có đủ 6 tro triệu hồi huyền thoại.|c=6
2|S|Legendary Sorceries and Incantations|Có đủ 7 phép huyền thoại.|c=7
2|S|Legendary Talismans|Có đủ 8 bùa huyền thoại.|c=8
1|B|Rennala, Queen of the Full Moon|Hạ Rennala ở Học viện Raya Lucaria.
2|B|Lichdragon Fortissax|Hạ Fortissax qua chuỗi nhiệm vụ của Fia.|h~m=Chuỗi nhiệm vụ Fia;;Không giết Fia; hoàn thành chuỗi trước khi tới Farum Azula.
1|B|Godskin Duo|Hạ cặp Godskin ở Farum Azula.|h
1|B|Fire Giant|Hạ Người khổng lồ lửa.|h
1|B|Dragonkin Soldier of Nokstella|Hạ boss ở sông Ainsel.
1|B|Regal Ancestor Spirit|Hạ boss ở Hallowhorn Grounds.
1|B|Valiant Gargoyle|Hạ boss ở sông Siofra.
1|B|Margit, the Fell Omen|Hạ Margit ở Stormhill.
1|B|Red Wolf of Radagon|Hạ sói đỏ ở Học viện.
1|B|Godskin Noble|Hạ Godskin Noble ở đền Eiglay.
1|B|Magma Wyrm Makar|Hạ rồng dung nham ở Ruin-Strewn Precipice.
1|B|Godfrey, the First Lord|Hạ Godfrey trong Kinh đô.|h
1|B|Mohg, the Omen|Hạ Mohg dưới cống Kinh đô.
1|B|Mimic Tear|Hạ Mimic Tear ở Nokron.
1|B|Loretta, Knight of the Haligtree|Hạ Loretta ở Haligtree.
1|B|Astel, Naturalborn of the Void|Hạ Astel ở sông Ainsel.
1|B|Leonine Misbegotten|Hạ boss ở bán đảo Weeping.
1|B|Royal Knight Loretta|Hạ Loretta ở Caria Manor.
1|B|Elemer of the Briar|Hạ Elemer ở lâu đài Shaded.
1|B|Ancestor Spirit|Hạ boss ở sông Siofra.
1|B|Commander Niall|Hạ Niall ở lâu đài Sol.
1|B|Roundtable Hold|Tới Roundtable Hold.|t=Chết dưới tay Margit hoặc nhận lời Melina khi nghỉ ở Site of Grace.
1|B|Great Rune|Khôi phục sức mạnh một Great Rune.
1|B|Erdtree Aflame|Đốt cây Erdtree.|h
""", ["https://www.powerpyx.com/elden-ring-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), expect=(1, 3, 14, 24),
    version="0.2", checklists=ER_ALL)

# ------------------------------------------------------------------ Red Dead Redemption 2
RDR_MISS = "Trước khi hết Chương 4"
build("red_dead_redemption_2", "Red Dead Redemption 2", "2018-10-26", P(
    6, 270, 1, True, False,
    "Platinum rất dài (~240–300 giờ): 100% hoàn thành, 70 huy chương vàng nhiệm vụ và 17 trophy Red Dead Online. Có 4 trophy bỏ lỡ được trong Chương 2–4.",
    ["Dùng cheat sẽ khóa trophy.", "Trophy Online cần PS Plus và tốn nhiều giờ lên cấp 50."]), [
    S(1, "Cốt truyện (chú ý missable)", "Giữ danh dự cao, làm hoạt động đồng đội, quyên góp, giao đồ trại trước hết Chương 4."),
    S(2, "100% & huy chương vàng", "Sau Epilogue: dọn 100%, săn – nghiên cứu – lột da mọi loài, chơi lại nhiệm vụ lấy vàng."),
    S(3, "Red Dead Online", "Hoàn thành phần mở đầu online, nhiệm vụ, sự kiện, lên cấp 50."),
], """
3|P|Legend of the West|Mở khóa tất cả trophy còn lại.
1|B|Back in the Mud|Hoàn thành Chương 1.|h
1|B|Just a Scratch|Hoàn thành "Enter, Pursued by a Memory".|h
1|B|To Greener Pastures|Hoàn thành Chương 2.|h
1|B|Settling Feuds|Hoàn thành Chương 3.|h
1|B|Washed Ashore|Hoàn thành Chương 4.|h
1|B|No Traitors|Hoàn thành Chương 5.|h
1|B|Third Time Lucky|Hoàn thành "Goodbye, Dear Friend".|h
1|S|Redemption|Hoàn thành "Red Dead Redemption".|h
1|B|Cowboy Builder|Hoàn thành "A New Jerusalem".|h
1|G|Endless Summer|Hoàn thành Epilogue.|h
1|S|Lending a Hand|Hoàn thành mọi nhiệm vụ phụ danh dự.|m=Chương 6;;Chơi danh dự, đạt danh dự cấp 4 trước Chương 6.
2|G|Best in the West|Đạt 100% hoàn thành.|tag=grind
2|S|Gold Rush|Đạt 70 huy chương vàng trong nhiệm vụ.|c=70~tag=grind~t=Trophy khó nhất; chơi lại nhiệm vụ, một lượt phải đạt mọi yêu cầu.
1|B|Friends With Benefits|Làm một hoạt động cùng đồng đội ở mỗi Chương 2, 3, 4.|m=""" + RDR_MISS + """;;Mỗi chương làm ít nhất một hoạt động cùng đồng đội.
2|B|Hobby Horse|Chơi đủ 4 trò bàn (poker, blackjack, domino, five finger fillet).|t=Chỉ cần bắt đầu chơi, không cần thắng.
2|B|Breaking and Entering|Lấy kho đồ ở 4 trang trại.|c=4
2|B|Artificial Intelligence|Khám phá số phận của Marco Dragic.|t=Chuỗi Stranger ở Saint Denis.
2|B|Take From the Rich|Cướp hoặc lục được $250.|c=250
1|B|Give to the Poor|Quyên góp $250 vào hòm trại.|c=250~m=""" + RDR_MISS + """;;Quyên góp dần trong các chương đầu.
2|B|Pony Up|Tiêu $5.000 ở cửa hàng.|c=5000~t=Save rồi tải lại để lấy lại tiền.
2|B|Extreme Personality|Đạt danh dự tối đa hoặc tối thiểu.
2|B|Western Stranger|Hoàn thành 10 chuỗi nhiệm vụ Stranger.|c=10
2|B|Bountiful|Bị truy nã $250 trong 3 ngày ở mọi bang.|t=Làm sau cốt truyện, cả New Austin.
2|S|Collector's Item|Hoàn thành một bộ sưu tầm.|t=Khắc đá (Rock Carvings) là nhanh nhất.
2|B|Paying Respects|Tìm mộ của 9 đồng đội.|c=9
1|B|Errand Boy|Giao 5 món đồ trại yêu cầu.|c=5~m=""" + RDR_MISS + """;;Giao đồ theo yêu cầu của người trong trại từ Chương 2 đến 4.
2|B|It's Art|Đặt tượng sóc.|t=Sau cốt truyện, tìm 6 chỗ ẩn.
2|B|Self Sufficient|Chế tạo 30 món khác nhau.|c=30
2|B|Skin Deep|Lột da mọi loài có thể lột.|tag=grind~t=Không cần động vật ở Guarma.
2|B|Zoologist|Nghiên cứu mọi loài động vật.|tag=grind~t=Dùng ống nhòm, bấm R1.
2|B|It was THIS Big!|Câu cá nặng từ 16 lb.
2|B|Locked and Loaded|Nâng cấp mọi bộ phận của một khẩu súng.
2|B|Grin and Bear it|Hạ 18 con gấu khi bị gấu tấn công.|c=18~t=Súng Carbine Repeater với đạn Express.
2|B|Trusty Steed|Đạt độ gắn bó tối đa với ngựa.|t=Giữ một con ngựa suốt.
3|B|Breakout|Hoàn thành phần mở đầu Red Dead Online.|tag=online
3|B|Series Major|Tham gia một loạt trận Series.|tag=online
3|B|Gun For Hire|Nhận 10 nhiệm vụ tự do.|c=10~tag=online
3|B|Eventful|Tham gia 5 sự kiện tự do.|c=5~tag=online
3|B|Buckle Up|Đạt 5 khóa thắt lưng vàng.|c=5~tag=online
3|B|The Real Deal|Đạt MVP 3 lần.|c=3~tag=online~t=Cần từ 4 người chơi.
3|B|Horses for Courses|Sở hữu 5 con ngựa.|c=5~tag=online
3|B|Getting Started|Đạt cấp 10 online.|c=10~tag=online
3|G|Notorious|Đạt cấp 50 online.|c=50~tag=online,grind
3|B|All's Fair|Chặn nhiệm vụ tự do của posse đối thủ.|tag=online
3|B|Home Comforts|Mua 5 nâng cấp trại.|c=5~tag=online
3|B|Non-Regulation|Chế tạo 25 viên đạn.|c=25~tag=online
3|B|Posse Up|Lập một posse cố định.|tag=online
3|B|Master Craftsman|Chế tạo 20 món không phải đạn.|c=20~tag=online
3|B|Butchered|Bán 20 món cho người bán thịt.|c=20~tag=online
3|B|Picked to Perfection|Hái 25 cây.|c=25~tag=online
3|B|Strength in Numbers|Hoàn thành nhiệm vụ tự do với posse từ 2 người.|tag=online
""", ["https://www.powerpyx.com/red-dead-redemption-2-trophy-guide-roadmap/"],
    platforms=("PS4",), aliases=["RDR2", "Red Dead 2"], expect=(1, 3, 4, 44))
