# PACK HIỆU ỨNG THẬT — PokéArena 2D v17 (Muse 3)

Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — CHƯA KIỂM TRA TRONG GAME** (chưa có file v17, chưa test tay, chưa tích hợp).
Phạm vi: chỉ `content/assets/`, theo TASKS.md. Muse 3 chuẩn bị tài nguyên; tích hợp vào game là việc của Muse 1.

## Tổng quan

- **Tổng dung lượng pack: 40,8 MB** (giới hạn 50 MB — còn dư 9,2 MB). Đã gồm 2 file nhạc nền CC0 thêm ngày 2026-12-05 (xem mục 2.4) và 4 hiệu ứng projectile PVFX thêm ngày 2026-12-05 (xem mục 3).
- **VFX: 45 file PNG + 45 file `.flipbook.json`** — KanaWorks Sakuga, đã thu nhỏ từ atlas gốc 2048 px xuống **1024 px (tỉ lệ 0,5)** cho mobile — **+ 4 file PNG PVFX** (water bolt, holy lance, mỗi hiệu ứng gồm flight + impact) kèm `.phaser.json` + `.manifest.json`, xem `vfx/pvfx/README-PVFX.md`.
- **Âm thanh: 36 file OGG** — SpritePilot 16 + Proving Ground 17 + Kenney 1 + nhạc nền 2 (xem mục 2.4).
- **File lớn nhất: 1,2 MB** (giới hạn 10 MB/file — đạt).
- **Không cắt bớt file nào.** Toàn bộ 45 ID VFX tìm được trong 18 file chiêu thức (trừ 2 ID xem mục "Thiếu") và toàn bộ tiếng trong bảng ánh xạ `content/audio/sounds.md` đều có mặt.
- **Đủ VFX cho cả 18 chiêu cuối** (Meteor, Time, Phoenix, Edge, Tsunami, Barrage, Storm, Nova, Psystrike, Stampede, Last, Eclipse, Surf, Moonblast, Destiny, Overheat, HydroPump, FusionBolt).

## Cấu trúc thư mục

```
content/assets/
├── README.md                  <- file này
├── LICENSES.md                <- ghi công + giấy phép từng nguồn
├── vfx/
│   ├── LICENSE-Sakuga.md      <- toàn văn giấy phép Sakuga (gốc từ repo KanaWorks)
│   ├── fire/fire_impact_01.png + fire_impact_01.flipbook.json
│   ├── water/ ...             <- chia theo hệ: fire, water, dark, thunder,
│   ├── dark/ ...                 light, rock, ice, poison, wind
│   ├── thunder/ ...
│   ├── light/ ...
│   ├── rock/ ...
│   ├── ice/ ...
│   ├── poison/ ...
│   └── wind/ ...
└── audio/
    ├── spritepilot/           <- 16 tiếng phép, tên gốc, OGG 48 kHz mono
    ├── proving-ground/        <- 17 tiếng combat, đã đổi tên theo hook trong sounds.md
    ├── kenney/                <- 1 tiếng zap (tâm linh)
    └── music/                 <- 2 nhạc nền trận đấu CC0 (mục 2.4)
```

## Cách Muse 1 dùng (quan trọng)

### VFX — atlas PNG + flipbook JSON

1. Mỗi hiệu ứng = 1 file PNG (atlas) + 1 file `.flipbook.json` cùng tên, cùng thư mục.
2. **Atlas đã thu nhỏ 0,5× so với gốc** (2048 px → 1024 px; aura 1792×2000 → 896×1000; cột/sét 1792×2800 → 896×1400; riêng `water_column_02` 2560×2800 → 1280×1400). File JSON đi kèm **đã chỉnh sẵn `cell` theo tỉ lệ 0,5** và có thêm trường `atlas_size_px` — dùng trực tiếp, **không chia đôi `cell` thêm lần nữa**.
3. Cách cắt frame: đọc `grid` (số cột × số hàng) và `cell` (rộng × cao mỗi frame, px) trong JSON; frame thứ *n* = ô thứ *n* theo thứ tự trái → phải, trên → xuống. Tổng số frame = `frames`, tốc độ = `fps` (30 fps), `loop: true` thì lặp (projectile bay), `loop: false` thì phát 1 lần (impact).
4. Màu nền trong suốt (RGBA). Blend: `alpha` (theo JSON). Nền tảng web: xem ví dụ `web/` trong repo Sakuga (canvas / Phaser / Pixi).
5. Thời điểm đăng ký sát thương: đúng `impact_ms` trong file chiêu thức ở `content/skills/`, không phải lúc bấm nút.
6. Đừng tải cả 90 hiệu ứng Sakuga về game — chỉ 45 file trong pack này là đủ cho 90 chiêu hiện tại.

