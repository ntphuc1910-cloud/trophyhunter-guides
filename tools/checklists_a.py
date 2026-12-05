"""Checklist sưu tầm đợt A: RE4 kho báu (Làng/Lâu đài/Đảo), Spider-Man (2018) ba lô."""
from guidelib import CL

TREASURE_NOTE = ("Mua bản đồ kho báu của từng khu ở thương nhân (Làng: Ch.2 ngoài nhà máy, Lâu đài: Ch.7 cổng lâu đài, "
                 "Đảo: Ch.13 trong hang đầu tiên). Phải gom đủ trong CÙNG một lần chơi; nghe thương nhân cảnh báo trước khi qua điểm không quay lại.")

RE4_VILLAGE = CL("treasure_village", "Kho báu Làng (39)", ["bandit"], """
## Quảng trường làng, tòa thị chính, nông trại
Elegant Bangle | Ch.5: đẩy Ashley lên ở hông tòa nhà.
Vintage Compass | Ngăn kéo khóa, cần Small Key.
Velvet Blue | Trên mái căn nhà có khẩu W-870.
Ruby | Trong vali ở một căn nhà nhỏ.
Velvet Blue | Thùng kim loại treo trên bàn ăn, bắn rơi.
Pearl Pendant | Thùng treo ở cối xay gió nhỏ (đừng rơi xuống giếng).
Antique Pipe | Mở khóa Wayshrine.
Flagon | Rương đỏ giữa cối xay gió lớn và nhà nông trại.
Ruby | Ngăn kéo tầng trệt nhà nông trại.
## Dinh trưởng làng, nhà máy bỏ hoang, thung lũng
Ruby | Ngăn kéo tầng trệt dinh trưởng làng.
Antique Camera | Ch.5: đẩy Ashley lên gác mái dinh.
Pearl Pendant | Bắn tấm ván dưới nắp giếng rồi bắn thùng treo.
Sapphire | Thùng treo bằng dây trên cây cao.
Sapphire | Rương đỏ trong nhà kho, cúi người chui dưới thùng.
Elegant Mask | Tủ ngăn kéo phòng bánh răng Ch.2, cần Small Key.
Sapphire | Lò lửa bên phải phòng chính nhà máy.
Ruby | Rương đỏ cạnh tay quay nâng cổng ra thung lũng.
## Nhà thờ, mỏ đá, trại cá, đền hang lớn
Yellow Diamond | Ngăn kéo khóa bên phải bàn thờ nhà thờ, cần Small Key.
Yellow Diamond | Ch.5: bắn thùng treo trong phòng nhốt Ashley.
Elegant Headdress | Rương đỏ trong lán sau nhà thờ.
Splendid Bangle | Mở khóa Wayshrine.
Alexandrite | Thùng treo cao trên cầu gỗ, lấy được khi có thuyền.
Yellow Diamond | El Gigante rơi ra sau trận boss.
Butterfly Lamp | Mở khóa Wayshrine.
Brass Pocket Watch | Ngăn kéo khóa ở bến dưới chỗ thương nhân.
Depraved Idol | Giải câu đố bệ đá.
Antique Pipe | Thùng kim loại treo trên mặt nước.
Velvet Blue | Thùng treo dưới mái cạnh cầu tầng một.
## Hồ và khu dân cư ven hồ
Alexandrite | Rương đỏ trên con thuyền giữa hồ.
Red9 | Rương xanh trên con thuyền giữa hồ.
Velvet Blue | Trên thùng phuy ở bờ đông của hồ.
Pearl Bangle | Mở khóa Wayshrine.
Gold Bar | Ngăn kéo khóa, Small Key lấy ở Forest Altar gần đó.
Red Gemstone Ring | Tầng hầm căn nhà ven hồ nơi tìm thấy Luis.
Ruby | Leo thang, thùng gần Small Cave Shrine.
## Trạm kiểm soát (Checkpoint)
Yellow Diamond | Tầng hai lối đi giữa Villa và Checkpoint.
Chalice of Atonement | Rương đỏ trong căn nhà nhỏ dọc hẻm núi.
Elegant Headdress | Mở khóa Wayshrine.
Emerald | Thùng treo trên cây cạnh chiếc xe hơi.|m
""", note=TREASURE_NOTE + " Làng chỉ chơi được ở Ch.1–6.", expect=39)

