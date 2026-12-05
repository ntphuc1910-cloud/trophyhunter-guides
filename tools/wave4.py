"""Đợt 4: Clair Obscur, Death Stranding 2, Baldur's Gate 3, Hogwarts Legacy, Ratchet & Clank Rift Apart, Days Gone."""
from guidelib import build, S, P

# ------------------------------------------------------------------ Clair Obscur: Expedition 33
build("clair_obscur", "Clair Obscur: Expedition 33", "2025-04-24", P(
    3, 60, 1, False, False,
    "Dễ, 50–70 giờ, một lần chơi, độ khó không ảnh hưởng trophy. Có 5 trophy bỏ lỡ, phần lớn nằm ở Prologue.",
    ["Game chỉ autosave (21 ô). Về màn hình chính sẽ buộc autosave.",
     "Ở Prologue: lấy Old Key ở lễ hội và đánh con Mime (trophy và đĩa nhạc chỉ có ở đó)."]), [
    S(1, "Prologue", "Lấy Old Key, hạ Mime ở Prologue, nhặt đĩa nhạc và nhật ký theo hướng dẫn."),
    S(2, "Act 1–2", "Đi cốt truyện, nhặt đĩa nhạc ở trại Act 2; để dành một boss Chromatic để lấy Professional."),
    S(3, "Act 3 & hậu game", "Chọn \"(Truth)\" với Maelle, làm khu phụ, boss tùy chọn, Endless Tower, Simon."),
], """
3|P|The Greatest Expedition in History|Mở khóa tất cả trophy còn lại.
1|B|Lumière|Hoàn thành Prologue.|h
2|B|Spring Meadows|Hoàn thành Spring Meadows.|h
2|B|Flying Waters|Hoàn thành Flying Waters.|h
2|B|Ancient Sanctuary|Hoàn thành Ancient Sanctuary.|h
2|B|Gestral Village|Hoàn thành Gestral Village.|h
2|B|Esquie's Nest|Hoàn thành Esquie's Nest.|h
2|B|Stone Wave Cliffs|Hoàn thành Stone Wave Cliffs.|h
2|B|Forgotten Battlefield|Hoàn thành Forgotten Battlefield.|h
2|B|Monoco's Station|Hoàn thành Monoco's Station.|h
2|B|Old Lumière|Hoàn thành Old Lumière.|h
2|B|First Axon|Hạ Axon thứ nhất.|h
2|B|Second Axon|Hạ Axon thứ hai.|h
2|B|Monolith|Tới Monolith.|h
2|S|Paintress|Hạ Paintress.|h
2|B|Back to Lumière|Trở lại Lumière ở Act 2.|h
3|G|The End|Hạ trùm cuối ở Old Lumière.|h
3|B|Plane, Train, and Submarine|Mở mọi khả năng của Esquie.|t=Khả năng cuối cần thân thiết với Esquie cấp 6.
1|B|Follow The Trail|Nhặt đủ 49 nhật ký.|c=49~m=Cần Old Key lấy ở Prologue.;;Lấy Old Key ở lễ hội đầu game.
3|B|Aiding the Enemy|Hoàn thành mọi nhiệm vụ Nevron.|t=Nói hết thoại với từng Nevron.
3|G|Peace At Last|Hạ Simon.|t=Boss tùy chọn cuối game.
3|B|Gestral Games|Thắng cả 5 trò chơi Gestral.|c=5~t=Raft Volley chơi mức thường là đủ.
3|S|Clea|Hạ Clea.|t=Boss tùy chọn ở Flying Manor (Act 3).
3|S|"Endless"|Thắng cả 33 trận ở Endless Tower.|c=33
3|B|Lost Gestrals|Tìm đủ 9 Gestral thất lạc.|c=9
3|B|À On|Hạ Serpenphare.|t=Boss thế giới tùy chọn.
3|B|Sprong|Hạ Sprong.|t=Boss thế giới tùy chọn.
3|S|Noir et Blanc|Giải xong Painting Workshop.
3|B|Sciel|Thân thiết với Sciel cấp 7.
3|B|Monoco|Thân thiết với Monoco cấp 7.
3|B|Maelle|Thân thiết với Maelle cấp 7.|m=Lựa chọn thoại ở Act 3.;;Chọn "(Truth)".
3|B|Lune|Thân thiết với Lune cấp 7.
3|B|Esquie|Thân thiết với Esquie cấp 7.
2|B|Weapon Upgrade|Nâng cấp vũ khí một lần.|t=Gặp Curator ở trại.
3|B|Weapon Mastery|Nâng tối đa một vũ khí.|t=Cần Perfect Chroma Catalyst.
2|B|Lumina|Dùng một điểm Lumina.|t=Dùng vật phẩm Colour of Lumina.
2|B|Expeditioner|Đạt cấp 33.
3|B|Trailbreaker|Đạt cấp 66.
3|B|Survivor|Đạt cấp 99.|t=Cày ở Gestral Merchant.
2|B|Overcharge|Phá giáp địch bằng Overcharge nạp đầy.|t=Dễ nhất với Mime ở Prologue.
2|B|Perfect Flow|Lune dùng Stain 4 lượt liên tiếp.
2|B|Synergy|Maelle dùng Percée lên địch bị Mark ở thế Virtuose.
2|B|Maximisation|Sciel dùng 20 Foretell một lần ở thế Twilight.
2|B|Perfection|Verso đạt hạng S.|t=Dùng Perfect Break dễ nhất.
2|B|Wheel Control|Monoco dùng kỹ năng nâng cấp 4 lượt liên tiếp.
3|B|Carreau Parfait|Hạ Chromatic Pétank.|t=Boss thế giới tùy chọn.
3|S|Feet Collection|Có mọi kỹ năng của Monoco.
2|B|Expedition 33|Mở mọi nhân vật chơi được.|h
2|B|Chroma Proficiency|Dùng Gradient Attack cấp 3.
1|B|Connoisseur|Tìm đủ 33 đĩa nhạc.|c=33~m=Đĩa của Mime ở Prologue và đĩa ở trại Act 2.;;Theo danh sách đĩa nhạc từ đầu game.
2|B|Paint Cage|Phá một Paint Cage.|t=Cái đầu tiên ở Flying Waters.
1|B|Time to Spill Some Ink|Phá giáp (break) một địch.
2|B|Professional|Hạ một boss mà không mất máu.|m=Nên để dành một boss Chromatic dễ.;;Thử với boss Chromatic tùy chọn.
2|B|Curious|Xem một cảnh tùy chọn ở trại.|t=Chọn "Check up on the others" bên đống lửa.
2|B|Legend|Mở khóa Esquie.|h
1|B|A Peculiar Encounter|Hạ con Mime ở Prologue.|m=Mime chỉ có ở Prologue.;;Tìm và hạ nó trước khi rời Lumière.
""", ["https://www.powerpyx.com/clair-obscur-expedition-33-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Clair Obscur", "Expedition 33"], expect=(1, 2, 5, 48))