### Âm thanh — OGG

1. Tất cả file OGG, phát trực tiếp được trong trình duyệt. SpritePilot: 48 kHz mono; Proving Ground: 44,1 kHz stereo; Kenney: 44,1 kHz mono.
2. Quy tắc 1 chiêu = 2 tiếng: `cast` lúc bắt đầu + `impact` lúc chạm (xem bảng dưới). Chiêu cuối thêm `ult_impact.ogg` + sting ngắn đúng frame nổ lớn nhất.
3. Peak đích: dưới -1 dBTP, whoosh/impact khoảng -16 LUFS (chuẩn trong `sounds.md`). File trong pack chưa normalize lại theo chuẩn này — Muse 1 kiểm tra âm lượng khi tích hợp.
4. Nhạc nền trận đấu **đã có trong pack** (mục 2.4): `audio/music/music_battle_jrpg.ogg` (loop 113,7 s) và `audio/music/music_battle_cynic.ogg` (loop 92,1 s), cả hai CC0. Muse 1 chọn 1 trong 2 làm nhạc trận chính, file còn lại làm nhạc boss/sảnh, hoặc loop xen kẽ.

## 1. Danh sách VFX (45 hiệu ứng Sakuga)

| ID | Hệ | Atlas (px) | Frame | Dung lượng | Dùng cho (VFX chính) |
|---|---|---|---|---|---|
| `dark_aura_01` | dark | 896x1000 | 40f/30fps | 667 KB | Darkrai:DarkVoid, Haunter:DreamEater, Umbreon:MeanLook |
| `dark_charge_01` | dark | 1024x1024 | 64f/30fps | 991 KB | Darkrai:Nightmare |
| `dark_impact_01` | dark | 1024x1024 | 64f/30fps | 1052 KB | Darkrai:Eclipse, Haunter:Hex, Haunter:Destiny |
| `dark_impact_02` | dark | 1024x1024 | 64f/30fps | 1241 KB | (chi dung trong lop hieu ung) |
| `dark_projectile_01` | dark | 1024x640 | 40f/30fps | 794 KB | Darkrai:DarkPulse, Dialga:Warp, Haunter:NightShade, Mew:Teleport, Umbreon:Pursuit |
| `dark_projectile_02` | dark | 1024x640 | 40f/30fps | 897 KB | Darkrai:ShadowBall, Umbreon:ShadowBall |
| `dark_slash_01` | dark | 1024x1024 | 64f/30fps | 368 KB | Haunter:Sneak, Umbreon:Bite |
| `fire_aura_01` | fire | 896x1000 | 40f/30fps | 679 KB | (chi dung trong lop hieu ung) |
| `fire_charge_01` | fire | 1024x1024 | 64f/30fps | 1000 KB | Charizard:Flame, Charizard:Pillar, Infernape:FirePunch, Ponyta:Charge |
| `fire_impact_01` | fire | 1024x1024 | 64f/30fps | 753 KB | Charizard:Meteor, Cyndaquil:Eruption, Cyndaquil:Overheat, Infernape:Phoenix, Ponyta:Inferno, Ponyta:Stampede |
| `fire_impact_02` | fire | 1024x1024 | 64f/30fps | 804 KB | (chi dung trong lop hieu ung) |
| `fire_projectile_01` | fire | 1024x640 | 40f/30fps | 685 KB | Charizard:Ember, Cyndaquil:Tackle, Cyndaquil:Wheel, Infernape:Wheel, Ponyta:FireSpin |
| `fire_slash_01` | fire | 1024x1024 | 64f/30fps | 390 KB | Charizard:Blitz, Infernape:Punch, Infernape:Combat, Ponyta:Stomp |
| `ice_aura_01` | ice | 896x1000 | 40f/30fps | 898 KB | (chi dung trong lop hieu ung) |
| `ice_charge_01` | ice | 1024x1024 | 64f/30fps | 1183 KB | Suicune:IceSpikes |
| `ice_impact_01` | ice | 1024x1024 | 64f/30fps | 837 KB | Suicune:Blizzard |
| `ice_impact_02` | ice | 1024x1024 | 64f/30fps | 947 KB | (chi dung trong lop hieu ung) |
| `ice_projectile_01` | ice | 1024x640 | 40f/30fps | 583 KB | Suicune:IceBeam |
| `light_aura_01` | light | 896x1000 | 40f/30fps | 903 KB | Eevee:Helping |
| `light_charge_01` | light | 1024x1024 | 64f/30fps | 1190 KB | (chi dung trong lop hieu ung) |
| `light_column_01` | light | 896x1400 | 56f/30fps | 733 KB | Dialga:Time, Mew:Psystrike |
| `light_impact_01` | light | 1024x1024 | 64f/30fps | 866 KB | Eevee:Last, Suicune:Nova, Umbreon:Moonblast |
| `light_shield_01` | light | 1024x640 | 40f/30fps | 916 KB | Mew:Barrier |
| `light_slash_01` | light | 1024x1024 | 64f/30fps | 597 KB | Keldeo:Sword, Mew:Psyshock |
| `poison_impact_01` | poison | 1024x1024 | 64f/30fps | 1089 KB | (chi dung trong lop hieu ung) |
| `rock_aura_01` | rock | 896x1000 | 40f/30fps | 686 KB | (chi dung trong lop hieu ung) |
| `rock_charge_01` | rock | 1024x1024 | 64f/30fps | 991 KB | (chi dung trong lop hieu ung) |
| `rock_column_01` | rock | 896x1400 | 56f/30fps | 928 KB | Steelix:Quake |
| `rock_impact_01` | rock | 1024x1024 | 64f/30fps | 757 KB | Steelix:Slide, Steelix:Edge |
| `rock_shield_01` | rock | 1024x640 | 40f/30fps | 853 KB | Steelix:Defense |
| `rock_slash_01` | rock | 1024x1024 | 64f/30fps | 404 KB | Steelix:IronTail |
| `thunder_aura_01` | thunder | 896x1000 | 40f/30fps | 636 KB | Zekrom:Charge, Zeraora:Field |
| `thunder_charge_01` | thunder | 1024x1024 | 64f/30fps | 967 KB | Zekrom:BoltFang, Zeraora:VoltDash |
| `thunder_impact_01` | thunder | 1024x1024 | 64f/30fps | 1075 KB | Dialga:Roar, Zekrom:Pulse, Zeraora:Chain |
| `thunder_slash_01` | thunder | 1024x1024 | 64f/30fps | 336 KB | Zekrom:Claw, Zeraora:Fists |
| `thunder_strike_01` | thunder | 896x1400 | 56f/30fps | 566 KB | Dialga:Thunder, Zekrom:FusionBolt, Zeraora:Storm |
| `water_aura_01` | water | 896x1000 | 40f/30fps | 906 KB | (chi dung trong lop hieu ung) |
| `water_charge_01` | water | 1024x1024 | 64f/30fps | 1205 KB | (chi dung trong lop hieu ung) |
| `water_column_01` | water | 896x1400 | 56f/30fps | 733 KB | Gyarados:HydroPump, Gyarados:Tsunami, Totodile:HydroPump, Vaporeon:HydroPump, Vaporeon:Surf |
| `water_column_02` | water | 1280x1400 | 56f/30fps | 1116 KB | (chi dung trong lop hieu ung) |
| `water_impact_01` | water | 1024x1024 | 45f/30fps | 522 KB | Gyarados:TidalWave, Keldeo:Bubble, Keldeo:Barrage, Suicune:WaterPulse, Vaporeon:MuddyWater |
| `water_shield_01` | water | 1024x640 | 40f/30fps | 966 KB | Vaporeon:AquaRing |
| `water_slash_01` | water | 1024x1024 | 64f/30fps | 605 KB | Gyarados:AquaTail, Keldeo:AquaJet, Totodile:Bite, Totodile:Crunch, Totodile:AquaTail |
| `wind_impact_01` | wind | 1024x1024 | 41f/30fps | 409 KB | (chi dung trong lop hieu ung) |
| `wind_vortex_01` | wind | 1024x1024 | 64f/30fps | 852 KB | Gyarados:Whirlpool |

