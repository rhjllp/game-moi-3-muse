# Sources — nguồn và giấy phép từng Pokémon (Muse 2, Việc 2)

Nguồn duy nhất đã dùng: **PMDCollab / SpriteCollab** — kho sprite Pokémon Mystery Dungeon do cộng đồng đóng góp.

- Trang dự án: https://sprites.pmdcollab.org/
- Repo: https://github.com/PMDCollab/SpriteCollab (thư mục `sprite/<dex 4 số>/`, gồm `AnimData.xml` + các sheet `*-Anim.png`)
- Giấy phép: dùng **miễn phí cho fan game phi thương mại, bắt buộc ghi credit PMDCollab/SpriteCollab**; KHÔNG dùng thương mại.
- Phương pháp kiểm chứng (giống hệt `fetch_and_verify.py` của thư viện): tải `AnimData.xml`, với mỗi mục Anim không phải CopyOf
  thì tải sheet PNG, kiểm tra PNG hợp lệ và chiều rộng/cao sheet chia hết cho FrameWidth/FrameHeight trong AnimData.
- Nguồn phụ đã kiểm tra cho animation Faint còn thiếu: The Spriters Resource (rip PMD Explorers) — cùng dữ liệu game PMD,
  không có bộ Faint 8 hướng riêng cho các con bị thiếu; không lấy file từ nguồn này.

| Pokémon | Dex | Thư mục SpriteCollab | Kết quả kiểm chứng |
|---|---|---|---|
| Charizard | 6 | `sprite/0006/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0006 | ✅ 14/13 sheet khớp AnimData, 0 lỗi kích thước |
| Dialga | 483 | `sprite/0483/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0483 | ✅ 14/13 sheet khớp AnimData, 0 lỗi kích thước |
| Infernape | 392 | `sprite/0392/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0392 | ✅ 17/17 sheet khớp AnimData, 0 lỗi kích thước |
| Steelix | 208 | `sprite/0208/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0208 | ✅ 15/12 sheet khớp AnimData, 0 lỗi kích thước |
| Gyarados | 130 | `sprite/0130/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0130 | ✅ 14/12 sheet khớp AnimData, 0 lỗi kích thước |
| Keldeo | 647 | `sprite/0647/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0647 | ✅ 13/12 sheet khớp AnimData, 0 lỗi kích thước |
| Zeraora | 807 | `sprite/0807/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0807 | ✅ 18/17 sheet khớp AnimData, 0 lỗi kích thước |
| Suicune | 245 | `sprite/0245/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0245 | ✅ 14/12 sheet khớp AnimData, 0 lỗi kích thước |
| Mew | 151 | `sprite/0151/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0151 | ✅ 35/34 sheet khớp AnimData, 0 lỗi kích thước |
| Ponyta | 77 | `sprite/0077/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0077 | ✅ 35/34 sheet khớp AnimData, 0 lỗi kích thước |
| Eevee | 133 | `sprite/0133/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0133 | ✅ 36/34 sheet khớp AnimData, 0 lỗi kích thước |
| Darkrai | 491 | `sprite/0491/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0491 | ✅ 36/35 sheet khớp AnimData, 0 lỗi kích thước |
| Vaporeon | 134 | `sprite/0134/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0134 | ✅ 14/12 sheet khớp AnimData, 0 lỗi kích thước |
| Umbreon | 197 | `sprite/0197/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0197 | ✅ 36/34 sheet khớp AnimData, 0 lỗi kích thước |
| Haunter | 93 | `sprite/0093/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0093 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Cyndaquil | 155 | `sprite/0155/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0155 | ✅ 35/33 sheet khớp AnimData, 0 lỗi kích thước |
| Totodile | 158 | `sprite/0158/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0158 | ✅ 35/34 sheet khớp AnimData, 0 lỗi kích thước |
| Zekrom | 644 | `sprite/0644/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0644 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |

9 con tải mới trong đợt này (trước đây thư viện chưa có): Dialga (483), Infernape (392), Steelix (208), Keldeo (647),
Zeraora (807), Suicune (245), Darkrai (491), Umbreon (197), Zekrom (644) — đã tải, kiểm chứng và lưu vào
`~/workspace/pokemon-skills-library/sprite/` cùng chuẩn với 180 con trước. 9 con còn lại lấy từ thư viện đã kiểm chứng sẵn.

