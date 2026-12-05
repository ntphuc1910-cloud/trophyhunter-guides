"""Checklist sưu tầm đợt B: Ghost of Tsushima."""
from guidelib import CL

GOT_SHRINES = CL("shinto", "Đền Thần đạo (16)", ["favor_of_the_kami"], """
## Izuhara (7)
Arrow Peak Shrine
Winding Mountain Shrine
Plum Blossom Shrine
Golden Summit Shrine
Stone Dragon Shrine
Spring Falls Shrine
Mending Rock Shrine
## Toyotama (6)
Marsh Rock Shrine
Scarlet Rock Shrine
Hazy Cliff Shrine
Lush Peak Shrine
Cloud Ridge Shrine
Turtle Rock Shrine | Cần móc leo (grappling hook).
## Kamiagata (3)
Frost Cliff Shrine
Crane Mountain Shrine
Snowlit Peak Shrine
""", note="Tìm cổng torii nhỏ dọc đường để lần ra đền. Một số đền cần móc leo (mở ở Hồi 2). Không bỏ lỡ được; đền trên đảo Iki (DLC) không tính.", expect=16)

GOT_LIGHTHOUSES = CL("lighthouses", "Hải đăng (8)", ["light_the_way"], """
## Cốt truyện (tự thắp)
Tsutsu | Tự thắp trong "The Tale of Ryuzo" (Hồi 1).
Akashima | Tự thắp trong "A New Horizon" (Hồi 2).
## Izuhara
Ariake
Komoda
## Toyotama
Kubara
## Kamiagata
Sago
Kin
Jogaku | Có người báo chỉ thắp được sau nhiệm vụ "Eternal Blue Sky"; nên lưu trước khi thắp.
""", note="Giải phóng vùng Mông Cổ chiếm đóng sẽ hiện dấu ? của hải đăng trên bản đồ. Leo lên đỉnh và châm lửa. Không bỏ lỡ được.", expect=8)

GOT_HOT_SPRINGS = CL("hot_springs", "Suối nước nóng (18)", ["body_mind_and_spirit"], """
## Izuhara (9)
Seaside Hot Spring
Quiet Basin Hot Spring
Rising Trees Hot Spring
Mountain View Hot Spring
Golden Leaf Hot Spring
Carved Mountain Hot Spring
Hiyoshi Springs Hot Spring | Nói chuyện với người phụ nữ cạnh biển hiệu bồn tắm.
Castle Lookout Hot Spring
Firefly Hill Hot Spring
## Toyotama (6)
Marsh Tide Hot Spring
Mossy Rest Hot Spring
Yoshinaka Hot Spring
Morning Glory Hot Spring
Bamboo Forest Hot Spring
Maple Shade Hot Spring
## Kamiagata (3)
Jito's Foothills Hot Spring
White Mist Hot Spring
Morimae Hot Spring
""", note="Một trong 4 phần của trophy Body, Mind, and Spirit. Đi theo chim vàng để tìm. Không bỏ lỡ được.", expect=18)

GOT_HAIKU = CL("haiku", "Haiku (19)", ["body_mind_and_spirit"], """
## Cốt truyện / nhiệm vụ phụ
Haiku Hồi 2 | Trong nhiệm vụ "Ghosts from the Past".
Haiku Hồi 3 | Trong nhiệm vụ "The Tale of Lord Shimura".
Haiku nhiệm vụ phụ | Trong Yuriko Tale "The Proud Do Not Endure".
## Izuhara (7)
Tsutsu Haiku
Azamo Haiku
Komatsu Haiku
Kashine Haiku
Ariake Haiku
Komoda Haiku
Hiyoshi Haiku
## Hiyoshi Springs
Hiyoshi Springs Haiku | NPC ở rìa bắc khu Hiyoshi Springs.
## Toyotama (5)
Akashima Haiku
Umugi Haiku
Otsuna Haiku
Kushi Haiku
Kubara Haiku
## Kamiagata (3)
Kin Haiku
Sago Haiku
Jogaku Haiku
""", note="Một trong 4 phần của trophy Body, Mind, and Spirit.", expect=19)

GOT_BAMBOO = CL("bamboo", "Chém tre (16)", ["body_mind_and_spirit"], """
## Izuhara (7)
Azamo
Tsutsu
Komatsu
Ariake
Hiyoshi | Nói chuyện với NPC ở Hiyoshi Springs.
Kashine
Komoda
## Toyotama (6)
Akashima
Umugi
Yarikawa
Kushi
Kubara
Otsuna
## Kamiagata (3)
Endless Forest
Kin
Sago
""", note="Một trong 4 phần của trophy Body, Mind, and Spirit. Bấm đúng chuỗi nút hiện trên màn hình.", expect=16)