RE4_CASTLE = CL("treasure_castle", "Kho báu Lâu đài (41)", ["raider"], """
## Chương 7
Vintage Compass | Rương đỏ gần thương nhân đầu lâu đài, vào nhà từ phía sau.
Elegant Bangle | Sau khi hạ đối trọng đại bác, rương đỏ ở tàn tích cổng.
Elegant Perfume Bottle | Audience Chamber: đẩy Ashley qua tường, đi bên phải.
Ruby | Thùng treo trong khe sau cổng, bên trái vết nứt tường Audience Chamber.
Spinel | Phòng kho mở bằng Dungeon Key sau khi hạ Garrador.
Gold Bangle | Rương đỏ trên lối đi sau câu đố kiếm ở Treasury.
Golden Hourglass | Tầng hai Audience Chamber: đu đèn chùm rồi nhảy xuống lỗ.
## Chương 8
Mirror with Pearls & Rubies | Wine Cellar: rương đỏ ở tường sau, chỗ Zealot đỏ xuất hiện.
Extravagant Clock | Bindery: rương đỏ cạnh lò sưởi.
Brass Pocket Watch | Bindery: ngăn kéo khóa, cần Small Key.
Ornate Necklace | Castle Battlements: cuối hành lang đầu có cần gạt và cổng.
Emerald | Tháp tây Battlements: lên đỉnh tháp, rẽ phải leo xuống chỗ El Gigante.
Ruby | Xuống hai tầng bằng cần gạt, thùng treo trong phòng dưới cung thủ.
## Chương 9
Elegant Chessboard | Rương đỏ cuối mê cung hàng rào ở Courtyard.
Depraved Idol | Quay lại Wine Cellar cùng Ashley, đẩy cô qua tường mở cửa khóa.
Alexandrite | Grand Hall: thùng treo trên tay một bức tượng.
Yellow Diamond | Gallery: rương xanh dưới cầu, sau khi nâng cầu.
Butterfly Lamp | Grand Hall: mở bằng Square Lock Box.
Justitia Statue | Audience Chamber: mở bằng Square Lock Box.
Gold Bar | Audience Hall: ngăn kéo khóa, cần Small Key.
Elegant Perfume Bottle | Thư viện (chỉ Ashley, dùng Bunch of Keys).
Sapphire | Phòng máy chữ, rương (chỉ Ashley, dùng Bunch of Keys).
Emerald | Mausoleum (chỉ Ashley, dùng Bunch of Keys).
## Chương 10
CQBR Assault Rifle | Phía nam thư viện (vũ khí, có trên bản đồ).
Golden Lynx | Phòng máy chữ phía trên thư viện, Square Lock Box.
Ruby | Ballroom tầng trệt: thùng treo dưới đống đổ nát.
Ornate Beetle | Ballroom phía bắc: đi vòng mép bắc dưới giàn giáo tới rương đỏ.
Elegant Crown | Depths: cạnh lỗ đá văng để rời Depths.
Red Beryl | Đường thủy: thùng kim loại trong hốc tường hành lang cống.
Yellow Diamond | Phòng thí nghiệm ngầm: phòng bên hành lang Verdugo, cần Circuit Breaker và thang máy.
## Chương 11
Sapphire | Mines: thùng treo ở cầu thang đầu tiên bên phải.
Golden Hourglass | Hốc đá cạnh cầu gỗ sau đoạn thuốc nổ, rương đỏ.
Flagon | Stopover (sau xe goòng đầu): phòng trên cầu thang, ban công.
Gold Bar (L) | Đường hầm tổ côn trùng (Hive).
## Chương 12
Gold Chicken Egg | Phòng ngai vàng (Throne Room).
Ornate Beetle | Battlements: ngăn kéo khóa cùng tầng với đại bác, cần Small Key.
Gold Bar | Tháp đồng hồ tầng dưới cùng, bên trái chồng thùng.
Alexandrite | Tháp đồng hồ tầng trên: bắn thùng treo ở ngõ cụt gần tượng Salazar.
Mirror with Pearls & Rubies | Đỉnh tháp: ngõ cụt nhảy qua tường trái, rương đỏ sau Zealot.
Extravagant Clock | Đỉnh tháp, gần thang: rương đỏ ngay sau thang máy.
Yellow Diamond | Giàn giáo ngoài trời: thùng treo bên trái lối gỗ cót két.
""", note=TREASURE_NOTE + " Lâu đài chơi ở Ch.7–12.", expect=41)