# ------------------------------------------------------------------ Death Stranding 2
build("death_stranding_2", "Death Stranding 2: On the Beach", "2025-06-26", P(
    3, 85, 1, True, False,
    "Dễ nhưng dài (70–100 giờ), không có trophy bỏ lỡ, không cần NG+. 2–3 trophy cần kết nối mạng (không cần PS Plus).",
    ["Seasoned Porter (30 hạng S) cần độ khó Casual trở lên."]), [
    S(1, "Cốt truyện", "Đi hết 16 episode, kết nối các cơ sở phụ trên đường."),
    S(2, "Kết nối", "Sau cốt truyện: kết nối đủ 42 cơ sở và nâng tất cả lên cấp 5."),
    S(3, "Dọn dẹp", "Công trình, suối nước nóng, đường/monorail, 30 hạng S và các trophy lẻ."),
], """
3|P|Homo Liberans: The Savior of Humanity|Mở khóa tất cả trophy còn lại.
1|B|Lou? Can you hear me? Can you see me?|Hoàn thành Episode 1.|h
1|B|Time to Start a New Journey|Hoàn thành Episode 2.|h
1|B|Help us Bring Australia into the Network|Hoàn thành Episode 3.|h
1|B|We'll Show the World the Hope in Your Rain|Hoàn thành Episode 4.|h
1|B|Did He Say Nirvana?|Hoàn thành Episode 5.|h
1|B|To Our Little Family|Hoàn thành Episode 6.|h
1|B|Sam the Man—In the Dark About Everything|Hoàn thành Episode 7.|h
1|B|His Name is Neil. Neil Vana|Hoàn thành Episode 8.|h
1|B|I Don't Break That Easily|Hoàn thành Episode 9.|h
1|B|You Will Never, Ever Be Alone|Hoàn thành Episode 10.|h
1|B|Keep Lou Safe…|Hoàn thành Episode 11.|h
1|B|To Help You Find the Strength to Carry On|Hoàn thành Episode 12.|h
1|B|To Forsake Our Flesh and Our Freedom|Hoàn thành Episode 13.|h
1|B|We Have to Get Tomorrow Back|Hoàn thành Episode 14.|h
1|B|I'll Always Be With You|Hoàn thành Episode 15.|h
1|S|Death Can't Tear Us Apart|Hoàn thành Episode 16.|h
1|B|Standard Porter|Hoàn thành một đơn hàng thường.
3|G|Seasoned Porter|30 hạng S ở đơn hàng thường (10 mỗi loại: giao hàng, thu hồi, tiêu diệt/phá hủy).|c=30~t=Độ khó Casual trở lên. Trophy khó nhất.~tag=grind
1|B|Helping People to Connect|Hoàn thành một yêu cầu hỗ trợ.
1|B|Promising Signs|Đặt một biển yêu cầu hỗ trợ online.|tag=online
1|B|My First Structure|Xây một công trình bất kỳ.
3|B|Master Builder|Xây đủ 18 loại công trình.|c=18~t=Cầu và Safe House phải hoàn thành bằng vật liệu của chính mình.
1|B|Starting Point|Kết nối một cơ sở bằng Q-pid.|h
2|S|Keep on Connecting|Kết nối đủ 42 cơ sở bằng Q-pid.|c=42
2|G|Connecting Hearts and Minds|Đạt cấp 5 với cả 42 cơ sở.|c=42~tag=grind
1|B|Self-Improvement|Kích hoạt một nâng cấp APAS.
1|B|It's Like That|Gửi một lượt like.
3|B|A Life Well Liked|Nhận 2.400 like từ đơn hàng.|c=2400
3|B|A Porter at Peak Popularity|Nhận 50.000 like từ đơn hàng.|c=50000
1|B|My First Training Session|Hoàn thành một bài huấn luyện VR.
1|B|A First Glimpse of the SSS|Mở SSS và đọc một bài đăng.
1|B|Making It Your Own|Đặt ảnh Photo Mode làm tranh tường phòng riêng.
3|B|Creature Comforter|Đưa một con thú hoang tới Animal Shelter.
3|B|Rare Specimen Rescuer|Đưa một con thú bạch tạng tới Animal Shelter.
3|B|Road Restorer|Khôi phục một đoạn đường.
3|B|Dig, Dig, Dig!|Khôi phục 3 mỏ.|c=3
3|B|Rail Restorer|Khôi phục hoàn toàn một tuyến monorail.
2|B|Emergency Worker|Hoàn thành một yêu cầu hỗ trợ khẩn cấp.
3|B|Spring into Life|Đào một suối nước nóng.
3|B|Written in the Stars|Ngắm sao từ suối nước nóng.
2|B|Porters Make the World Go Round|Trao đổi với một porter NPC.
2|B|A Private Show!|Xem Dollman biểu diễn trong phòng riêng.
3|B|So YOU'RE the Pizza Chef!|Khám phá sự thật về Pizza Chef.
2|S|Showdown at the Tar Lake|Hạ Lord of the Tar Lake.
3|B|The Headless Riders Unmasked|Giải bí ẩn những kỵ sĩ không đầu.
2|S|Savior of Terminal Fort Knot|Ngăn vụ voidout ở Terminal Fort Knot.
2|S|The Scars Left by the Giants|Tới miệng hố F3.
3|B|The Real Story of the Ghost Hunter|Giao hàng cho Ghost Hunter khi bật Q-pid của Drawbridge.
2|B|BT's Best Friend|Bắt một BT lớn bằng EX Capture Grenade.
2|B|Conqueror of the Golden CC|Hạ một chiral creature vàng.
3|S|A Premier Porter|Đạt cấp porter 40 ở mọi mục đánh giá.|c=40~tag=online,grind
3|B|Compulsive Cargo Carrier|Giao tổng 500 kiện hàng.|c=500
3|B|Heavy Lifter|Giao tổng 2 tấn hàng.|c=2000
3|B|Long-Distance Lugger|Đi tổng 80 km.|c=80
""", ["https://www.powerpyx.com/death-stranding-2-on-the-beach-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Death Stranding 2", "DS2"], expect=(1, 2, 6, 46))

