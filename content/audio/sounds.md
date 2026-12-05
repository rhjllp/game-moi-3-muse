# DANH SÁCH ÂM THANH — PokéArena 2D v17 (Muse 3)

File: `content/audio/sounds.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — CHƯA KIỂM TRA BẰNG TAI TRONG GAME** (chưa nghe thử từng file trong trận, chưa có file v17 để đối chiếu thời điểm phát).
Phạm vi: chỉ `content/` và `test/`, theo TASKS.md. Không sửa code chính, không sửa `design/`.

> CHƯA tải file âm thanh thực tế về repo trong lần bàn giao này. File dưới đây là danh mục đã kiểm chứng nguồn + giấy phép + thời lượng, kèm file đích cần tải/chọn. Muse 1 duyệt danh mục rồi mới tải.

## 0. Kết quả tìm kiếm nhanh — TikTok / Facebook / Google / GitHub

- **Google + GitHub: CÓ kết quả dùng được.** Các pack CC0 / MIT dưới đây đều mở trực tiếp trang nguồn ngày 2026-12-05.
- **TikTok: KHÔNG có asset tải về dùng được.** Kết quả chỉ là video AI tạo nội dung Pokémon, công cụ làm video ngắn, hướng dẫn After Effects. Dùng để tham khảo phong cách, không tải âm thanh / hiệu ứng từ TikTok về game.
- **Facebook: KHÔNG có asset tải về dùng được.** Tìm qua social search chỉ ra bài đăng cộng đồng / fan game, không có pack âm thanh có giấy phép rõ. Dùng để tham khảo cảm giác chiến đấu, không lấy file từ Facebook.
- **Kết luận:** nguồn tải chính vẫn là GitHub, itch.io, Kenney, OpenGameArt, SpritePilot, Proving Ground, Freesound (chỉ file CC0).

## 1. TOP PICK — TẢI TRƯỚC 4 PACK NÀY

### 1.1. SpritePilot — Magic Spell SFX — 16 tiếng phép — CC0 — ƯU TIÊN SỐ 1 CHO CHIÊU PHÉP
- Nguồn: https://spritepilot.com/free-game-assets/sound-effects/magic
- Giấy phép: **CC0** — dùng thương mại, sửa thoải mái, không cần ghi công.
- Định dạng: WAV / OGG / MP3 từng file, hoặc ZIP cả nhóm 3,6 MB; cả 150 tiếng là 44,5 MB.
- Danh sách đã kiểm chứng (thời lượng thật trên trang nguồn):
  - Spell cast — 1,32 s — whoosh + sparkle — dùng lúc bắt đầu mọi chiêu phép.
  - Fireball — 1,47 s — lửa gầm — chiêu lửa.
  - Ice — 1,48 s — vỡ tinh thể lạnh — chiêu băng.
  - Lightning — 2,5 s — xẹt điện + sấm — chiêu điện, cắt đuôi sấm nếu chiêu đánh liên tục.
  - Heal — 1,9 s — chuông ấm — hồi máu.
  - Teleport — 1,37 s — whoosh bay lên — dịch chuyển / né.
  - Potion — 1,94 s — sủi bọt — hồi phục / vật phẩm.
  - Portal — 3,53 s, loop — hum xoáy — cổng / triệu hồi, fade in/out, không cắt đột ngột.
  - Poison — 1,87 s — goo sủi — độc.
  - Wind spell — 1,49 s — gió xoáy — chiêu gió.
  - Earth spell — 1,52 s — đất rung, đá trồi — chiêu đất / đá.
  - Buff — 1,49 s — shimmer sáng đi lên — tăng sức mạnh.
  - Debuff — 1,5 s — shimmer tối đi xuống — giảm sức mạnh.
  - Curse — 2,47 s — thì thầm tối — nguyền / Dark.
  - Summon — 1,93 s — swell + burst — triệu hồi.
  - Magic shield — 1,86 s — khiên kính — khiên / đỡ.
- Quy tắc dùng của chính nguồn: 1 chiêu = 2 tiếng — `Spell cast` lúc bắt đầu + tiếng hệ lúc chạm. Buff/Debuff là cặp đối nhau, chỉ cần nghe hướng cao độ là biết buff hay debuff.

### 1.2. Proving Ground — Free SFX Pack Vol. 1 — 110 tiếng — CC0 — ƯU TIÊN SỐ 1 CHO ĐÁNH / VA CHẠM / THẮNG THUA
- Nguồn: https://provingground.games/store/free-sfx-pack-vol-1-110-game-sound-effects
- Giấy phép: **CC0 1.0** — thương mại thoải mái, không cần ghi công.
- Định dạng: WAV 44,1 kHz 16-bit + OGG, kèm CSV liệt kê từng file, đã normalize cùng peak.
- Nội dung dùng được ngay:
  - Combat 14: sword swing, hit/clang, axe, punch, kick, shield block, bow, arrow, dagger, hammer smash, parry, whip.
  - Magic 8: fireball cast + impact, ice, lightning, heal, teleport, shield, poison.
  - Impacts + explosions 8: nổ nhỏ/lớn, đá vỡ, kính vỡ, thùng vỡ, kim loại, body fall, debris.
  - Movement 8: jump, double jump, land nhẹ/nặng, dash, slide, ladder, water splash.
  - Characters + stings 5: hurt, death, enemy poof, game over, victory sting.
  - Retro 8-bit 10: coin, jump, hit, hurt, explosion, power-up, laser, blip, select, death.
  - UI 15 + Pickups 12: click, confirm, error, level up, power-up, health, XP orb.
- Lưu ý: tiếng làm bằng AI (Stable Audio 3) rồi cắt/normalize, nguồn tự ghi CC0. Dùng được, nhưng khi chọn file cuối nên nghe thử vì tiếng AI có thể lẫn tạp âm.

### 1.3. plinkfx (GitHub) — 274 tiếng dạng code — CC0 — DỰ PHÒNG LINH HOẠT NHẤT
- Nguồn: https://github.com/maximilianfeix/plinkfx
- Giấy phép: **CC0 1.0** cho tiếng; không có file âm thanh sẵn — mỗi tiếng là vài con số, player Web Audio 2,9 kB phát ra tiếng.
- Xuất file: `npx plinkfx export sfx/` → WAV 48 kHz mono; `--format both` → WAV + OGG (cần ffmpeg).
- Nhóm dùng được cho PokéArena:
  - Hits 20: hit, hit-heavy, punch, hurt, enemy-die, sword-hit, block, **crit**.
  - Explosions 10: explosion, explosion-big, explosion-retro, firework, implosion.
  - Power-ups 12: powerup, level-up, extra-life, shield-on, **heal**, charge-up.
  - Shots & lasers 21: laser, blaster, zap, pew, ricochet.
  - Magic 13: sparkle, spell-cast, **fireball, ice, teleport, harp, lightning**.
  - World 13: whoosh, swing, **splash, water-drop, wind, glass-break**, force-field (loop).
  - Jingles 11: victory, checkpoint, level-complete, game-over, achievement.
  - Alerts 13: low-health, heartbeat, countdown.
- Điểm mạnh: mỗi tiếng có 4 take, phát luân phiên nên đánh 100 lần không nghe lặp. Rất hợp game 1 file HTML vì không cần mang nhiều file nặng.

### 1.4. Kenney + Open Game SFX Index — 1.451 tiếng — CC0 — NỀN VA CHẠM / UI
- Nguồn: https://github.com/Mcamento8/open-game-sfx-index
- Giấy phép: **CC0 1.0** cho toàn bộ thư mục `audio/` (Kenney + OpenGameArt CC0 đã kiểm chứng từng file).
- Cách dùng: tải `index.json`, lọc theo tag, chỉ tải 1 file cần dùng.
- Pack chính:
  - Impact Sounds — 130 file OGG — đòn đánh, va chạm, thud.
  - Interface Sounds — 100 file OGG — tick / click UI.
  - Sci-Fi Sounds — 73 file OGG — laser / zap / scan (Psychic / Electric).
  - Digital Audio — 62 file OGG — laser / space / confirmation.
  - RPG Audio — 51 file OGG — bước chân / kim loại / vải.
  - Music Jingles — 85 file — fanfare thắng / level-up.
  - OGA 512 Retro SFX — 512 file — tiếng retro 8-bit.
  - OGA Hits & Punches — 37 file, OGA Battle — 4 file.
- Hạn chế: Kenney không có sẵn tiếng lửa cháy, nước phun, băng vỡ, hồi máu riêng theo hệ — phải layer với SpritePilot / Proving Ground.

## 2. BẢNG ÁNH XẠ ÂM THANH THEO TỪNG LOẠI TIẾNG TRONG GAME

Chuẩn file đích: **OGG, 44,1 / 48 kHz, peak dưới -1 dBTP, whoosh/impact khoảng -16 LUFS**. Đặt tên theo hook.

| Tiếng cần có | File đích gợi ý | Nguồn ưu tiên | Thời lượng đích |
|---|---|---|---|
| Đánh thường | `attack_hit.ogg` | Proving Ground Combat punch/hit + Kenney Impact | 0,15–0,30 s |
| Đánh thường trúng 3 lần → choáng | `stun.ogg` + `attack_hit.ogg` | plinkfx `crit` / Torpil stun stars (hình) + Proving Ground hit | 0,20 s |
| Chiêu lửa — cast | `skill_fire_cast.ogg` | SpritePilot Spell cast 1,32 s (cắt 0–0,3 s) | 0,15–0,30 s |
| Chiêu lửa — impact | `skill_fire_impact.ogg` | SpritePilot Fireball 1,47 s + Proving Ground explosion nhỏ | 0,30–0,50 s |
| Chiêu nước — cast/flight | `skill_water_cast.ogg` | plinkfx splash + Proving Ground water splash | 0,20–0,40 s |
| Chiêu nước — impact | `skill_water_impact.ogg` | Proving Ground water splash + Kenney Impact thud trầm | 0,35–0,60 s |
| Chiêu điện — cast | `skill_electric_cast.ogg` | SpritePilot Spell cast + plinkfx zap | 0,15–0,30 s |
| Chiêu điện — impact | `skill_electric_impact.ogg` | SpritePilot Lightning 2,5 s (cắt đoạn đầu) + Kenney Sci-Fi zap | 0,20–0,40 s |
| Chiêu băng — impact | `skill_ice_impact.ogg` | SpritePilot Ice 1,48 s + Kenney Impact glass | 0,30–0,60 s |
| Chiêu gió — flight | `skill_wind_flight.ogg` | SpritePilot Wind spell 1,49 s | 0,40–0,80 s |
| Chiêu đất/đá — impact | `skill_earth_impact.ogg` | SpritePilot Earth spell 1,52 s + Proving Ground rock crumble | 0,40–0,70 s |
| Chiêu bóng tối — cast/impact | `skill_dark_cast.ogg` / `skill_dark_impact.ogg` | SpritePilot Curse 2,47 s (cắt) + Debuff 1,5 s | 0,30–0,60 s |
| Chiêu tâm linh — cast/impact | `skill_psychic_cast.ogg` | SpritePilot Spell cast + Kenney Digital sparkle | 0,30–0,70 s |
| Khiên đỡ | `shield_block.ogg` | Proving Ground shield block + SpritePilot Magic shield 1,86 s | 0,20–0,40 s |
| Khiên vỡ | `shield_break.ogg` | Proving Ground glass break + Kenney Impact crash | 0,30–0,50 s |
| Lướt / nhảy | `dash.ogg` / `jump.ogg` | Proving Ground dash / jump + Kenney Interface whoosh | 0,15–0,30 s |
| Bị trúng đòn | `hurt.ogg` | Proving Ground hurt + Kenney Impact punch | 0,15–0,25 s |
| Chí mạng | `crit.ogg` | plinkfx `crit` + Proving Ground hit-heavy, hitstop 100 ms | 0,20–0,35 s |
| Trượt (Miss) | `miss_whoosh.ogg` — KHÔNG phát tiếng nổ | plinkfx whoosh / Qvantor whoosh CC0 | 0,20–0,40 s |
| Hồi máu | `heal.ogg` | SpritePilot Heal 1,9 s | 0,60–1,00 s |
| Buff | `buff.ogg` | SpritePilot Buff 1,49 s | 0,50–0,80 s |
| Debuff | `debuff.ogg` | SpritePilot Debuff 1,5 s | 0,50–0,80 s |
| Pokémon gục | `faint.ogg` | Proving Ground death / enemy poof + tone trầm xuống 0,8–1,0 s | 0,80–1,00 s |
| Thắng | `victory.ogg` | Proving Ground victory sting + Kenney Music Jingles | 1,0–2,0 s |
| Thua | `defeat.ogg` | Proving Ground game over sting | 1,0–2,0 s |
| Nhạc nền trận | `music_battle_jrpg.ogg` (113,67 s) hoặc `music_battle_cynic.ogg` (92,08 s) — ĐÃ TẢI, trong `content/assets/audio/music/` | OpenGameArt CC0, đã kiểm chứng ngày 2026-12-05 — xem `content/assets/README.md` mục 2.4 | loop 92–114 s |

## 3. NGUỒN KHÔNG ĐƯỢC DÙNG — CẢNH BÁO BẢN QUYỀN

- **Âm thanh Pokémon chính thức (Nintendo / Game Freak / The Pokémon Company): KHÔNG DÙNG.** Các nguồn sau chỉ để tham khảo, không tải về game:
  - KHInsider Pokémon SFX Gen 1 — 328 tiếng Game Boy — https://downloads.khinsider.com/game-soundtracks/album/pokemon-sfx-gen-1-attack-moves-rby — bản quyền Nintendo.
  - The Sounds Resource / SoundsVerse — tiếng Pokémon Red/Blue/Yellow — bản quyền Nintendo.
  - PokeRogue offline — 1.310 file `audio/battle_anims/` + ~1.200 tiếng kêu — tài sản game Pokémon, không phải CC0.
  - Eevee Expo Gen 4 SFX / nhạc battle — cần tài khoản, là asset fan game, không dùng cho game thương mại khi chưa đọc kỹ giấy phép từng pack.
  - Team Aqua's Asset Repo (GitHub Pawkkie) — ghi "free to use" cho ROM hack Gen 3, kèm credit — chỉ tham khảo, không tự ý lấy tiếng / sprite Pokémon gốc về game này khi chưa có quyết định của Muse 1 / John.
- **Sonniss GDC bundle: KHÔNG đưa vào game.** Sonniss cấm phát hành lại dưới dạng thư viện âm thanh và cấm dùng cho AI. Chỉ nghe tham khảo.
- **Freesound:** chỉ giữ file có badge **Creative Commons 0** trên trang riêng của file. Freesound trộn CC0 / CC-BY / CC Sampling+, không tải theo tên tìm kiếm.
- **TikTok / Facebook:** không có giấy phép tải về rõ ràng, không lấy file từ 2 nền tảng này.

## 4. CÁCH CHỌN FILE CUỐI (để Muse 1 duyệt)

1. Tải 4 pack Top Pick ở Mục 1, nghe thử từng file theo bảng Mục 2.
2. Mỗi chiêu chỉ giữ 2 file: 1 `cast` + 1 `impact`. File `impact` chung chỉ dùng cho đòn Normal / đánh thường.
3. Chuyển về OGG, normalize -16 LUFS, cắt đuôi thừa, đặt tên đúng hook trong bảng.
4. File âm thanh (khi có) đặt trong `content/audio/`, tên file rõ ràng, ví dụ `skill_fire_impact.ogg`.
5. Ghi nguồn + giấy phép từng file vào bảng này khi chốt — không ghi "đã xong" khi mới tải ZIP mà chưa chọn file.

## 5. PHẦN CHƯA HOÀN THÀNH

- [ ] Chưa tải file âm thanh thực tế về repo (ZIP chưa tải, file OGG chưa chọn).
- [ ] Chưa nghe thử từng file trong trận đấu thật (chưa có file v17).
- [x] Đã chọn + tải nhạc nền trận đấu: 2 loop CC0 trong `content/assets/audio/music/` (JRPG Epic Rock Battle 113,67 s + Cynic Battle Loop 92,08 s), ngày 2026-12-05. Chưa chọn nhạc sảnh / nhạc thắng riêng.
- [ ] Chưa có tiếng kêu riêng từng Pokémon — KHÔNG dùng tiếng kêu chính thức của Pokémon khi chưa có quyết định bản quyền.
- [ ] Chưa đối chiếu thời điểm phát tiếng với `impact_ms` trong file v17 (file v17 chưa có trong repo).

## 6. BỔ SUNG v2 — NHẠC NỀN + THÊM ÂM THANH (2026-12-05)

### 6.1. Nhạc nền — đã có lựa chọn, chưa chốt file cuối
| Dùng cho | Nguồn | Giấy phép | Ghi chú |
|---|---|---|---|
| Nhạc trận đấu | Daydream Free Game Music Pack — 40 track, 40 phút — `Fight loop` (trống dồn, bass méo, dây chém) 1:00 loop, `Random encounter` (battle loop nhanh) 1:00 loop | Royalty-free, dùng thương mại, ghi công được khuyến khích không bắt buộc; loop liền mạch, dùng WAV để loop không click | https://gen.daydream.live/free-game-music |
| Nhạc boss / chiêu cuối | Daydream `Final boss` — taiko + kèn đồng trầm + hợp xướng tối + dây nhanh, 1:00 loop; `Boss intro` — kèn đồng + timpani | Như trên | Cùng nguồn Daydream |
| Nhạc thắng | Daydream `Victory fanfare` — kèn đồng + timpani, 1:00; `Victory cue` | Như trên | Cùng nguồn Daydream |
| Nhạc sảnh / title | Daydream `Epic title` — dây trầm + kèn + chủ đề đi lên, 72 BPM, 1:00 loop | Như trên | Cùng nguồn Daydream |
| Nhạc trận đấu (phương án CC0) | OpenGameArt `JRPG Epic Rock Battle Theme #1` — HydroGene — 113,67 giây, CC0 | **CC0 1.0** | https://opengameart.org/content/jrpg-epic-rock-battle-theme-1 |
| Nhạc trận đấu (phương án CC0) | OpenGameArt `Cynic Battle Loop` — cynicmusic / Ferk — 92,08 giây, CC0 | **CC0 1.0** | https://opengameart.org/content/cynic-battle-loop |
| Nhạc nền chung | LotsOfSounds `Epic Game Music` — 3:11, MP3 | **CC0, không cần ghi công** | https://www.lotsofsounds.com/sounds/epic-game-music-fs-395435 |
| Nhạc nền (cần ghi công) | SoundImage Game Music Mega Pack — 1.400+ track OGG, loop và không loop | Miễn phí, **bắt buộc ghi công** | https://soundimage.org/ogg-game-music-mega-pack/ |