Ghi chú: cột "Dùng cho" chỉ liệt kê chiêu nào lấy ID này làm **VFX chính**. Các ID còn lại (aura/charge/...) vẫn được dùng trong **5 lớp hiệu ứng** của nhiều chiêu — xem chi tiết từng chiêu trong `content/skills/<pokemon>.md`.

## 2. Danh sách âm thanh (34 file OGG)

### 2.1. SpritePilot — Magic Spell SFX (16 file, CC0)

| File | Thời lượng | Dùng cho |
|---|---|---|
| `spritepilot/spell-cast.ogg` | 1,32 s | Cast chung mọi chiêu phép (lúc bắt đầu) |
| `spritepilot/fireball.ogg` | 1,47 s | Chiêu lửa — impact (Charizard, Infernape, Ponyta, Cyndaquil) |
| `spritepilot/ice.ogg` | 1,48 s | Chiêu băng — impact (Suicune IceBeam/Blizzard) |
| `spritepilot/lightning.ogg` | 2,50 s | Chiêu điện — impact (Zeraora, Zekrom, Dialga) |
| `spritepilot/heal.ogg` | 1,90 s | Hồi máu (Vaporeon AquaRing, Keldeo) |
| `spritepilot/teleport.ogg` | 1,37 s | Dịch chuyển / né (Mew Teleport, Dialga Warp, Haunter Sneak) |
| `spritepilot/potion.ogg` | 1,94 s | Hồi phục / vật phẩm (dự phòng) |
| `spritepilot/portal.ogg` | 3,53 s, loop | Cổng / triệu hồi (Darkrai DarkVoid, Mew) |
| `spritepilot/poison.ogg` | 1,87 s | Độc (Haunter Hex) |
| `spritepilot/wind-spell.ogg` | 1,49 s | Chiêu gió — flight (Gyarados Whirlpool) |
| `spritepilot/earth-spell.ogg` | 1,52 s | Chiêu đất / đá — impact (Steelix Quake) |
| `spritepilot/buff.ogg` | 1,49 s | Tăng sức mạnh (Eevee Helping) |
| `spritepilot/debuff.ogg` | 1,50 s | Giảm sức mạnh (Umbreon MeanLook) |
| `spritepilot/curse.ogg` | 2,47 s | Bóng tối — cast (Darkrai, Haunter, Umbreon) |
| `spritepilot/summon.ogg` | 1,93 s | Triệu hồi / chiêu cuối (Darkrai Eclipse, Zekrom) |
| `spritepilot/magic-shield.ogg` | 1,86 s | Khiên / đỡ (Mew Barrier, Steelix Defense) |