# ------------------------------------------------------------------ Baldur's Gate 3
build("baldurs_gate_3", "Baldur's Gate 3", "2023-09-06", P(
    7, 150, 2, False, True,
    "Khó và rất dài (khoảng 150 giờ, ±50). Tối thiểu 2 lần chơi: một lần Tactician và một lần Dark Urge (có thể gộp), cộng save dự phòng cho các kết thúc.",
    ["Nhiều trophy \"trong một lần chơi\" (Bookworm, Roleplayer, Jack-of-all-Trades...): đọc kỹ điều kiện.",
     "Jack-of-all-Trades: không dùng Withers để đổi lớp nhân vật trong lần chơi đó.",
     "Các kết thúc loại trừ nhau: tạo save tay trước trận cuối."]), [
    S(1, "Lần 1: khám phá", "Chơi bình thường, làm nhiệm vụ đồng đội, gom trophy trong từng Act."),
    S(2, "Lần 2: Dark Urge / Tactician", "Dark Urge trên Tactician: trophy của Bhaal và Critical Hit."),
    S(3, "Các kết thúc", "Dùng save trước trận Netherbrain để lấy đủ 4 kết thúc."),
], """
3|P|Pride of Baldur's Gate|Mở khóa tất cả trophy còn lại.
1|B|A Grym Fate|Hạ Adamantine Golem mà không dùng Forge Hammer.
1|B|Action Surge|Đánh 5 đòn trong một lượt.
1|B|Bedrolls and Breakfast|Nghỉ dài đủ 4 lần trong một lần chơi.
1|B|Bookworm|Đọc 100 cuốn sách khác nhau trong một lần chơi.|c=100
1|B|Bottoms Up|Nghỉ dài chỉ bằng rượu.
1|B|Busker|Kiếm 100 vàng nhờ chơi nhạc trong một lần chơi.|c=100
1|B|Crash Landing|Ở Wyrmway, hạ con rồng khi nó đang bay.
1|B|Descent From Avernus|Chiếm tàu Nautiloid và thoát khỏi Địa ngục.|h
1|B|Devil's in the Details|Hạ Commander Zhalk trên Nautiloid.
1|B|Dig for Victory|Đào 5 rương chôn trong một lần chơi.|c=5
1|B|Escapologist|Vượt ngục sau khi bị bắt.
2|B|Embrace Your Urge|Trở thành vũ khí tối thượng của Bhaal.|h~t=Chỉ có khi chơi Dark Urge.
1|B|Expand Your Mind|Dùng một con ký sinh và mở Illithid Power mới.
1|B|Fancy Footwork|Hạ Gortash ở Wyrm's Rock mà không kích hoạt bẫy.
1|B|Fetch Quest|Chơi ném bắt với Scratch.
1|B|First Blood|Hạ Orin khi tín đồ của cô đang tụng nghi lễ.
1|B|Fists of Fury|Hạ một nhân vật bằng đòn tay không.
1|B|Forged in Blood and Fire|Chế tạo một món ở Adamantine Forge.
1|B|Homebrewer|Tạo 3 loại dung dịch giả kim khác nhau trong một lần chơi.|c=3
1|B|Hot Date|Hẹn hò với Karlach.|h
1|B|Interfectorem Draconis|Hạ Red Dragon ở Upper City.
1|B|Jack-of-all-Trades|Đa lớp vào mọi lớp nhân vật trong một lần chơi, không nhờ Withers đổi.|c=12
1|B|Just a Nibble|Để Astarion cắn bạn.
1|B|Kill Two Birds with One Gnome|Dùng một địch làm vũ khí đánh địch khác.
1|B|Leave No One Behind|Cứu mọi người tị nạn tiefling có thể trong một lần chơi.|m=Act 1.;;Bảo vệ Emerald Grove và cứu các tiefling bị bắt.
1|B|Loophole|Phá giao ước của Wyll với Mizora.|h
1|B|Mind Blown|Hẹn hò với Emperor.|h
2|B|Murder in Baldur's Gate|Trở thành Unholy Assassin của Bhaal.|h~t=Chỉ có khi chơi Dark Urge.
1|B|No Free Lunches|Hạ Apostle of Myrkul trước khi nó ăn Necromite nào.
1|B|No Penny Required|Đọc suy nghĩ người khác bằng Detect Thoughts.
1|B|Non-invasive Procedure|Hạ Surgeon trước khi hắn mổ bạn trong trận.
1|B|Outsourcing|Thuê một lính đánh thuê (hireling).
1|B|Penny Pincher|Hạ Toll Collector trước khi cô dùng vàng chống lại bạn.
1|B|Pest Control|Hạ Spider Matriarch trước khi trứng nở.
1|B|Punch Drunk|Hạ 20 đối thủ khi một nhân vật trong nhóm đang say, trong một lần chơi.|c=20
1|B|Repairing the Weave|Ổn định quả cầu Netherese của Gale.|h
1|B|Roleplayer|Hoàn thành 10 mục tiêu xuất thân (background) trong một lần chơi.|c=10
1|B|Rude, Crude, and full of Attitude|Tìm và triệu hồi quasit Shovel.
1|B|She Cannot be Caged!|Cứu Sazza ở Emerald Grove, Goblin Camp và Moonrise Towers trong một lần chơi.|m=Cả 3 lần cứu phải trong cùng lần chơi.;;Thả Sazza ở Grove và cứu cô ở các lần sau.
1|B|Shove Off|Hạ một kẻ bằng sát thương rơi, dùng đòn đẩy.
1|B|Taking Blood|Lấy trộm Blood of Lathander.
1|B|The Lich-Queen's Wrath|Liên minh với Voss chống lại God-Queen của Githyanki.|h
1|B|The Plot Thickens|Hoàn thành Act 1.|h
1|B|The City Awaits|Hoàn thành Act 2.|h
1|B|To Bloom in Darkest Night|Tặng Shadowheart một bông night orchid.|h
1|B|Under Lock and Key|Giải cứu mọi tù nhân dưới Moonrise Towers trong một lần chơi.
1|B|You Have Two Hands for a Reason|Vuốt ve Scratch và gấu Owlbear con cùng lúc.
3|S|Absolute Power Corrupts|Kiểm soát Netherbrain và bẻ cong thế giới theo ý mình.|h
3|S|Ceremorphosis|Biến thành mind flayer để hạ Netherbrain.|h
3|S|Hero of the Forgotten Realms|Hạ Netherbrain và tiêu diệt ấu trùng Absolute.|h
3|S|Sins of the Father|Kiểm soát Netherbrain cho Bhaal và phá hủy thế giới.|h~t=Chỉ có khi chơi Dark Urge.
1|G|All's Well That Ends Well|Phá đảo Baldur's Gate 3.|h
2|G|Critical Hit|Phá đảo ở độ khó Tactician.|tag=difficulty
""", ["https://dotesports.com/baldurs-gate/news/baldurs-gate-3-trophy-guide-all-trophies-for-bg3-on-ps5"],
    platforms=("PS5",), aliases=["BG3", "Baldur's Gate III"], expect=(1, 2, 4, 47))

