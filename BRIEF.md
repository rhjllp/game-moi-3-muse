# BRIEF — PokéArena 2D v17 (hoàn thiện với 3 Muse)

Repo: https://github.com/rhjllp/game-moi-3-muse — nhánh `main`
File gốc: `Poke_Arena_2D_v17.html` (1 file HTML, 13,5 MB, 1.169 dòng, chủ yếu là sprite base64)
Cập nhật: 2026-12-05, từ file v17 adminsy gửi. Đây là bản BRIEF v2, thay cho bản placeholder trong repo.

## Game là gì

PokéArena 2D — game chiến đấu Pokémon thời gian thực, đấu trường 2D, 1v1 với bot.
Không phải game theo lượt. Đánh nhau trực tiếp trên sân: di chuyển, đánh thường,
4 chiêu, khiên, lướt, nhảy, choáng, nộ.

Mục tiêu của vòng này: **hoàn thiện v17 thành bản chơi được trọn vẹn, không còn
nút chết**, rồi mới tính thêm chế độ mới.

## Chơi ra sao

- Chọn 1 Pokémon trong 18 con, chọn đối thủ bot, chọn độ khó, vào sân đấu.
- Thắng khi đối thủ hết HP. Thoát giữa trận đấu hạng bị −1 sao.
- Điều khiển điện thoại: joystick trái để di chuyển, nút ✦ đánh thường,
  4 nút chiêu, giữ 🛡 để đỡ, 💨 lướt, ⤴ nhảy. Xoay ngang điện thoại chơi đẹp nhất.
- Điều khiển máy tính: WASD di chuyển, J đánh thường, U I O P chiêu, L / K khiên/lướt.
- Mỗi Pokémon: 1 đánh thường + 4 chiêu, mỗi chiêu có cooldown riêng (chiêu cuối 18s).
  Đánh thường trúng 3 lần liên tiếp gây choáng đối thủ 1 giây.
- Thanh máu / thể lực / nộ hiển thị trên HUD cho cả 2 bên.

## Màn hình (đã có trong v17)

1. **Sảnh (home)** — logo PokéArena, avatar + rank, tiền 🪙 121k / 💎 0 (hiển thị
   tĩnh), các nút sảnh, thanh điều hướng dưới: Thành tích, Túi đồ, Tướng, Trang bị,
   Nhiệm vụ, Chọn chế độ, Đấu thường, Đấu hạng.
2. **Tướng (roster)** — lưới 18 Pokémon, xem chi tiết: chỉ số, hệ, 5 chiêu + cooldown,
   nút "Đặt làm Pokémon chính".
3. **Chọn chế độ (modes)** — PVP: 5V5, Cup vinh quang, 3v3, 1v1 PVP, Thao trường,
   Hỗn loạn đường giữa. Chỉ **1v1 PVP và Thao trường** đang chạy thật.
4. **Thao trường (setup)** — chọn Pokémon người chơi vs bot, độ khó
   Đứng yên / Dễ / Thường / Khó, nút "Bắt đầu chiến đấu".
5. **Trận đấu** — HUD 2 bên, joystick + nút chiêu, hiệu ứng chiêu, màn hình kết thúc.
6. **Kết thúc (end)** — thắng/thua, hình Pokémon thắng, điểm rank, nút Đấu lại / Về sảnh.

## Đội hình — 18 Pokémon trong v17

Mỗi con có 5 chiêu (đánh thường + 4 chiêu) và tốc độ (spd) 200–320.
Chú ý: số `h` trong code là chiều cao hiển thị, không phải HP.
Máu thật trong trận: 400 cho hầu hết các con, Steelix 520 (`hpx: 1.3`),
Gyarados 460 (`hpx: 1.15`).

| Pokémon | Cao (h) | Tốc độ | Chiêu |
|---|---:|---:|---|
| Charizard | 200 | 260 | Ember, Flame, Blitz, Pillar, Meteor |
| Dialga | 145 | 240 | Breath, Roar, Warp, Thunder, Time |
| Infernape | 105 | 300 | Punch, Wheel, Combat, FirePunch, Phoenix |
| Steelix | 170 | 200 | IronTail, Slide, Quake, Defense, Edge |
| Gyarados | 140 | 240 | AquaTail, HydroPump, TidalWave, Whirlpool, Tsunami |
| Keldeo | 100 | 300 | AquaBolt, Bubble, AquaJet, Sword, Barrage |
| Zeraora | 105 | 320 | Fists, VoltDash, Chain, Field, Storm |
| Suicune | 130 | 300 | WaterPulse, IceBeam, Blizzard, IceSpikes, Nova |
| Mew | 100 | 310 | Psyshock, Psybeam, Teleport, Barrier, Psystrike |
| Ponyta | 130 | 290 | Stomp, Charge, FireSpin, Inferno, Stampede |
| Eevee | 100 | 310 | Tackle, Quick, Swift, Helping, Last |
| Darkrai | 140 | 290 | DarkPulse, ShadowBall, DarkVoid, Nightmare, Eclipse |
| Vaporeon | 110 | 280 | WaterGun, HydroPump, MuddyWater, AquaRing, Surf |
| Umbreon | 95 | 290 | Bite, Pursuit, ShadowBall, MeanLook, Moonblast |
| Haunter | 120 | 270 | NightShade, Hex, Sneak, DreamEater, Destiny |
| Cyndaquil | 80 | 280 | Tackle, Ember, Wheel, Eruption, Overheat |
| Totodile | 100 | 280 | Bite, WaterGun, Crunch, AquaTail, HydroPump |
| Zekrom | 225 | 270 | Claw, BoltFang, Charge, Pulse, FusionBolt |