### 2.2. Proving Ground — Free SFX Pack Vol. 1 (17 file, CC0)

Tên file đã đổi theo hook trong `sounds.md`; tên gốc trong ngoặc.

| File đích (hook) | Tên gốc | Thời lượng | Dùng cho |
|---|---|---|---|
| `proving-ground/attack_hit.ogg` | Combat/punch.ogg | 0,21 s | Đánh thường trúng |
| `proving-ground/hurt.ogg` | Characters/player_hurt.ogg | 0,33 s | Bị trúng đòn |
| `proving-ground/crit.ogg` | Combat/hammer_smash.ogg | 0,71 s | Chí mạng (kèm hitstop 100 ms) |
| `proving-ground/shield_block.ogg` | Combat/shield_block.ogg | 0,61 s | Khiên đỡ |
| `proving-ground/shield_break.ogg` | Impacts/glass_break.ogg | 0,89 s | Khiên vỡ |
| `proving-ground/dash.ogg` | Movement/move_dash.ogg | 0,45 s | Lướt / dash |
| `proving-ground/jump.ogg` | Movement/move_jump.ogg | 0,64 s | Nhảy |
| `proving-ground/faint.ogg` | Characters/player_death.ogg | 0,87 s | Pokémon gục |
| `proving-ground/victory.ogg` | Characters/sting_victory.ogg | 1,85 s | Thắng trận |
| `proving-ground/defeat.ogg` | Characters/sting_game_over.ogg | 1,86 s | Thua trận |
| `proving-ground/skill_water_impact.ogg` | Movement/water_splash.ogg | 0,91 s | Chiêu nước — impact |
| `proving-ground/skill_earth_impact.ogg` | Impacts/rock_crumble.ogg | 1,49 s | Chiêu đất / đá — impact |
| `proving-ground/skill_fire_cast.ogg` | Magic/magic_fireball_cast.ogg | 0,69 s | Chiêu lửa — cast (layer với spell-cast) |
| `proving-ground/skill_fire_impact.ogg` | Magic/magic_fireball_hit.ogg | 0,62 s | Chiêu lửa — impact (layer với fireball) |
| `proving-ground/miss_whoosh.ogg` | Combat/sword_swing.ogg | 0,34 s | Trượt (Miss) — chỉ whoosh, không nổ |
| `proving-ground/stun.ogg` | Impacts/metal_clang.ogg | 0,80 s | Choáng sau 3 đòn đánh thường trúng |
| `proving-ground/ult_impact.ogg` | Impacts/explosion_small.ogg | 0,86 s | Lớp nổ thêm cho 18 chiêu cuối |