# ------------------------------------------------------------------ Hogwarts Legacy
build("hogwarts_legacy", "Hogwarts Legacy", "2023-02-10", P(
    3, 70, 4, False, False,
    "Dễ, 60–80 giờ. Một lần chơi 100% cộng 3 lần chơi ngắn (khoảng 2 giờ mỗi lần) để lấy trophy Map Chamber của 3 nhà còn lại.",
    ["4 trophy Map Chamber (mỗi nhà một cái) chỉ lấy được bằng cách chơi lại và chọn nhà khác ở lễ phân loại.",
     "Collector's Edition và The Good Samaritan có báo lỗi hiếm gặp; nên giữ nhiều save."]), [
    S(1, "Cốt truyện", "Phá đảo, dùng Ancient Magic lên mọi loại địch mới gặp."),
    S(2, "100%", "Mở đủ phép, Alohomora cấp 3 (tượng Demiguise), mọi nhiệm vụ phụ, bộ sưu tập, thử thách."),
    S(3, "Map Chamber ×3", "Chơi lại phần mở đầu với 3 nhà còn lại tới Map Chamber (dùng save cloud ở lễ phân loại)."),
], """
3|P|Trophy Triumph|Mở khóa tất cả trophy còn lại.
1|B|The Sort Who Makes an Entrance|Xong phần mở đầu và lễ phân loại nhà.|h
3|B|The Toast of the Town|Tới Map Chamber khi ở nhà Slytherin.|h~m=Theo nhà đã chọn.;;Chơi lại và chọn Slytherin.
3|B|The Auror's Apprentice|Tới Map Chamber khi ở nhà Hufflepuff.|h~m=Theo nhà đã chọn.;;Chơi lại và chọn Hufflepuff.
3|B|The Gryffindor in the Graveyard|Tới Map Chamber khi ở nhà Gryffindor.|h~m=Theo nhà đã chọn.;;Chơi lại và chọn Gryffindor.
3|B|The Wise Owl|Tới Map Chamber khi ở nhà Ravenclaw.|h~m=Theo nhà đã chọn.;;Chơi lại và chọn Ravenclaw.
1|B|First Class Student|Dự tiết học đầu tiên.
1|B|Troll with the Punches|Sống sót sau vụ troll tấn công Hogsmeade.|h
1|B|That's a Keeper|Gặp Charles Rookwood trong Map Chamber.|h
2|S|Rising From the Ashes|Giải cứu phượng hoàng.|t=Chuỗi 3 nhiệm vụ phụ của Deek.
1|B|Grappling with a Graphorn|Thuần phục Lord of the Shore.|h
1|B|The One Who Mastered Memories|Xem mọi ký ức Pensieve.|h
1|B|The Hallowed Hero|Cầm một Bảo bối Tử thần.|h
1|S|The Hero of Hogwarts|Hạ Ranrok.|h
2|G|The Seeker of Knowledge|Giành Cúp Nhà.|t=Sau cốt truyện, cần cấp 34. Thiếu cấp thì cày Battle Arena.
2|B|The Avenging Gazelle|Hoàn thành chuỗi thân thiết với Natty (7 nhiệm vụ).
1|B|The Defender of Dragons|Cứu một con rồng.|h
2|B|Beast Friends|Hoàn thành chuỗi thân thiết với Poppy (8 nhiệm vụ).
2|B|A Sallow Grave|Hoàn thành chuỗi thân thiết với Sebastian (9 nhiệm vụ).
2|S|Flight the Good Flight|Thắng cả 3 cuộc đua chổi với thời gian của Imelda.|c=3~t=Mua chổi giá 600.
2|S|The Good Samaritan|Hoàn thành mọi nhiệm vụ phụ.|g=Hiếm khi nhiệm vụ phụ bị lỗi; giữ nhiều save.
2|B|Challenge Accepted|Hoàn thành mọi bậc của một thử thách.
2|S|Collector's Edition|Hoàn thành mọi bộ sưu tập.|g=Có báo lỗi bộ đếm; giữ nhiều save.~tag=grind
1|B|A Keen Sense of Spell|Dùng Ancient Magic lần đầu.
1|B|Loom for Improvement|Nâng cấp một món trang bị.
2|B|The Root of the Problem|Làm choáng 10 loại địch khác nhau bằng Mandrake.|c=10~t=Trồng Mandrake ở bàn trồng cây.
2|S|The Nature of the Beast|Nhân giống mọi loại thú.
2|S|Going Through the Potions|Pha mọi loại thuốc.
2|S|Put Down Roots|Trồng mọi loại cây.
2|S|Third Time's a Charm|Nâng một món trang bị 3 lần ở Enchanted Loom.|c=3~t=Cần nguyên liệu từ thú huyền thoại.
1|B|A Talent for Spending|Tiêu 5 điểm tài năng.|c=5
2|S|Savvy Spender|Tiêu hết điểm tài năng.|c=36~t=Cần cấp 40.
2|B|Room with a View|Lên phòng làm việc tầng trên của Hiệu trưởng.|t=Cần Alohomora cấp 3.
2|B|Spilled Milk|Dùng Flipendo hất bò 10 lần.|c=10~t=Mở Flipendo qua bài tập 2 của Giáo sư Garlick.
2|B|Floo Around the World|Mở mọi Floo Flame.|g=Có báo lỗi hiếm gặp.
2|B|Followed the Butterflies|Theo đàn bướm tới rương báu.|t=Dùng Revelio để thấy rương.
2|S|Rise to the Challenges|Hạ địch ở mọi Battle Arena.
2|S|Merlin's Beard!|Hoàn thành mọi Merlin Trial.|c=95~tag=grind
2|B|The Intrepid Explorer|Khám phá mọi hầm cairn.|c=5
1|B|Coasting Along|Tới Poidsear Coast.|h
2|B|Demiguise Dread|Tìm mọi tượng Demiguise.|c=33
2|S|The Ends Petrify the Means|Hạ 50 địch bằng Petrificus Totalus khi đang tàng hình.|c=50
2|B|Raising Expectations|Đạt combo 100.|c=100~t=Dễ ở Battle Arena.
2|S|Finishing Touches|Dùng Ancient Magic lên mọi loại địch.|t=34 trong 69 loại là đủ tính.
2|S|The Spell Master|Học mọi phép.|t=Không cần Lời nguyền Không thể tha thứ.
2|G|A Forte for Achievement|Đạt cấp 40.
""", ["https://www.powerpyx.com/hogwarts-legacy-trophy-guide-roadmap/",
      "https://www.gamerguides.com/hogwarts-legacy/guide/trophy-guide/trophy-list"],
    platforms=("PS4", "PS5"), aliases=["Hogwarts Legacy Deluxe Edition"], expect=(1, 2, 15, 28))

