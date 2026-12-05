"""Checklist sưu tầm đợt D: Elden Ring (đồ huyền thoại)."""
from guidelib import CL

ER_ARMAMENTS = CL("legendary_armaments", "Vũ khí huyền thoại (9)", ["legendary_armaments"], """
Ruins Greatsword | Redmane Castle (Caelid): canh giữ bởi Misbegotten Warrior và Crucible Knight.
Eclipse Shotel | Castle Sol (Mountaintops): Church of the Eclipse.
Grafted Blade Greatsword | Castle Morne (Weeping Peninsula): Leonine Misbegotten đánh rơi.
Sword of Night and Flame | Caria Manor (Liurnia): giấu trong lâu đài.
Marais Executioner's Sword | The Shaded Castle (Altus): Elemer of the Briar đánh rơi.
Dark Moon Greatsword | Moonlight Altar: nhận khi xong chuỗi nhiệm vụ của Ranni.
Devourer's Scepter | Crumbling Farum Azula: hạ Recusant Bernahl.
Golden Order Greatsword | Cave of the Forlorn (Consecrated Snowfield): Misbegotten Crusader đánh rơi.
Bolt of Gransax | Leyndell: cắm trên ngọn giáo của Gransax.|m
""", note="Bolt of Gransax mất nếu đi qua Farum Azula (Leyndell biến thành Ashen Capital) mà chưa nhặt.", expect=9)

ER_ASHES = CL("legendary_ashes", "Tro linh hồn huyền thoại (6)", ["legendary_ashen_remains"], """
Lhutel the Headless | Tombsward Catacombs: Cemetery Shade đánh rơi.
Black Knife Tiche | Ringleader's Evergaol: hạ Alecto.
Redmane Knight Ogha | War-Dead Catacombs: Putrid Tree Spirit đánh rơi.
Mimic Tear | Night's Sacred Ground (Nokron): rương sau cửa tượng imp.
Ancient Dragon Knight Kristoff | Sainted Hero's Grave, phía tây Leyndell.
Cleanrot Knight Finlay | Elphael, Brace of the Haligtree: rương có hiệp sĩ canh.
""", expect=6)

ER_SPELLS = CL("legendary_spells", "Phép huyền thoại (7)", ["legendary_sorceries_and_incantations"], """
## Incantation
Flame of the Fell God | Hạ Adan, Thief of Fire.
Greyoll's Roar | Đổi 3 Dragon Heart ở Cathedral of Dragon Communion sau khi hạ Greyoll.
Elden Stars | Deeproot Depths: gần grace Great Waterfall Crest.
## Sorcery
Founding Rain of Stars | Heretical Rise: rương, đi qua cây cầu tàng hình.
Ranni's Dark Moon | Chelona's Rise: giải đố để vào tháp, rương trên đỉnh.
Comet Azur | Primeval Sorcerer Azur, vách đá đông bắc Hermit Village.
Stars of Ruin | Master Lusat ở Sellia Hideaway, sau Comet Azur và chuỗi nhiệm vụ Sellen.
""", expect=7)

ER_TALISMANS = CL("legendary_talismans", "Bùa huyền thoại (8)", ["legendary_talismans"], """
Radagon Icon | Raya Lucaria: rương tầng hai gần grace Debate Parlor.
Radagon's Soreseal | Fort Faroth: trên một xác chết.
Godfrey Icon | Golden Lineage Evergaol: hạ Godefroy the Grafted.
Moon of Nokstella | Nokstella: rương bên dưới ngai lớn.
Dragoncrest Greatshield Talisman | Rương gần grace Drainage Channel.
Marika's Soreseal | Elphael: bệ thờ trong phòng cần Stonesword Key.
Old Lord's Talisman | Crumbling Farum Azula: trong rương.
Erdtree's Favor +2 | Leyndell, Ashen Capital (cuối game): cây chết giữa các Ulcerated Tree Spirit.
""", expect=8)

ER_ALL = [ER_ARMAMENTS, ER_ASHES, ER_SPELLS, ER_TALISMANS]

# ------------------------------------------------------------------ Horizon Zero Dawn
HZD_TALLNECKS = CL("tallnecks", "Tallneck (6)", ["all_tallnecks_overridden"], """
Devil's Thirst | Tallneck đầu tiên; leo xong sẽ hiện vị trí các Tallneck khác.
Copper Deeps
Sun-Steps
Spearshafts
Rustwash
Frostfigures
""", note="Leo lên đầu Tallneck và override để mở bản đồ khu vực. Không bỏ lỡ được.", expect=6)