GOT_INARI = CL("inari", "Đền Inari (49)", ["body_mind_and_spirit"], open(__file__.replace("checklists_b.py", "_inari.txt"), encoding="utf-8").read(),
               note="Đi theo con cáo tới đền. Đếm theo vùng như trong menu game. Một trong 4 phần của trophy Body, Mind, and Spirit.", expect=49)

GOT_MYTHIC = CL("mythic", "Mythic Tales (7)", ["teller_of_tales"], """
## Izuhara
The Heavenly Strike
The Curse of Uchitsune
The Legend of Tadayori
## Toyotama
The Six Blades of Kojiro
The Unbreakable Gosaku
The Spirit of Yarikawa's Vengeance
## Kamiagata
The Undying Flame
""", note="Không bỏ lỡ được. Theo dõi trong Journal > Mythic Tales.", expect=7)

GOT_COMPANIONS = CL("companions", "Tale của đồng đội (31)", ["the_warrior_monk", "the_vengeful_warrior", "the_unbending_archer", "the_headstrong_thief"], """
## Ishikawa (9)
The Tale of Sensei Ishikawa | Nhiệm vụ chính, Hồi 1.
The Sensei and the Student
The Past Never Passes
The Way of the Bow
Dreams of Conquest
The Ghost and the Demon Sensei
The Terror of Otsuna
Friends in Passing
Laid to Rest
## Masako (9)
The Tale of Lady Masako | Nhiệm vụ chính, Hồi 1.
The Headman
The Husband
The Traitor
The Fool
The Family Man
The Thief
The Conspirator
The Sister Betrayed
## Norio (9)
The Last Warrior Monk
Three Actions, Three Illusions
Ghosts in the Fog
The Birth of Suffering
The Blood Sutra
The Cause of Suffering
The End of Suffering
The Guardian of Tsushima
This Threefold World
## Yuna (4)
The Tale of Yuna
Silent Death
The Black Wolf
Message in Blood
""", note="Mỗi nhóm ứng với một trophy (Ishikawa: The Unbending Archer, Masako: The Vengeful Warrior, Norio: The Warrior Monk, Yuna: The Headstrong Thief).", expect=31)

GOT_SIDE = CL("side_tales", "Tales of Tsushima (61)", ["helping_sword_hand"], """
## Izuhara (21)
The Sensei and the Student | Ishikawa 2/9
The Past Never Passes | Ishikawa 3/9
The Way of the Bow | Ishikawa 4/9
The Headman | Masako 2/9
The Husband | Masako 3/9
The Traitor | Masako 4/9
Servant of the People | Kenji 1/3
Unfinished Business
Lost at Sea
A Healer's Touch
Empty Baskets
Honor Buried Deep
The Value of Sake
For Tsushima
The Cost of Iron
A Place to Call Home
The Other Side of Honor
Whispers in the Woods
Incident at Hiyoshi Pass
A Mother's Peace | Masako
The Laughing Bandits
## Toyotama (32)
The Last Warrior Monk | Norio 1/9
Three Actions, Three Illusions | Norio 2/9
Ghosts in the Fog | Norio 3/9
The Birth of Suffering | Norio 4/9
The Blood Sutra | Norio 5/9
The Cause of Suffering | Norio 6/9
The End of Suffering | Norio 7/9
Dreams of Conquest | Ishikawa 5/9
The Ghost and the Demon Sensei | Ishikawa 6/9
The Terror of Otsuna | Ishikawa 7/9
Laid to Rest | Ishikawa 9/9
Nattou and the Sake Seller | Kenji 2/3
The Delicate Art of Negotiation | Kenji 3/3
The Tale of Yuna | Yuna 1/4
Silent Death | Yuna 2/4
The Black Wolf | Yuna 3/4
Message in Blood | Yuna 4/4
The Fool | Masako 5/9
The Family Man | Masako 6/9
The Thief | Masako 7/9
The Conspirator | Masako 8/9
The Proud Do Not Endure | Yuriko 1/2
The Art of Seeing | Yuriko 2/2
A Wealthy Man Has All He Needs
A Thief of Innocence
The River Children
The Generosity of Lady Sanjo
Peace for the Divine
Flesh and Stone
The Burden of Theft
A Final Request
A Debt Repaid
## Kamiagata (8)
Friends in Passing | Ishikawa 8/9
The Sister Betrayed | Masako 9/9
The Guardian of Tsushima | Norio 8/9
This Threefold World | Norio 9/9
Fit for the Khan
A Father's Choice
Hidden in Snow
The Cost of Fear
""", note="Không gồm Mythic Tales. Đối chiếu trong Journal > Tales of Tsushima để biết còn thiếu nhiệm vụ nào.", expect=61)

GOT_ALL = [GOT_SIDE, GOT_COMPANIONS, GOT_MYTHIC, GOT_SHRINES, GOT_LIGHTHOUSES, GOT_HOT_SPRINGS, GOT_HAIKU, GOT_BAMBOO, GOT_INARI]