# ------------------------------------------------------------------ Ratchet & Clank: Rift Apart
build("ratchet_clank_rift_apart", "Ratchet & Clank: Rift Apart", "2021-06-11", P(
    2, 10, 1, False, False,
    "Rất dễ, khoảng 10 giờ. Một lần chơi + Challenge Mode (NG+) để mua 2 vũ khí cuối. Chỉ 1 trophy có thể bỏ lỡ.",
    ["Extinction Event: hạ 5 Grunthor ở lần đầu ghé Sargasso (chúng hồi sinh trong đầm lầy)."]), [
    S(1, "Cốt truyện", "Phá đảo ở độ khó bất kỳ, lấy Extinction Event."),
    S(2, "Dọn dẹp", "Sau credits chọn \"Resume\" để nhặt sưu tầm và làm trophy lẻ."),
    S(3, "Challenge Mode", "Mua Bouncer và Pixelizer để có đủ 20 vũ khí."),
], """
3|P|Masters of the Multiverse|Mở khóa tất cả trophy còn lại.
1|B|Rift Apart: Get Separated in Nefarious City|Bị chia cắt ở thành phố Nefarious.|h
1|B|Hide 'N Seekerpede|Hạ Seekerpede.|h
1|B|Victory!|Hoàn thành một thử thách Battleplex.
2|S|Can't Stop Me|Hoàn thành một thử thách Battleplex hạng Gold.|t=Mở sau cốt truyện; độ khó thấp nhất vẫn được.
1|B|Hey Lombax DJ|Bật 3 bài ở máy hát của Zurkie.|t=Bấm Tam giác khi đứng gần, không phải nhảy.
1|B|This Crystal Is My Things|Lấy Phase Quartz.|h
1|B|Don't You Walk Away From Me|Tới Archives.|h
1|B|It's Loose!|Thả Juice tự do.|h
1|B|Emotional Support Robot|Gặp Fixer.|h
1|B|Rated Aaarrr!|Cho Bubbles ăn.|h
1|B|Return to Sender|Đánh chìm Mothership.|h
1|B|No Bones About It|Lấy Dimensional Map.|h
1|B|I'm the Warden Now|Đột nhập và thoát khỏi nhà tù.|h
1|G|2 Fuzz 2 Nefarious|Hạ Doctor và Emperor Nefarious.|h~g=Có báo hiếm khi không mở; tải lại save.
2|B|More Than Lint|Vào một Pocket Dimension ẩn.|t=Cổng tím.
2|B|Sartorial Steel|Có một món giáp.
2|S|Does This Make My Tail Look Big?|Trang bị đủ giáp đầu, thân và chân.
2|B|Shiny!|Nhặt một Gold Bolt.
2|S|Nooks and Crannies|Nhặt 5 Gold Bolt.|c=5
1|B|Quantum Mechanic|Sửa một Dimensional Anomaly.|t=Dùng Skip Puzzle cũng được.
2|S|They Blow Up So Fast|Lên vũ khí cấp 5.|t=Dùng Blast Pistol.
2|S|There's Even a Cupholder|Nâng tối đa một vũ khí.|t=Blast Pistol cần 31 Raritanium.
1|S|Full Rack|Lấp đầy vòng vũ khí.|t=Tự có khi đủ 8 vũ khí.
3|G|Fully Stacked|Có đủ 20 vũ khí.|c=20~t=Cần RYNO và vũ khí bán trong Challenge Mode.
2|B|Glitch, Uh, Finds a Way|Hoàn thành cả 5 thử thách Glitch.|c=5
2|B|Shifty Character|Nhặt 29/30 Blizon Crystal.|c=29~t=Từ bản vá 1.001.002 chỉ cần 29 viên.
2|B|BOING!|Nhảy trên 3 loại bóng bay.|t=Bóng Clank/Qwark trong pocket dimension ở Corson V.
2|B|Max Relax|Tìm các robot ngâm suối nước nóng.|t=Savali, gần Zurkon.
2|B|Lombax and Chill|Bật TV trong căn cứ của Rivet.|t=Sau Seekerpede, ở Sargasso.
2|B|Alert the Sponsors|5 cú nhảy kép biểu diễn trên đường ray.|c=5
2|B|Icebreaker|Đánh cận chiến 5 địch đang đóng băng.|c=5~t=Mua Cold Snap.
2|B|No Need for Multiball|Hạ 2 địch bằng một phát Ricochet.
2|B|Return Policy|Hạ 10 địch bằng đạn Void Reactor bật lại.|c=10
2|B|Hole Puncher|20 cú headshot bằng Headhunter.|c=20
2|B|Life of the Party|Thả 50 Mr. Fungi.|c=50~t=Bắn hết đạn cả khi không có địch.
2|B|Extreme Gardening|Hạ 30 địch đã bị Topiary.|c=30
2|B|It's So Fluffy!|Tìm một CraiggerBear.
2|G|UnBEARably Awesome|Tìm đủ 9 CraiggerBear.|c=9~t=Mỗi hành tinh một con.
1|B|Extinction Event|Hạ 5 Grunthor.|c=5~m=Lần đầu ghé Sargasso.;;Farm Grunthor hồi sinh trong đầm lầy.
2|B|Just Stay Down|Làm văng 30 đầu Trooper.|c=30
1|B|Must Go Faster|Nhảy biểu diễn ở tốc độ Hoverboot tối đa.|h
2|B|Planning Some Destruction|Nhặt một Spybot.
2|S|Aim to Misbehave|Có RYNO.|t=Cần đủ 10 Spybot.
2|B|Feeding Friendsy|Gom Zurpstone cho Trudi.|t=Nhiệm vụ phụ ở Sargasso.
2|B|Sweet, Sweet Victory|Bảo vệ máy làm mật của Chef Tulio.|t=Nhiệm vụ phụ ở Blizar Prime.
2|B|Might've Broken Something|Nhặt 3 Lorb và nhận nhiệm vụ phụ.|t=Nhiệm vụ phụ ở Savali.
""", ["https://www.powerpyx.com/ratchet-clank-rift-apart-trophy-guide-roadmap/"],
    platforms=("PS5",), aliases=["Ratchet and Clank Rift Apart", "Rift Apart"], expect=(1, 3, 7, 36))