Lưu ý: pack nhạc Epic Fantasy 33 track trên Unity Asset Store (Francesco Pirrone) cho dùng thương mại nhưng đã đăng ký Content ID trên Meta/TikTok/YouTube — dùng trong game thì được, đăng video lên TikTok có thể bị Content ID đánh dấu. Ưu tiên Daydream + 2 loop CC0 trên OpenGameArt để tránh rắc rối này.

### 6.2. Thêm âm thanh — ParticleFX + Ember (chỉ tham khảo tiếng, chính là VFX)
- ParticleFX Studio — 1.220+ hiệu ứng, tải sprite sheet / GIF / APNG miễn phí, không cần tài khoản, dùng thương mại không cần ghi công (trừ vài hiệu ứng chứa sprite CC BY 4.0 của CodeManu — trang hiệu ứng đó sẽ ghi rõ). Có 50 hiệu ứng pixel-art (spell, nổ, lửa, băng, sét, slash, projectile, summon, reward, UI, weather) và hiệu ứng cartoon (nổ cel, khói, stun stars, manga impact frame). https://www.particlefx.studio/pixel-art và https://www.particlefx.studio/cartoon-fx
- Ember Flipbooks Lite (inkharbor, itch.io) — bản Lite miễn phí, 22 hiệu ứng: Blaze, Campfire, Fireball, Blast Shockwave, Arcane Burst, Charge Up, Heal Aura, Portal, Shield Bubble, Frost Nova, Ice Shatter, Lightning Arc/Strike, Poison Cloud, Water Splash, Ground Slam, Magic Sparkles. Frame 256×256, 30 fps. Bản đầy đủ 4,99 USD — chỉ dùng bản Lite miễn phí khi chưa có quyết định mua.

### 6.3. Quy tắc layer âm thanh cho skill dài / lộng lẫy (v2)
Mỗi chiêu mạnh / chiêu cuối dùng 4 lớp tiếng, phát lệch nhau 80–150 ms để không bị dồn thành 1 tiếng ồn:
1. `charge` — riser đi lên (SpritePilot Spell cast / plinkfx charge-up).
2. `flight` — whoosh theo hệ (lửa gầm / nước rush / điện zap / gió xoáy).
3. `impact` — nổ chính + tiếng hệ (Fireball / Lightning / Ice / Earth).
4. `aftermath` — đuôi vang: crackle lửa, bọt nước, sấm rền, shimmer phép — fade out 0,4–0,8 s, không cắt đột ngột.
- Chiêu cuối thêm lớp 5: `sting` ngắn (victory sting / brass hit) đúng frame nổ lớn nhất, chỉ 0,3 s.