RE4_ISLAND = CL("treasure_island", "Kho báu Đảo (24)", ["burglar"], """
## Bến cảng (Wharf)
Pearl Bangle | Qua tháp súng tự động đầu tiên ở bến chính.
Golden Lynx | Qua cổng và hang, bắn thùng đỏ để phá đống đá.
## Giám sát, tiện ích, phòng mổ, kho lạnh, phòng ấp, phòng giam
Elegant Crown | Tầng dưới trước Surveillance, chỗ lính cầm bazooka.
Velvet Blue | Vali nhỏ tầng dưới phòng Surveillance.
Velvet Blue | Vali trong nhà bếp.
Gold Ingot | Cửa đối diện, mở sau khi lấy Level 1 Keycard.
LE 5 | Kho lạnh (Freezer), giải câu đố khóa điện tử.
Red Beryl | Phòng mổ sau khi có điện lại, đập kính.
Biosensor Scope | Phòng sau của Incubation Lab.
Crystal Ore | Ch.14: phòng giam Ashley sau khi giải cứu.
## Kho hàng, Facility 2, xử lý rác thải
Alexandrite | Thùng treo cao thấy ngay khi vào Cargo Depot từ chỗ thương nhân.
Gold Bangle | Thùng rác tầng dưới cùng Cargo Depot.
Velvet Blue | Thùng treo ngoài phòng điều khiển Facility 2.
Emerald | Đường cống ngay sau Facility 2.
Ornate Necklace | Phòng điều khiển Waste Disposal, sau khi Ashley nâng cầu.
## Kho hổ phách và khu trại
Crystal Ore | Trên một chiếc thùng trong Amber Storeroom.
Gold Bar (L) | Rương đỏ trong lều ở Campsite.
## Pháo đài (Stronghold)
Red Beryl | Sau một căn nhà, lúc Mike bắt đầu hỗ trợ.
Velvet Blue | Treo phía trên cây cầu khi súng phòng không xuất hiện.|m
## Tàn tích vách đá và kho mẫu vật
Staff of Royalty | Vào tàn tích, leo thang xuống, rương xanh.
Splendid Bangle | Phòng sau của Specimen Storage.
## Thánh đường (Sanctuary)
Velvet Blue | Đầu Ch.16: bắn thùng treo trên mái nhà kho.
Iluminados Pendant | Bò qua đống đổ nát tới bàn thờ chính phía sau.
Gold Ingot | Ngoài phòng thương nhân, trước thang máy xuống boss cuối.|m
""", note=TREASURE_NOTE + " Đảo chơi ở Ch.13–16.", expect=24)