# ------------------------------------------------------------------ Days Gone
build("days_gone", "Days Gone", "2019-04-26", P(
    3, 70, 1, False, False,
    "Dễ, 60–80 giờ, một lần chơi, độ khó không ảnh hưởng. Không có trophy bỏ lỡ: sau cốt truyện vẫn đi tự do được.",
    ["Hai điểm không quay lại tạm thời khóa một số vùng tới khi phá đảo; mở lại khi đi tự do.",
     "Burnout Apocalypse là trophy khó nhất (nitro và drift cùng lúc 5 giây)."]), [
    S(1, "Cốt truyện", "Phá đảo, lục xác người, làm việc ở các trại và hoạt động phụ."),
    S(2, "Sau cốt truyện", "Diệt Horde để đạt tin cậy cấp 3 ở 3 trại và mở đủ 45 kỹ năng."),
    S(3, "Dọn dẹp", "Sưu tầm tới 75% và các trophy lẻ (Burnout Apocalypse...)."),
], """
3|P|One Percenter|Mở khóa tất cả trophy còn lại.
1|B|Just a Flesh Wound|Thoát khỏi Crazy Willie's.|h
1|B|Special Delivery|Giao một gói hàng cho Tucker hoặc Copeland.|h
1|B|The Ends and the Means|Tìm hiểu chuyện gì xảy ra với Nero.|h
1|B|Lost and Found|Lái xe xuống phía nam cùng Boozer.|h
1|B|Brothers in Arm|Kiểm tra tình hình Boozer.|h
1|B|Take Back Your Name|Trả ơn.|h
1|B|Riding NOMAD|Đi một mình.|h
1|B|Hold on Tight|Gặp lại người quen.|h
1|B|It's Getting Cold Outside|Nối lại điều đã mất.|h
1|S|Morior Invictus|Lấy lại thứ thuộc về mình.|h
1|B|I've Been Waiting for This|Trả thù.|h
1|G|Days Done|Phá đảo cốt truyện.|h
1|S|Ambush Camp Hunter|Hoàn thành chuỗi Ambush Camp.
1|S|Infestation Exterminator|Hoàn thành chuỗi Infestation (đốt mọi tổ).|g=Có báo lỗi hiếm gặp.
1|S|Marauder Camp Hunter|Hoàn thành chuỗi Marauder Camp.|t=Trại hiện khi lại gần.
1|S|World's End|Hoàn thành chuỗi World's End (mọi Nero Checkpoint).
1|S|One Down|Hạ Horde đầu tiên.|h
2|B|Farewell Drift|Drift vòng tròn bằng xe máy tổng 10 phút.|t=Ở trạm xăng O'Leary Mountain.
1|S|This is a Knife|Hạ Breaker, Reacher hoặc Rager bằng dao.|t=Đòn cuối bằng Boot Knife.
2|B|Ghost of Farewell|100 lần hạ lén.|c=100
2|B|Old Reliable|Hạ 200 địch bằng vũ khí tự chế.|c=200
2|S|Variety is the Spice of Life|Hạ địch bằng cả 5 loại tên nỏ.|c=5~t=Tên lửa và tên nổ cần Ambush Camp.
1|S|Farewell Original|Nâng xe mỗi mục Performance, Visual, Paint một lần.|t=Thợ ở trại Copeland.
1|B|First Time Buyer|Nâng cấp xe một lần.
3|B|Burnout Apocalypse|Vừa nitro vừa drift 5 giây.|t=Cần Nitrous cấp 2–3.
2|B|The Art of Bike Repair|Dùng tổng 100 Scrap sửa xe.|c=100
2|B|You've Got Red on You|Lục 541 món từ xác người.|c=541~t=Để trống túi; túi đầy sẽ không nhặt được.
2|B|Lend Me Your Ears|Thu 989 tai Freaker.|c=989~t=Bán tai vẫn tính.
1|B|Finders Keepers|Mở khóa món sưu tầm đầu tiên.
3|B|Wannabe Fortune Hunter|Trên 50% sưu tầm.|c=121
3|S|The Broken Roadshow|Trên 75% sưu tầm.|c=181
2|B|Surviving isn't Living|Cứu 10 người sống sót.|c=10
1|B|Better Living through Chemistry|Nâng Health/Stamina/Focus lần đầu.
2|S|Performance Enhanced|Nâng tối đa một trong Health/Stamina/Focus.|t=Dồn vào một chỉ số; tiêm NERO.
2|S|Best Friends Forever|Đạt tin cậy Allied với một trại.
2|G|Best Friends Forever (For Life)|Đạt tin cậy Allied với 3 trại.|c=3~t=Diệt Horde để có thêm tin cậy.
2|S|Make it Rain|Tiêu 20.000 credit ở một trại.|c=20000~t=Cộng dồn; trại Iron Mike dễ nhất.
2|S|Welcome to the Party, Pal|Dọn sạch Ambush Camp, Infestation, Nero Checkpoint trong một vùng.
1|B|Kitchen Courier|Bán thịt hoặc cây cho một trại.
1|B|Don't Stop Me Now|Mở kỹ năng đầu tiên.
2|B|I'm Out of Control|Mở 15 kỹ năng.|c=15
2|B|There's No Stopping Me|Mở 30 kỹ năng.|c=30
2|S|Mr. Fahrenheit|Mở đủ 45 kỹ năng.|c=45~t=Vài điểm cuối cần diệt Horde.
2|B|Go Kick Rocks|Đá đổ 12 cột đá Anarchist.|c=12
2|B|D.I.Y. Oregonian|Chế tạo 50 món.|c=50
""", ["https://www.powerpyx.com/days-gone-trophy-guide-roadmap/"],
    platforms=("PS4", "PS5"), aliases=["Days Gone Remastered"], expect=(1, 2, 15, 28))