Lưu ý cân bằng (đã thấy trong code, chưa test tay): máu thật chỉ khác nhau
ở Steelix 520 và Gyarados 460, còn lại đều 400 — nên khác biệt chính nằm ở
tốc độ, tầm chiêu và sát thương từng chiêu, không phải ở số `h`.
Đây là việc của Muse 3 kiểm chứng trong test.

## Xếp hạng (đã có, lưu local)

- Bậc: Đồng, Bạc, Vàng, Bạch kim, Kim cương (V–I), Cao thủ, Đại cao thủ.
- Thắng +1 sao, thua −1 sao. Lưu trong trình duyệt (`pa_rank`, cùng
  `pa_wallet`, `pa_prog`, `pa_sprites`).
- Đấu thường không tính rank; Đấu hạng mới tính.

## Chưa hoàn thiện — danh sách đã kiểm chứng từ file v17

Đây là "definition of done" của vòng này. Xong khi không còn mục nào dưới đây
mà không có quyết định rõ ràng (làm thật / ẩn đi / dời sang vòng sau).

### A. Nút sảnh chỉ hiện toast, chưa có màn hình thật (21 tên nút `data-t`, bấm vào đều hiện "<tên> · sắp ra mắt")
Bạn bè, Xếp hạng, Nạp, Thư, Cài đặt, Sự kiện, Sổ sứ mệnh, Shop, Hoạt động, Chat,
Thành tích, Túi đồ, Trang bị, Nhiệm vụ, Tạo phòng, ID phòng, Chế độ giải trí.
- Quyết định cho từng nút: làm thật trong vòng này, hoặc ẩn/khóa rõ ràng có lý do,
  không để bấm vào chỉ hiện toast.

### B. Chế độ chưa chơi được
5V5, 3v3, Cup vinh quang, Hỗn loạn đường giữa — đang là "Sắp ra mắt".
- Vòng này: hoặc làm thật ít nhất 1 chế độ trong số này, hoặc ẩn chúng khỏi
  màn Chọn chế độ và ghi rõ trong TASKS.md là dời sang vòng sau. Không để nút
  bấm được mà không chơi được.

### C. Tướng khóa "Chưa sở hữu"
- Một số ô trong Tướng hiện 🔒 Chưa sở hữu, bấm vào chỉ hiện toast "Gửi GIF … để thêm vào game".
- Vòng này: chốt cách mở khóa cho từng con (mặc định sở hữu / mở bằng tiền trong
  game / nhiệm vụ), và hiển thị điều kiện mở khóa ngay trên thẻ, không để toast chung chung.

### D. Cần test lại sau khi gộp
- 18 con × 5 chiêu: chiêu có ra đúng hiệu ứng, đúng cooldown, đúng sát thương không.
- Bot 4 mức khó có khác nhau rõ rệt không (Đứng yên / Dễ / Thường / Khó).
- Rank +1/−1 sao, thoát giữa trận −1 sao, lưu lại sau khi tải lại trang.
- Điện thoại xoay ngang + máy tính WASD/JUIOP, không lỗi joystick, không che nút.
- File 13,5 MB: tải trên điện thoại có chậm / giật không, cần tối ưu hay giữ nguyên.

## Không làm trong vòng này (trừ khi adminsy đổi ý)

- Chế độ chơi mạng thật (PVP online, phòng, ID phòng).
- Nạp tiền thật, Shop mua bằng tiền thật.
- Thêm Pokémon mới ngoài 18 con trên.
- Đổi engine / viết lại game từ đầu. Vòng này hoàn thiện v17, không viết lại.

## Nền tảng mục tiêu

- 1 file HTML chơi được trên điện thoại + máy tính, mở trực tiếp là chơi.
- Xuất bản thử v1 sau khi gộp, sửa theo vòng Bước 6–7 rồi mới đưa lên mạng (Bước 8).

## Luật chung

- Chỉ làm đúng phần của mình trong TASKS.md. Kết quả phải nằm trong repo chung,
  không nằm riêng trong chat.
- Muse 1 là đầu mối duy nhất nhận ý tưởng và gộp game. Không sửa code chính
  khi chưa qua Muse 1.
- Không xóa / ghi đè file đang chạy khi chưa được phép rõ ràng. Sửa nhỏ nhất
  đủ giải quyết yêu cầu, giữ nguyên chức năng đang chạy.