SM_BACKPACKS = CL("backpacks", "Ba lô (55)", ["backpacker", "lost_and_found"], """
## Chinatown (6)
#1 First Date Menu | Mục tiêu cuối của nhiệm vụ "Keeping the Peace" chỉ tới.
#2 Hospital Bill | Tường bệnh viện sát bờ sông, cạnh logo.
#3 Nightclub VIP Card | Trên chảo ăng-ten của tháp radio.
#12 Plushie | Tường hẻm gần hình graffiti, sát mặt đất.
#21 "Thank You" Drawing | Tường phía trên một nhà hàng Trung Hoa.
#27 Failed Prototype | Góc trên cùng một tòa nhà, phóng tơ lên.
## Greenwich (6)
#4 Selfie | Sân thượng, dưới tấm pin mặt trời.
#5 Pizza Delivery Hat | Sàn phía sau bức tường gạch thấp.
#6 Oscorp Visitor Pass | Tường một tòa chung cư.
#14 Classic Web Shooter | Trần bên dưới một kết cấu.
#25 Arm Webs | Tường trên sân thượng.
#26 Prom Flower | Trên sân thượng.
## Midtown (11)
#7 Yuri's Contact Info | Tường sân thượng cạnh graffiti Black Cat.
#8 Spider-Tracer | Trong hẻm, ở góc tòa nhà.
#9 Apartment Application | Tường sân thượng.
#16 College Thesis | Sân thượng, phía sau các bảng quảng cáo.
#17 Rhino Fragment | Kết cấu trên một sân thượng.
#18 Knuckle Duster | Tường tòa nhà cạnh mảng cây xanh.
#30 Shocker's Suit | Giữa mái vòm.
#31 High School T-Shirt | Mái nghiêng.
#40 Job Application | Khoảng trống hình cầu trên sân thượng.
#53 Ticket Stub | Dưới gầm cầu, trên trụ đỡ.
#54 Snow Globe | Trần đường hầm.
## Central Park (2)
#10 Wrestling Flyer | Trên mái sân khấu.
#41 Portable Game Device | Tường dưới đường hầm.
## Financial District (9)
#11 Self-Help Book | Tường sân thượng.
#13 ESU Badge | Tường rạp chiếu phim, phía trên logo.
#22 Electrician Gloves | Cạnh góc dưới bên phải một bảng quảng cáo.
#32 Science Trophy | Trần đường hầm.
#33 Dumpling Recipe | Đỉnh tháp chuông nhà thờ.
#34 Hygiene Kit | Tường trên sân thượng cao nhất.
#35 Locket | Cuối lối đi dạo ven bờ.
#36 Wheatcake Recipe | Tường cạnh một sân thượng.
#37 Graphic Calculator | Trên đỉnh cột đèn đường.
## Hell's Kitchen (7)
#15 Cracked Lens | Mái nhà thờ.
#19 Physics Book | Bức tường thấp trên sân thượng.
#20 Old Cellphone | Kết cấu đỡ trong đường hầm tàu điện.
#28 Spider-Menace Article | Trên cần cẩu công trình.
#29 Vulture Jammer | Cạnh một cầu thang lớn.
#44 The Lizard's Blood | Kết cấu nhìn ra bờ sông.
#45 Old Glasses | Tường tòa nhà ven bờ, trên lỗ thông gió.
## Upper East Side (3)
#38 Vial of Sand | Tường gần điểm cao nhất tòa nhà.
#39 Old Camera | Trên sân thượng.
#52 Magnet | Tường dưới đường hầm.
## Upper West Side (5)
#24 MJ Article | Dưới vòm cổng một tòa nhà.
#42 Good Luck Card | Tường sân thượng.
#46 Bottle of Spices | Mái một tòa nhà trong công viên.
#47 Stealth Fragment | Trên đèn chiếu sân bóng rổ và bóng đá.
#55 Keychain | Tường sân thượng.
## Harlem (6)
#23 Comic Book | Góc một tòa chung cư.
#43 Lawyers' Business Card | Cạnh thùng rác lớn.
#48 Spider Logo Sketches | Cạnh đầu cây cầu ra khỏi thành phố.
#49 Spidey Squad Pin | Dưới cầu thang thoát hiểm.
#50 Helmet Fragment | Cạnh thùng rác lớn.
#51 Spider-Signal | Đỉnh ống khói.
""", note="Kích hoạt tháp giám sát của từng quận thì ba lô hiện trên bản đồ; bấm R3 khi ở gần để quét. Không có ba lô nào bị bỏ lỡ.", expect=55)