HZD_CAMPS = CL("bandit_camps", "Trại cướp (6)", ["cleared_all_the_bandit_camps"], """
Devil's Thirst Camp
Two Teeth
Hollow Fort
Gatelands Camp
Blackwing Snag
Shattered Kiln
""", note="Trại hiện bằng biểu tượng đầu lâu xanh khi lại gần hoặc sau khi leo Tallneck. Xong cả 6 sẽ mở nhiệm vụ phụ mới.", expect=6)

HZD_CAULDRONS = CL("cauldrons", "Cauldron (4)", ["all_cores_overridden"], """
Cauldron SIGMA | Override: Grazer, Lancehorn, Sawtooth, Scrapper.
Cauldron RHO | Sườn núi tây nam Daytower Gate; đu dây xuống hang.
Cauldron XI | Cướp Excavation Key từ lính gác để mở cửa.
Cauldron ZETA | Cấp đề nghị khoảng 20; có Thunderjaw.
""", note="Bên trong cauldron không có lửa trại để lưu, nên lưu ở lửa trại gần nhất trước khi vào.", expect=4)

HZD_HUNTING = CL("hunting_grounds", "Bãi săn (5)", ["all_suns_at_all_grounds", "blazing_suns_at_all_grounds"], """
Nora Hunting Grounds
Valleymeet Hunting Grounds
Spurflints Hunting Grounds
Greatrun Hunting Grounds
Sun Furrows Hunting Grounds
""", note="Mỗi bãi có 3 thử thách. Tích khi đã đạt Blazing Sun cả 3 thử thách của bãi đó.", expect=5)

HZD_ALL = [HZD_TALLNECKS, HZD_CAMPS, HZD_CAULDRONS, HZD_HUNTING]

# ------------------------------------------------------------------ Cyberpunk 2077
CP_TAROT = CL("tarot", "Tranh Tarot (20)", ["the_wandering_fool"], """
## Watson (8)
The Hanged Man | Thành bên một tháp nước.
The Emperor | Biển quảng cáo ven đường.
The Magician | Bức tường dưới đường cao tốc.
The Fool | Bên phải cửa ngoài căn hộ của V.
The Sun | Bức tường ven đường.
The World | Sân thượng trên tiệm của Misty, lên bằng thang máy.
The Chariot | Hẻm trong khu chợ.
The Empress | Tường gần cầu thang club Afterlife.
## Westbrook (4)
The Hierophant | Thành một đường hầm ngắn đầy rác.
The Lovers | Trong rạp chiếu phim ngoài trời, sau cánh cổng.
The Moon | Bức tường có graffiti con sói.
Temperance | North Oak Columbarium.
## City Center (1)
The Tower | Bức tranh trưng bày trong một tòa nhà.
## Heywood (2)
The High Priestess | Tầng trên cùng một khách sạn.
Death | Bên ngoài tòa nhà Embers.
## Santo Domingo (2)
Justice | Trong một khu có địch.
Strength | Thành bên một căn nhà nhỏ.
## Pacifica (1)
The Hermit | Thành bên nhà nguyện của Voodoo Boys.
## Badlands (2)
The Star | Thành bên một căn nhà nhỏ.
Wheel of Fortune | Đống rác ngoài Sunset Motel.
""", note="Mở từ Hồi 2 (nhiệm vụ Fool on the Hill của Misty). Bấm L1 để quét bức tranh. Hai lá Judgement và The Devil gắn với cốt truyện, không cần cho trophy.", expect=20)

# ------------------------------------------------------------------ God of War (2018)
GOW_VALKYRIES = CL("valkyries", "Valkyrie (9)", ["chooser_of_the_slain"], """
## Midgard (4)
Eir | Hidden Chamber of Odin: The Mountain.
Geirdriful | Hidden Chamber of Odin: Foothills.
Gunnr | Hidden Chamber of Odin: Thamur's Corpse.
Kara | Hidden Chamber of Odin: Witch's Basement.
## Cõi khác (4)
Olrun | Alfheim: Hidden Chamber of Odin ở Light Elf Shore.
Rota | Helheim: Hidden Chamber of Odin.
Gondul | Muspelheim: thử thách VI (vượt 5 thử thách trước).
Hildr | Niflheim: Cursed Mists, qua bẫy bên trái, đi xuống lối cụt.
## Nữ hoàng
Sigrun | Council of Valkyries: đặt đủ 8 mũ lên ngai sau khi hạ 8 Valkyrie.
""", note="Đánh Valkyrie là nội dung cuối game, nên trang bị đủ mạnh trước khi vào. Muspelheim và Niflheim cần gom đủ mảnh mật mã (cipher) ở Midgard.", expect=9)