Lưu ý: `miss_whoosh.ogg` (tiếng vung kiếm làm whoosh) và `stun.ogg` (tiếng kim loại) là **lựa chọn đề xuất của Muse 3, chưa nghe thử trong game** — Muse 1 nghe thử rồi đổi nếu không hợp.

### 2.3. Kenney / Open Game SFX Index (1 file, CC0)

| File | Thời lượng | Dùng cho |
|---|---|---|
| `kenney/skill_psychic_cast.ogg` | 1,02 s | Chiêu tâm linh — cast (Mew Psyshock/Psybeam, gốc `digital-audio/zap1.ogg`) |

### 2.4. Nhạc nền trận đấu — OpenGameArt (2 file, CC0) — THÊM NGÀY 2026-12-05

| File | Thời lượng | Nguồn / giấy phép | Dùng cho |
|---|---|---|---|
| `audio/music/music_battle_jrpg.ogg` | 113,67 s | OpenGameArt `JRPG Epic Rock Battle Theme #1` — HydroGene — **CC0 1.0** — https://opengameart.org/content/jrpg-epic-rock-battle-theme-1 — file gốc MP3 đã chuyển sang OGG Vorbis (ffmpeg, q5) để đồng nhất với pack | Nhạc trận đấu chính (rock, dồn dập) — loop |
| `audio/music/music_battle_cynic.ogg` | 92,08 s | OpenGameArt `Cynic Battle Loop` — cynicmusic / Ferk — **CC0 1.0** — https://opengameart.org/content/cynic-battle-loop — file gốc đã là OGG Vorbis, giữ nguyên | Nhạc trận đấu phương án 2 / nhạc boss — loop |

Lưu ý loop: cả 2 file đều là loop liền mạch theo mô tả của tác giả trên OpenGameArt; Muse 1 nghe thử điểm nối loop trong game trước khi chốt (nếu nghe thấy click ở điểm nối thì cắt/fade 50 ms ở đầu-cuối). Chưa kèm nhạc sảnh / nhạc thắng riêng — Daydream `Epic title` / `Victory fanfare` (xem `sounds.md` mục 6.1) vẫn là phương án dự phòng nếu cần thêm.

### 2.5. Tiếng nước — cast

Chiêu nước lúc cast không có file riêng: layer `spritepilot/spell-cast.ogg` + `proving-ground/skill_water_impact.ogg` (theo bảng ánh xạ trong `sounds.md`).

## 3. 2 ID VFX THIẾU ĐÃ CÓ FILE THẬT — PVFX Foundry (CC0) — CẬP NHẬT 2026-12-05

2 ID `water_projectile` / `light_projectile` trong file chiêu thức KHÔNG tồn tại trong repo
Sakuga — nhưng nay đã có file thật trong `content/assets/vfx/pvfx/` (xem chi tiết trong
`vfx/pvfx/README-PVFX.md`). Không còn ID nào thiếu trong pack.

| ID cũ trong file chiêu | File thật thay thế | Dùng cho |
|---|---|---|
| `water_projectile` | `vfx/pvfx/water-bolt-flight.png` (6 khung, loop 420 ms) + `vfx/pvfx/water-bolt-impact.png` (18 khung, 1.260 ms) | Keldeo AquaBolt, Totodile WaterGun, Vaporeon WaterGun |
| `light_projectile` | `vfx/pvfx/holy-lance-flight.png` (8 khung, loop 560 ms) + `vfx/pvfx/holy-lance-impact.png` (17 khung, 1.190 ms) | Dialga Breath, Eevee Swift (×3), Mew Psybeam |