SM_LANDMARKS = CL("landmarks", "Địa danh chụp ảnh (47)", ["sightseeing"], """
## Midtown (15)
Daily Bugle HQ
Chrysler Building
Empire State Building | Chụp trong một nhiệm vụ chính.
Grand Central Terminal
Madison Square Park
New York Library
Queensboro Bridge
Radio City Music Hall
Rand Corporation
Rockefeller Center
Saint Patrick's Cathedral
Times Square
United Nations
Wakandan Embassy
Symkarian Embassy
## Financial District (7)
Battery Park
Brooklyn Bridge | Đi lên cầu tới chỗ giao nhau, chụp cả hai tháp.
City Hall
Damage Control HQ
Municipal Building
Trinity Church
Wall Street
## Hell's Kitchen (6)
Alias Investigations
Clinton Mission Shelter | Từ tòa nhà đối diện, chụp cửa chính.
Fisk Tower
Fogwell's Gym
Josie's Bar
Madison Square Garden
## Greenwich (5)
FACT Channel Station HQ | Lên tòa cao nhất phía trước, chụp tòa nhà có logo.
Sanctum Sanctorum
The Flatiron Building | Đứng trên cột đèn gần chân tòa nhà, chụp mặt tiền.
Union Square Park
Washington Square Park
## Chinatown (4)
Confucius Plaza
Manhattan Bridge
Mott Street
Williamsburg Bridge
## Upper East Side (3)
Avengers Tower
The Raft
The Solomon R Guggenheim Museum | Đứng trên cột đèn ngoài phố, chụp tên bảo tàng.
## Upper West Side (3)
Lincoln Center | Khung hình gồm lối đi chính và các tòa nhà.
Morningside University Main Campus | Chụp tòa chính từ cạnh tòa nhà đối diện khuôn viên.
Natural History Museum | Đứng trên cột đèn dọc phố, chụp mặt tiền.
## Central Park (2)
Bethesda Fountain
Manhattan Museum of Contemporary Art
## Harlem (1)
The Bar With No Name | Từ dưới phố, chụp mặt tiền quán.
## Khác
ESU (Empire State University) | Xem vị trí trên bản đồ.
""", note="Mở camera bằng nhiệm vụ Landmarking. Địa danh có đánh dấu trên bản đồ; tới gần, mở camera và chỉnh tới khi khung chuyển xanh rồi chụp. Không bỏ lỡ được.", expect=47)

SM_RESEARCH = CL("research", "Trạm nghiên cứu Oscorp (17)", ["r_d"], """
## Harlem (3)
Ventilate the Problem | Bắn 15 lỗ thông gió trên các tòa được đánh dấu trong 45 giây, rồi vặn van.
Shaking Harlem | Cần kỹ năng Ground Strike: dùng nó giải tỏa 3 điểm áp suất cao.
Visibly Shaken | Tàng hình, áp sát và phá drone mà không bị phát hiện.
## Upper West Side (2)
Spider-Bot | Tìm con Spider-Bot bị lạc.
Lightning Rod | Mở sau khi xong mọi trạm khác: xoay ăng-ten nối các tháp tín hiệu.
## Upper East Side (1)
Dive and Dash | Lấy mẫu tảo và lặn sâu vài lần.
## Hell's Kitchen (2)
Vaccinate the Fish | Tìm và xử lý các thùng bị nhiễm ở bến tàu.
Snapping Up Smog | Đu qua 8 đám khói rồi chụp 2 xe gây ô nhiễm.
## Midtown (4)
Reboot Times Square | Đu qua các bảng quảng cáo, bắn tơ điện vào các điểm.
Pigeon Vaccine | Tiêm vắc-xin cho bồ câu ở cả 3 công viên.
Chemical Leak | Giải câu đố chặn rò rỉ hóa chất.
Data Chain | Giải câu đố căn chỉnh máy chủ ESU.
## Greenwich (1)
Hiding in the Crowd | Chặn rò rỉ nhiên liệu rồi bắt tên trộm.
## Chinatown (2)
Under Pressure | Bịt chỗ rò và dọn vật cản dòng nước.
Smog Alert | Đu qua 8 đám khói rồi chụp 3 xe.
## Financial District (2)
Bacteria Buddies | Tới ESU mà không đu tơ, rồi tìm hóa chất.
Cell Tower Frequency | Cần Electric Web (sau nhiệm vụ Wheels Within Wheels): reset các tháp gây nhiễu.
""", note="Mỗi trạm: truy cập bảng điều khiển rồi hoàn thành thử thách. Hạng thử thách không ảnh hưởng trophy.", expect=17)