## Đợt bổ sung — theo lệnh trực tiếp của John

Cùng nguồn **PMDCollab / SpriteCollab** như Việc 2: dùng miễn phí cho fan game phi thương mại, bắt buộc ghi credit PMDCollab/SpriteCollab; KHÔNG dùng thương mại. Kiểm chứng bằng `build-extra-pokemon.py`: mọi sheet không phải CopyOf đều được mở PNG và đối chiếu kích thước với AnimData (chia hết cho FrameWidth/FrameHeight, số cột = số frame).

| Pokémon | Dex | Thư mục SpriteCollab | Kết quả kiểm chứng |
|---|---|---|---|
| Bulbasaur | 1 | `sprite/0001/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0001 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Ivysaur | 2 | `sprite/0002/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0002 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Venusaur | 3 | `sprite/0003/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0003 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Charmander | 4 | `sprite/0004/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0004 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Charmeleon | 5 | `sprite/0005/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0005 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Squirtle | 7 | `sprite/0007/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0007 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Wartortle | 8 | `sprite/0008/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0008 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Blastoise | 9 | `sprite/0009/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0009 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Caterpie | 10 | `sprite/0010/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0010 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Metapod | 11 | `sprite/0011/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0011 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Butterfree | 12 | `sprite/0012/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0012 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Weedle | 13 | `sprite/0013/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0013 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Kakuna | 14 | `sprite/0014/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0014 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Beedrill | 15 | `sprite/0015/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0015 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Pidgey | 16 | `sprite/0016/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0016 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Pidgeotto | 17 | `sprite/0017/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0017 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Pidgeot | 18 | `sprite/0018/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0018 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Rattata | 19 | `sprite/0019/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0019 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Raticate | 20 | `sprite/0020/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0020 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Spearow | 21 | `sprite/0021/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0021 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Fearow | 22 | `sprite/0022/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0022 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Ekans | 23 | `sprite/0023/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0023 | ✅ 33/33 sheet khớp AnimData, 0 lỗi kích thước |
| Arbok | 24 | `sprite/0024/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0024 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Pikachu | 25 | `sprite/0025/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0025 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Raichu | 26 | `sprite/0026/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0026 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Sandshrew | 27 | `sprite/0027/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0027 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Sandslash | 28 | `sprite/0028/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0028 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Nidoran-F | 29 | `sprite/0029/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0029 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Nidorina | 30 | `sprite/0030/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0030 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Nidoqueen | 31 | `sprite/0031/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0031 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Nidoran-M | 32 | `sprite/0032/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0032 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Nidorino | 33 | `sprite/0033/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0033 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Nidoking | 34 | `sprite/0034/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0034 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Clefairy | 35 | `sprite/0035/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0035 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Clefable | 36 | `sprite/0036/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0036 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Vulpix | 37 | `sprite/0037/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0037 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Ninetales | 38 | `sprite/0038/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0038 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Jigglypuff | 39 | `sprite/0039/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0039 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Wigglytuff | 40 | `sprite/0040/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0040 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Zubat | 41 | `sprite/0041/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0041 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Golbat | 42 | `sprite/0042/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0042 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Oddish | 43 | `sprite/0043/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0043 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Gloom | 44 | `sprite/0044/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0044 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Vileplume | 45 | `sprite/0045/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0045 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Paras | 46 | `sprite/0046/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0046 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Parasect | 47 | `sprite/0047/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0047 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Venonat | 48 | `sprite/0048/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0048 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Venomoth | 49 | `sprite/0049/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0049 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Diglett | 50 | `sprite/0050/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0050 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Dugtrio | 51 | `sprite/0051/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0051 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Meowth | 52 | `sprite/0052/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0052 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Persian | 53 | `sprite/0053/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0053 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Psyduck | 54 | `sprite/0054/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0054 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Golduck | 55 | `sprite/0055/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0055 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Mankey | 56 | `sprite/0056/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0056 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Primeape | 57 | `sprite/0057/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0057 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Growlithe | 58 | `sprite/0058/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0058 | ✅ 15/15 sheet khớp AnimData, 0 lỗi kích thước |
| Arcanine | 59 | `sprite/0059/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0059 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Poliwag | 60 | `sprite/0060/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0060 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Poliwhirl | 61 | `sprite/0061/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0061 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Poliwrath | 62 | `sprite/0062/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0062 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Abra | 63 | `sprite/0063/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0063 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Kadabra | 64 | `sprite/0064/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0064 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Alakazam | 65 | `sprite/0065/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0065 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Machop | 66 | `sprite/0066/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0066 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Machoke | 67 | `sprite/0067/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0067 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Machamp | 68 | `sprite/0068/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0068 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Bellsprout | 69 | `sprite/0069/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0069 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Weepinbell | 70 | `sprite/0070/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0070 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Victreebel | 71 | `sprite/0071/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0071 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Tentacool | 72 | `sprite/0072/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0072 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Tentacruel | 73 | `sprite/0073/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0073 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Geodude | 74 | `sprite/0074/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0074 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Graveler | 75 | `sprite/0075/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0075 | ✅ 17/17 sheet khớp AnimData, 0 lỗi kích thước |
| Golem | 76 | `sprite/0076/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0076 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Rapidash | 78 | `sprite/0078/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0078 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Slowpoke | 79 | `sprite/0079/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0079 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Slowbro | 80 | `sprite/0080/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0080 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Magnemite | 81 | `sprite/0081/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0081 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Magneton | 82 | `sprite/0082/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0082 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Farfetch'd | 83 | `sprite/0083/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0083 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Doduo | 84 | `sprite/0084/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0084 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Dodrio | 85 | `sprite/0085/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0085 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Seel | 86 | `sprite/0086/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0086 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Dewgong | 87 | `sprite/0087/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0087 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Grimer | 88 | `sprite/0088/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0088 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Muk | 89 | `sprite/0089/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0089 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Shellder | 90 | `sprite/0090/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0090 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Cloyster | 91 | `sprite/0091/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0091 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Gastly | 92 | `sprite/0092/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0092 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Gengar | 94 | `sprite/0094/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0094 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Onix | 95 | `sprite/0095/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0095 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Drowzee | 96 | `sprite/0096/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0096 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Hypno | 97 | `sprite/0097/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0097 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Krabby | 98 | `sprite/0098/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0098 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Kingler | 99 | `sprite/0099/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0099 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Voltorb | 100 | `sprite/0100/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0100 | ✅ 33/33 sheet khớp AnimData, 0 lỗi kích thước |
| Electrode | 101 | `sprite/0101/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0101 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Exeggcute | 102 | `sprite/0102/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0102 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Exeggutor | 103 | `sprite/0103/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0103 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Cubone | 104 | `sprite/0104/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0104 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Marowak | 105 | `sprite/0105/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0105 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Hitmonlee | 106 | `sprite/0106/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0106 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Hitmonchan | 107 | `sprite/0107/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0107 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Lickitung | 108 | `sprite/0108/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0108 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Koffing | 109 | `sprite/0109/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0109 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Weezing | 110 | `sprite/0110/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0110 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Rhyhorn | 111 | `sprite/0111/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0111 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Rhydon | 112 | `sprite/0112/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0112 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Chansey | 113 | `sprite/0113/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0113 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Tangela | 114 | `sprite/0114/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0114 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Kangaskhan | 115 | `sprite/0115/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0115 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Horsea | 116 | `sprite/0116/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0116 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Seadra | 117 | `sprite/0117/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0117 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Goldeen | 118 | `sprite/0118/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0118 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Seaking | 119 | `sprite/0119/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0119 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Staryu | 120 | `sprite/0120/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0120 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Starmie | 121 | `sprite/0121/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0121 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Mr. Mime | 122 | `sprite/0122/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0122 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Scyther | 123 | `sprite/0123/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0123 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Jynx | 124 | `sprite/0124/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0124 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Electabuzz | 125 | `sprite/0125/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0125 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Magmar | 126 | `sprite/0126/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0126 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Pinsir | 127 | `sprite/0127/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0127 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Tauros | 128 | `sprite/0128/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0128 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Magikarp | 129 | `sprite/0129/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0129 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Lapras | 131 | `sprite/0131/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0131 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Ditto | 132 | `sprite/0132/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0132 | ✅ 32/32 sheet khớp AnimData, 0 lỗi kích thước |
| Jolteon | 135 | `sprite/0135/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0135 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Flareon | 136 | `sprite/0136/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0136 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Porygon | 137 | `sprite/0137/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0137 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Omanyte | 138 | `sprite/0138/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0138 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Omastar | 139 | `sprite/0139/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0139 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Kabuto | 140 | `sprite/0140/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0140 | ✅ 33/33 sheet khớp AnimData, 0 lỗi kích thước |
| Kabutops | 141 | `sprite/0141/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0141 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Aerodactyl | 142 | `sprite/0142/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0142 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Snorlax | 143 | `sprite/0143/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0143 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Articuno | 144 | `sprite/0144/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0144 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Zapdos | 145 | `sprite/0145/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0145 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Moltres | 146 | `sprite/0146/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0146 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Dratini | 147 | `sprite/0147/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0147 | ✅ 19/19 sheet khớp AnimData, 0 lỗi kích thước |
| Dragonair | 148 | `sprite/0148/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0148 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Dragonite | 149 | `sprite/0149/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0149 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Mewtwo | 150 | `sprite/0150/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0150 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Chikorita | 152 | `sprite/0152/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0152 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Bayleef | 153 | `sprite/0153/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0153 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Meganium | 154 | `sprite/0154/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0154 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Quilava | 156 | `sprite/0156/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0156 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Typhlosion | 157 | `sprite/0157/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0157 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Croconaw | 159 | `sprite/0159/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0159 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Feraligatr | 160 | `sprite/0160/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0160 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Sentret | 161 | `sprite/0161/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0161 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Furret | 162 | `sprite/0162/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0162 | ✅ 16/16 sheet khớp AnimData, 0 lỗi kích thước |
| Hoothoot | 163 | `sprite/0163/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0163 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Noctowl | 164 | `sprite/0164/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0164 | ✅ 14/14 sheet khớp AnimData, 0 lỗi kích thước |
| Ledyba | 165 | `sprite/0165/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0165 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Ledian | 166 | `sprite/0166/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0166 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Spinarak | 167 | `sprite/0167/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0167 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Ariados | 168 | `sprite/0168/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0168 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Crobat | 169 | `sprite/0169/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0169 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Chinchou | 170 | `sprite/0170/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0170 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Lanturn | 171 | `sprite/0171/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0171 | ✅ 33/33 sheet khớp AnimData, 0 lỗi kích thước |
| Pichu | 172 | `sprite/0172/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0172 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Cleffa | 173 | `sprite/0173/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0173 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Igglybuff | 174 | `sprite/0174/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0174 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Togepi | 175 | `sprite/0175/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0175 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Togetic | 176 | `sprite/0176/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0176 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Natu | 177 | `sprite/0177/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0177 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Xatu | 178 | `sprite/0178/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0178 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Mareep | 179 | `sprite/0179/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0179 | ✅ 34/34 sheet khớp AnimData, 0 lỗi kích thước |
| Flaaffy | 180 | `sprite/0180/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0180 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Espeon | 196 | `sprite/0196/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0196 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Scizor | 212 | `sprite/0212/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0212 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Tyranitar | 248 | `sprite/0248/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0248 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Lugia | 249 | `sprite/0249/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0249 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Ho-Oh | 250 | `sprite/0250/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0250 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Gardevoir | 282 | `sprite/0282/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0282 | ✅ 11/11 sheet khớp AnimData, 0 lỗi kích thước |
| Absol | 359 | `sprite/0359/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0359 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Rayquaza | 384 | `sprite/0384/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0384 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Garchomp | 445 | `sprite/0445/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0445 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |
| Lucario | 448 | `sprite/0448/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0448 | ✅ 35/35 sheet khớp AnimData, 0 lỗi kích thước |
| Greninja | 658 | `sprite/0658/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0658 | ✅ 13/13 sheet khớp AnimData, 0 lỗi kích thước |
| Sylveon | 700 | `sprite/0700/` — https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0700 | ✅ 12/12 sheet khớp AnimData, 0 lỗi kích thước |