**Nguồn và cách lấy:** PVFX Foundry 1.3.0, CC0 — xuất từ PVFX Studio
(https://pvfx.deimos.studio/, bản web của pack) ngày 2026-12-05, preset Phaser 3, tier Lit,
scale 1×, layout Packed; mỗi hiệu ứng kèm `.phaser.json` + `.manifest.json`. File zip gốc
PVFX-Foundry-1.3.0.zip (39 MB) trên itch.io (https://nerijs.itch.io/pvfx-foundry) KHÔNG tải
được bằng script lẫn trình duyệt tự động (nút Download mở popup/CDN bị chặn, thử nhiều lần
đều không bắt đầu truyền file) — nhưng Studio xuất đúng 2 hiệu ứng cần dùng nên không cần
tải cả pack. Đã cập nhật tên file thật vào 6 file chiêu: dialga, eevee, keldeo, mew,
totodile, vaporeon trong `content/skills/`.

**Lưu ý khác biệt duy nhất so với file Sakuga:** sheet PVFX là layout Packed (đã trim từng
frame) nên Muse 1 đọc rect từng frame trong `.phaser.json`, không cắt theo grid/cell;
`holy-lance-flight.png` là ảnh dọc 68×192, cần xoay 90° nếu chiêu bay ngang.

## 4. Nguồn nào tải thất bại

- **Không có nguồn nào tải thất bại hoàn toàn.** GitHub API (Sakuga), raw.githubusercontent.com, spritepilot.com, provingground.games, Open Game SFX Index đều tải được ngày 2026-12-05.
- **PVFX Foundry (itch.io): không tải được zip bằng script lẫn trình duyệt tự động** (popup/CDN bị chặn) — nhưng đã lấy được đúng 2 hiệu ứng cần dùng bằng cách xuất từ PVFX Studio (xem mục 3), nên không còn thiếu file nào.
- **GitHub API ghi (push) bị 403** như đã biết — pack này chỉ chuẩn bị trong workspace, **chưa đẩy lên GitHub** (việc đẩy là của agent chính qua trình duyệt).

## 5. Những gì đã cắt bớt

- **Không cắt bớt file VFX hay âm thanh nào.** Pack 40,8 MB < 50 MB nên giữ đủ.
- **Đã thu nhỏ atlas VFX 2048 px → 1024 px** (tỉ lệ 0,5, LANCZOS) để vừa ngân sách dung lượng và hợp mobile. File gốc 2048 px tổng 113,3 MB — nếu Muse 1 muốn chất lượng tối đa trên PC thì tải lại bản gốc từ repo Sakuga theo đúng đường dẫn `assets/<hệ>/<id>/<id>.png`.
- **Đã kèm nhạc nền trận đấu** (2 file, mục 2.4). Chưa kèm nhạc sảnh / nhạc thắng riêng và chưa kèm tiếng kêu Pokémon — xem dưới.
- **Không kèm tiếng kêu Pokémon** — không dùng âm thanh chính thức của Nintendo (xem `LICENSES.md`).
- **Không kèm file UI click** — bảng ánh xạ trong `sounds.md` không yêu cầu; cần thì lấy thêm từ Proving Ground (thư mục UI trong pack gốc) hoặc Kenney Interface Sounds.

## 6. Kiểm chứng đã làm

- Mọi file PNG đã kiểm tra bằng lệnh `file` (đều là PNG RGBA thật) và mở bằng PIL để đo kích thước; mọi file `.flipbook.json` đều parse được, có đủ `grid`/`cell`/`frames`.
- Mọi file OGG đã kiểm tra bằng `file` + `ffprobe` (đều là Ogg Vorbis thật, thời lượng đo được ghi trong bảng trên). 2 file nhạc nền thêm ngày 2026-12-05 cũng đã kiểm tra như vậy: `music_battle_jrpg.ogg` 113,67 s / 2,2 MB, `music_battle_cynic.ogg` 92,08 s / 1,9 MB.
- Không file nào lỗi/hỏng nên không cần tải lại.
- Tổng kiểm đếm: 49 PNG + 53 JSON VFX (45 Sakuga flipbook + 8 PVFX: 4 phaser + 4 manifest) + 36 OGG (34 SFX + 2 nhạc nền) + 1 LICENSE-Sakuga.md + 1 README-PVFX.md = 140 file trong `content/assets/` (cộng README.md + LICENSES.md = 142 file).

## 7. Ghi công (tóm tắt — xem đủ trong LICENSES.md)

- VFX Sakuga: **ghi công bắt buộc `@KanaWorks_AI`** (VFX: KanaWorks_AI), chỉ dùng khi tổng doanh thu năm dưới 1 triệu USD.
- SpritePilot / Proving Ground / Kenney (Open Game SFX Index): **CC0 — không bắt buộc ghi công**, nhưng nên ghi nguồn.
- Nhạc nền OpenGameArt (HydroGene, cynicmusic): **CC0 — không bắt buộc ghi công**, nhưng nên ghi nguồn.
