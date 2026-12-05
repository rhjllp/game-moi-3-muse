# SỐ LIỆU THẬT v17 — đối chiếu từ file v1 — PokéArena 2D (Muse 3)

File: `content/v17-numbers.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ ĐỐI CHIẾU — CHƯA KIỂM TRA TRONG GAME** (số lấy từ code, chưa test tay từng chiêu).
Phạm vi: chỉ `content/`, theo TASKS.md. Muse 3 chỉ ghi số liệu, KHÔNG sửa code chính.

## Nguồn số liệu

File `PokeArena_v1_test.html` (12,6 MB) do Muse 1 đưa lên repo `rhjllp/game-moi-3-muse`, nhánh `main`
(đã tải về và đọc ngày 2026-12-05). File này chứa code v17 gộp thêm hệ thống test v1, trong đó có:

- **Bảng `CH` (roster v17):** `hpx` (HP = 400 × hpx), `spd`, `rg[5]` (tầm), `cd[5]` (cooldown), tên 5 chiêu.
- **Bảng `V1MONS` (bảng nối Skill ↔ Pokémon của Muse 1):** HP, tốc độ, cooldown từng chiêu.
  Đối chiếu chéo: HP, tốc độ và cooldown của **17/17 con khớp nhau giữa `CH` và `V1MONS`**.
- **Bảng `SKL` (chiêu viết tay, 7 con đời đầu + Zekrom)** và **bảng `KIT` (10 con còn lại):** sát thương từng chiêu.
  `SKL`/`KIT` bị ghi đè lúc chạy: `for(const k in KIT){SKL[k]=KIT[k].map(...)}` — số dưới đây là số sau khi ghi đè,
  tức số game thật dùng. Hàm `Object.assign(SKL,{i,x,g,z})` sau đó ghi đè lại đúng các số đã có, không đổi sát thương.
- **Đánh thường cận chiến:** hàm `melee()` gây sát thương bằng `BD[k]`: Infernape 8, Steelix 10, Gyarados 9,
  Zeraora 8, Ponyta 9, Eevee 8, Umbreon 8, Cyndaquil 8, Totodile 9.
- **Đánh thường tầm xa:** là đạn `shoot()` trong `SKL`/`KIT` (Charizard 7, Dialga 6, Keldeo 6, Suicune 6, Mew 6,
  Darkrai 6, Vaporeon 6, Haunter 6).
- **`rg` là gì:** bot chỉ dùng chiêu khi khoảng cách tới đối thủ `d < rg[i]`
  (dòng AI trong file v1). `rg = 0` là chiêu tự thân (Mew Teleport, Eevee Helping, Vaporeon AquaRing) —
  bot không chọn chiêu đó bằng luật này. `rg` không phải tầm bay của đạn.
- **Cách tính tổng sát thương:** tia (`beam`) tick mỗi 0,1 s; vùng (`field`) tick mỗi `iv` giây;
  số lần tick = floor(thời lượng / khoảng tick) theo hàm `chan()` trong file v1.
  Tổng ghi ở đây là **tối đa khi mục tiêu đứng yên trong tia/vùng đủ thời gian** — trong trận thật thường thấp hơn.
  Chiêu nhiều viên (Meteor, Storm, FusionBolt, Swift, Ember của Cyndaquil) cũng vậy: tổng tối đa chỉ khi mọi viên đều trúng.
- **Thời lượng và `impact_ms` trong `content/skill-effects.md` và `content/skills/` vẫn là ĐỀ XUẤT THIẾT KẾ của Muse 3,**
  chưa phải số trong code v17 — bảng dưới chỉ điền 3 cột sát thương / cooldown / tầm.

## 3 điểm cần Muse 1 / John xác nhận (đọc kỹ trước khi tích hợp)

1. **Charizard không có trong file v1.** Tên `Charizard` không xuất hiện lần nào trong `PokeArena_v1_test.html`.
   Không có mục `CH.c`, không có trong danh sách chọn `OWN` (17 con, thiếu `c`), không có hàng trong bảng `V1MONS`,
   không có trong `LOCK`. Chỉ còn `SKL.c` (5 hàm chiêu) và `INFO.c` (mô tả chiêu). Vì vậy **sát thương 5 chiêu của
   Charizard dưới đây lấy được từ `SKL.c`, nhưng cooldown và tầm của nó vẫn ghi `—`** — không có trong file v1 để đối chiếu.
   Charizard cũng không có tên chiêu hồi máu chung (`CH.heal`) như 6 con đời đầu kia. Cần Muse 1 kiểm tra xem đây là
   lỗi gộp file hay quyết định bỏ Charizard khỏi v1 — và bổ sung `CH.c` + đưa `c` vào `OWN` nếu muốn Charizard chơi được.
2. **Đánh thường của Zekrom (Claw) gây 0 sát thương trong file v1.** `SKL.q[0]` là hàm rỗng `()=>{}`, Zekrom không có
   trong `MELEE` / `BD` / `SKB`, nên `cast(f,0)` không gọi `melee()` và cũng không bắn đạn — bấm đánh thường chỉ tốn
   cooldown 0,45 s mà không gây sát thương. Trong khi mô tả `INFO.q` lại ghi Zekrom là cận chiến, phải áp sát.
   Cần Muse 1 sửa (thêm `q` vào `MELEE` + `BD` + `SKB`, hoặc cho Claw một hàm gây sát thương).
   Ngoài ra, chiêu slot 3 của Zekrom tên là `Charge` nhưng hàm trong code là **tia sét xích** gây 18 sát thương
   (trượt nếu xa hơn 600), còn slot 4 `Pulse` trong code là **vùng bão điện** 4/lần × 10 lần = 40 — khác với mô tả
   tụ điện / xung sét trong file thiết kế. Số dưới đây ghi theo đúng hàm trong code, theo đúng slot, không đổi tên chiêu.
   Tương tự, Dialga `Warp` (slot 3) trong code là vùng làm chậm/kéo (2/lần × 5 lần), còn `Thunder` (slot 4) mới là
   chiêu dịch chuyển tới rồi đánh 26 — tên chiêu và hàm không hoàn toàn khớp nhau, cần Muse 1 xác nhận tên nào giữ.
3. **HP thật khác BRIEF ở 5 con.** BRIEF v2 ghi "máu thật chỉ khác nhau ở Steelix 520 và Gyarados 460, còn lại đều 400" —
   code v17 trong file v1 cho thấy thêm: Suicune 440 (`hpx: 1,1`), Umbreon 440 (`hpx: 1,1`), Zekrom 480 (`hpx: 1,2`),
   Eevee 360 (`hpx: 0,9`), Cyndaquil 360 (`hpx: 0,9`). Bảng dưới và `content/balance.md` đã sửa theo code.
   Bản thân file v1 cũng đã ghi chú điều này trong bảng `V1MONS` ("Muse 3 ghi HP 400 cho 5 con này — sai so với code v17").

Ghi chú thêm (không phải lỗi, để Muse 1 biết):

- Ngoài 5 chiêu, 6 con đời đầu (Dialga, Infernape, Steelix, Gyarados, Keldeo, Zeraora) còn có **chiêu hồi máu chung**
  (nút 💚 / phím H): hồi 16% HP tối đa trong 3 giây, cooldown 24 giây, bị choáng sẽ ngắt (hàm `heal()` trong file v1).
  Charizard không có tên chiêu hồi máu này vì thiếu `CH.c`. Các con KIT không có `CH.heal` nên không hiện tên chiêu hồi máu
  trong sảnh, dù nút hồi máu vẫn chạy.
- Dòng `KIT.p[1].t=undefined;` trong file v1 gán kiểu chiêu Charge của Ponyta thành `undefined` sau khi `SKL` đã build xong,
  nên Charge vẫn chạy trong v1 hiện tại, nhưng nếu build lại `SKL` từ `KIT` sẽ hỏng — Muse 1 nên xóa dòng đó.
- Chiêu cuối của mọi con đều cooldown 18 s trong code, khớp BRIEF.

## Bảng số liệu — 18 Pokémon × 5 chiêu

Cột "Sát thương" ghi theo code v1; cột "Cooldown" và "Tầm" lấy từ `CH.cd` / `CH.rg` (đã khớp `V1MONS`).
Tầm tính bằng px trong game. "—" = không có trong file v1 (chỉ Charizard).

### Charizard — HP 400 — tốc độ 260

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Ember | 7 | — | — |
| 2 | Flame | 2,8/lần, tối đa ~13 lần ≈ 36 (tia 1,3 s, tick 0,1 s; chỉ khi mục tiêu đứng trong tia) | — | — |
| 3 | Blitz | 18 khi va chạm lúc lướt (f.bd mặc định trong code v1) | — | — |
| 4 | Pillar | 24 | — | — |
| 5 | Meteor | 13/viên × tối đa 7 viên + 18 cuối (tối đa 109) | 18 s (theo BRIEF; chưa đối chiếu được trong file v1) | — |

### Dialga — HP 400 — tốc độ 240

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Breath | 6 | 0,4 s | 900 |
| 2 | Roar | 3,3/lần, tối đa ~11 lần ≈ 36 (tia 1,1 s, tick 0,1 s) | 6 s | 480 |
| 3 | Warp | 2/lần × 5 lần ≈ 10 (vùng 2,6 s, tick 0,5 s) + làm chậm/kéo | 9 s | 800 |
| 4 | Thunder | 26 + choáng 0,7 s | 8 s | 900 |
| 5 | Time | 20 + 28 = 48 (20 kèm choáng 2,4 s; 28 sau 1,3 s) | 18 s | 900 |

### Infernape — HP 400 — tốc độ 300

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Punch | 8 (đánh thường cận chiến, BD trong code v1) | 0,45 s | 300 |
| 2 | Wheel | 15 | 5 s | 200 |
| 3 | Combat | 4/lần × 6 lần = 24 (chuỗi 0,9 s, tick 0,15 s) | 8 s | 420 |
| 4 | FirePunch | 22 | 7 s | 420 |
| 5 | Phoenix | 42 + choáng 0,6 s | 18 s | 900 |

### Steelix — HP 520 — tốc độ 200

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | IronTail | 10 (đánh thường cận chiến, BD) | 0,6 s | 340 |
| 2 | Slide | 20 + choáng 0,3 s | 6 s | 900 |
| 3 | Quake | 16 + làm chậm 1 s | 8 s | 300 |
| 4 | Defense | 0 — hồi 6% HP tối đa (≈ 31 HP) + bất tử 1,4 s | 12 s | 900 |
| 5 | Edge | 38 + choáng 0,9 s | 18 s | 900 |

### Gyarados — HP 460 — tốc độ 240

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | AquaTail | 9 (đánh thường cận chiến, BD) | 0,5 s | 380 |
| 2 | HydroPump | 3,2/lần, tối đa ~12 lần ≈ 38 (tia 1,2 s, tick 0,1 s) | 6 s | 420 |
| 3 | TidalWave | 20 | 7 s | 700 |
| 4 | Whirlpool | 2,2/lần × 5 lần ≈ 11 (vùng 2,6 s, tick 0,5 s) + làm chậm/kéo | 9 s | 800 |
| 5 | Tsunami | 36 | 18 s | 900 |

### Keldeo — HP 400 — tốc độ 300

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | AquaBolt | 6 | 0,4 s | 800 |
| 2 | Bubble | 14 + làm chậm 1,2 s | 5 s | 420 |
| 3 | AquaJet | 18 khi va chạm lúc lướt (f.bd mặc định) | 6 s | 500 |
| 4 | Sword | 24 + choáng 0,5 s | 8 s | 300 |
| 5 | Barrage | 5/lần × 8 lần = 40 + 12 cuối (tối đa 52) | 18 s | 420 |

### Zeraora — HP 400 — tốc độ 320

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Fists | 8 (đánh thường cận chiến, BD) | 0,4 s | 300 |
| 2 | VoltDash | 18 khi va chạm lúc lướt (f.bd mặc định) | 5 s | 420 |
| 3 | Chain | 16 + choáng 0,4 s (trượt nếu xa hơn 560) | 5 s | 560 |
| 4 | Field | 3,6/lần × 10 lần = 36 (vùng 3 s, tick 0,3 s) + làm chậm | 9 s | 900 |
| 5 | Storm | 10/viên × tối đa 5 viên + 14 cuối (tối đa 64) | 18 s | 900 |

### Suicune — HP 440 — tốc độ 300

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | WaterPulse | 6 | 0,4 s | 800 |
| 2 | IceBeam | 3/lần, tối đa ~13 lần ≈ 39 (tia 1,3 s, tick 0,1 s) | 6 s | 420 |
| 3 | Blizzard | 2,5/lần × 7 lần ≈ 17,5 (vùng 2,8 s, tick 0,4 s) + làm chậm/kéo | 9 s | 600 |
| 4 | IceSpikes | 22 + choáng 0,5 s | 8 s | 560 |
| 5 | Nova | 38 + choáng 1 s | 18 s | 700 |

### Mew — HP 400 — tốc độ 310

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Psyshock | 6 | 0,4 s | 800 |
| 2 | Psybeam | 3,2/lần, tối đa ~12 lần ≈ 38 (tia 1,2 s, tick 0,1 s) | 6 s | 540 |
| 3 | Teleport | 16 + choáng 0,3 s (đánh sau khi dịch chuyển) | 7 s | 520 |
| 4 | Barrier | 0 — hồi 5% HP tối đa (≈ 20 HP) + bất tử 1,2 s | 12 s | 0 (tự thân) |
| 5 | Psystrike | 42 + choáng 0,8 s | 18 s | 700 |

### Ponyta — HP 400 — tốc độ 290

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Stomp | 9 (đánh thường cận chiến, BD) | 0,5 s | 320 |
| 2 | Charge | 18 khi va chạm lúc lướt | 5 s | 420 |
| 3 | FireSpin | 3,2/lần × 8 lần ≈ 25,6 (vùng 2,4 s, tick 0,3 s) + làm chậm | 8 s | 700 |
| 4 | Inferno | 16 | 7 s | 300 |
| 5 | Stampede | 40 + choáng 0,5 s | 18 s | 900 |

### Eevee — HP 360 — tốc độ 310

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Tackle | 8 (đánh thường cận chiến, BD) | 0,4 s | 300 |
| 2 | Quick | 14 khi va chạm lúc lướt | 5 s | 420 |
| 3 | Swift | 5/viên × 5 viên = 25 (nếu cả 5 trúng) | 7 s | 650 |
| 4 | Helping | 0 — hồi 8% HP tối đa (≈ 29 HP) | 12 s | 0 (tự thân) |
| 5 | Last | 36 | 18 s | 900 |

### Darkrai — HP 400 — tốc độ 290

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | DarkPulse | 6 | 0,4 s | 800 |
| 2 | ShadowBall | 18 | 5 s | 700 |
| 3 | DarkVoid | 2,5/lần × 6 lần ≈ 15 (vùng 2,6 s, tick 0,4 s) + làm chậm/kéo | 9 s | 700 |
| 4 | Nightmare | 24 + choáng 0,6 s | 8 s | 600 |
| 5 | Eclipse | 44 + choáng 1 s | 18 s | 900 |

### Vaporeon — HP 400 — tốc độ 280

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | WaterGun | 6 | 0,4 s | 800 |
| 2 | HydroPump | 3,2/lần, tối đa ~12 lần ≈ 38 (tia 1,2 s, tick 0,1 s) | 6 s | 420 |
| 3 | MuddyWater | 20 | 7 s | 700 |
| 4 | AquaRing | 0 — hồi 7% HP tối đa (≈ 28 HP) + bất tử 0,6 s | 12 s | 0 (tự thân) |
| 5 | Surf | 38 | 18 s | 900 |

### Umbreon — HP 440 — tốc độ 290

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Bite | 8 (đánh thường cận chiến, BD) | 0,45 s | 300 |
| 2 | Pursuit | 20 + choáng 0,3 s | 6 s | 420 |
| 3 | ShadowBall | 14 | 7 s | 700 |
| 4 | MeanLook | 12 + choáng 1 s | 9 s | 600 |
| 5 | Moonblast | 38 + choáng 0,5 s | 18 s | 900 |

### Haunter — HP 400 — tốc độ 270

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | NightShade | 6 | 0,4 s | 800 |
| 2 | Hex | 3,2/lần × 10 lần = 32 (vùng 3 s, tick 0,3 s) + làm chậm | 6 s | 520 |
| 3 | Sneak | 14 khi va chạm lúc lướt | 6 s | 500 |
| 4 | DreamEater | 16 + hồi 16 HP cho bản thân | 9 s | 600 |
| 5 | Destiny | 38 + choáng 0,9 s | 18 s | 900 |

### Cyndaquil — HP 360 — tốc độ 280

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Tackle | 8 (đánh thường cận chiến, BD) | 0,45 s | 300 |
| 2 | Ember | 4/viên × 3 viên = 12 (nếu cả 3 trúng) | 5 s | 700 |
| 3 | Wheel | 18 khi va chạm lúc lướt | 7 s | 420 |
| 4 | Eruption | 24 | 8 s | 700 |
| 5 | Overheat | 42 + choáng 0,6 s | 18 s | 900 |

### Totodile — HP 400 — tốc độ 280

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Bite | 9 (đánh thường cận chiến, BD) | 0,45 s | 300 |
| 2 | WaterGun | 3/lần, tối đa ~10 lần ≈ 30 (tia 1,0 s, tick 0,1 s) | 5 s | 420 |
| 3 | Crunch | 22 + choáng 0,4 s | 7 s | 420 |
| 4 | AquaTail | 16 + làm chậm 0,5 s | 8 s | 300 |
| 5 | HydroPump | 36 | 18 s | 900 |

### Zekrom — HP 480 — tốc độ 270

| Slot | Chiêu | Sát thương (code v1) | Cooldown | Tầm |
|---|---|---|---|---|
| 1 | Claw | 0 trong file v1 — SKL.q[0] là hàm rỗng, Zekrom không có trong MELEE/BD/SKB nên đánh thường không gây sát thương (cần Muse 1 xác nhận/sửa) | 0,45 s | 300 |
| 2 | BoltFang | 20 khi va chạm lúc lướt (f.bd = 20) | 5 s | 420 |
| 3 | Charge | 18 (tia sét xích; trượt nếu xa hơn 600) | 6 s | 560 |
| 4 | Pulse | 4/lần × 10 lần = 40 (vùng 3 s, tick 0,3 s) + làm chậm | 9 s | 900 |
| 5 | FusionBolt | 11/viên × tối đa 7 viên + 16 cuối (tối đa 93) | 18 s | 900 |
