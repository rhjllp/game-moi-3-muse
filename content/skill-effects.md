# HIỆU ỨNG CHIÊU THỨC — 18 Pokémon × 5 chiêu — PokéArena 2D v17 (Muse 3)

File: `content/skill-effects.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — CHƯA KIỂM TRA TRONG GAME** (chưa có file v17 để đối chiếu, chưa test tay).
Phạm vi: chỉ `content/` và `test/`, theo TASKS.md. Muse 3 làm âm thanh + số liệu/cảm giác của chiêu, KHÔNG vẽ lại hình (hình là việc Muse 2).

## 0. ĐỌC TRƯỚC KHI DÙNG BẢNG NÀY

- **Danh sách chiêu lấy từ BRIEF.md v2 trong repo** `rhjllp/game-moi-3-muse`. Mỗi Pokémon có 5 tên chiêu trong BRIEF; BRIEF ghi "1 đánh thường + 4 chiêu" nhưng không ghi rõ tên nào là đánh thường. Bảng dưới giữ nguyên thứ tự trong BRIEF, ghi Slot 1–5, và ghi rõ: **chưa rõ chiêu nào là đánh thường — cần đối chiếu file v17.**
- **Sát thương / cooldown / tầm: CHƯA CÓ DỮ LIỆU V17 — KHÔNG ĐƯỢC COI LÀ SỐ THẬT.** File gốc `Poke_Arena_2D_v17.html` chưa có trong repo (Việc 0 của Muse 1). Trong bảng, 3 cột này ghi `—` (chưa kiểm chứng). Chỉ có 3 số đã biết từ BRIEF:
  - HP thật: 400 cho hầu hết, Steelix 520, Gyarados 460.
  - Chiêu cuối cooldown 18 giây.
  - Đánh thường trúng 3 lần liên tiếp gây choáng đối thủ 1 giây.
- **Thời lượng và `impact_ms` trong bảng là ĐỀ XUẤT THIẾT KẾ của Muse 3** (theo mẫu 4 pha: wind-up → bay → va chạm → hồi phục), chưa phải số trong code v17. Khi file v17 vào repo, phải đối chiếu và sửa bảng này.
- Tốc độ (spd) lấy từ BRIEF, dùng để ước lượng nhịp ra chiêu, không phải thời lượng chiêu.

## 1. TOP PICK VFX — CHỌN SKILL ĐẸP NHẤT

### 1.1. KanaWorks SAKUGA VFX — 90 hiệu ứng anime vẽ tay — ĐẸP NHẤT CHO POKÉARENA, ƯU TIÊN SỐ 1
- Nguồn: https://github.com/kanaworksai-hue/kanaworks-sakuga-vfx — xem trước: https://kanaworksai-hue.github.io/kanaworks-sakuga-vfx/
- Giấy phép: **miễn phí, dùng thương mại cho cá nhân / công ty dưới 1 triệu USD doanh thu/năm, BẮT BUỘC ghi công `@KanaWorks_AI`**; code MIT. Đọc `LICENSE.md` trong repo trước khi dùng.
- Định dạng: PNG atlas 2048 px (bản 1024 px nữa) + `.flipbook.json` (grid, frame count, fps, loop, pivot). Có bản additive trên nền đen. Có package Unity 6 URP, addon Godot 4, web player 4 KB (PixiJS / Phaser 3 / Three.js).
- Vì sao đẹp nhất cho game này: phong cách anime vẽ tay (sakuga) — đúng kiểu chiêu Pokémon đánh thời gian thực: nét đậm, hình khối rõ, timing gắt. Có sẵn công thức ghép `charge → projectile → impact` thành 1 chiêu chỉ bằng 1 lệnh gọi.
- Hiệu ứng dùng nhiều nhất (đã kiểm chứng tên ID trên trang nguồn):
  - Lửa: `fire_projectile_01` (40 frame, loop), `fire_impact_01` (64 frame), `fire_charge_01`, `fire_aura_01`, `fire_slash_01`, `fire_shield_01`.
  - Nước: `water_column_01` (56 frame), `water_impact_01` (45 frame), `water_charge_01`, `water_slash_01`, `water_shield_01`.
  - Sét: `thunder_strike_01` (56 frame), `thunder_impact_01` (64 frame), `thunder_charge_01`, `thunder_slash_01`.
  - Băng: `ice_projectile_01` (40 frame, loop), `ice_impact_01` (64 frame), `ice_charge_01`, `ice_slash_01`.
  - Gió: `wind_vortex_01` (64 frame), `wind_impact_01` (41 frame), `wind_charge_01`, `wind_slash_01`.
  - Đá/đất: `rock_column_01` (56 frame), `rock_impact_01` (64 frame), `rock_charge_01`, `rock_slash_01`.
  - Bóng tối: `dark_projectile_01` (40 frame, loop), `dark_impact_01` (64 frame), `dark_charge_01`, `dark_aura_01`, `dark_slash_01`, `dark_shield_01`.
  - Ánh sáng/thánh: `light_column_01` (56 frame), `light_impact_01` (64 frame), `light_charge_01`, `light_slash_01`.
  - Độc: `poison_projectile_01`, `poison_impact_01`, `poison_charge_01`.
- Lưu ý mobile: atlas 2048 px là quá nặng cho 1 chiêu trên điện thoại — khi gộp vào file HTML 1 file, Muse 1 cần dùng bản 1024 px hoặc 512 px, và chỉ lấy hiệu ứng đã chọn, không lấy cả 90 hiệu ứng.

### 1.2. PVFX Foundry — 353 hiệu ứng pixel-art — CC0 — DỰ PHÒNG SỐ 1
- Nguồn: https://nerijs.itch.io/pvfx-foundry
- Giấy phép: **CC0 1.0** — thương mại thoải mái, không bắt buộc ghi công.
- Dùng khi: cần phong cách pixel khớp v17, hoặc cần chuỗi `cast → flight → impact → status` có sẵn `impact_ms` trong JSON. Hiệu ứng: fire breath, fireball, ice shatter, thunderclap, water jet, tornado, holy heal, shadow burst, buff/debuff arrows, crit hit, shockwave, ground slam.

### 1.3. Vinish.dev Free VFX — 34 nhóm — CC BY 4.0 — DỰ PHÒNG SỐ 2
- Nguồn: https://vinish.dev/free-vfx
- Giấy phép: **CC BY 4.0** — dùng thương mại được, **bắt buộc ghi công** `VFX by vinish.dev`.
- Định dạng: mỗi hiệu ứng 64 frame, lưới 8×8, 30 fps, PNG trong suốt, kèm `.json` (frames, fps, loop, blending), 3 cỡ 2048 / 1024 / 512 px. Dùng bản 512 px cho mobile.
- Dùng khi: cần hiệu ứng 30 fps mượt (nổ, lửa, khói, tia lửa, khiên, nước, portal, beam, băng, độc, teleport, projectile) mà Sakuga / PVFX chưa có đúng dạng.

### 1.4. pixelfx (GitHub) — 244 hiệu ứng bằng code — MIT — DỰ PHÒNG LINH HOẠT
- Nguồn: https://github.com/patch-gg/pixelfx
- Giấy phép: **MIT** (trừ font Patch Pixel trong `gallery/fonts`, không đóng gói font này).
- Dùng khi: cần đổi màu hiệu ứng theo hệ (lửa xanh, nước tím) mà không vẽ lại, hoặc xuất sprite sheet bằng `node tools/render.mjs <tên> --sheet`.

## 2. CHUẨN TIMING DÙNG CHUNG (ĐỀ XUẤT)

| Loại chiêu | Tổng thời lượng đề xuất | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Hồi phục |
|---|---|---|---|---|---|
| Đánh thường / Slot 1 | 0,70 s | 0,15 s | 0,10 s | 250 ms | 0,20 s |
| Chiêu tầm trung / Slot 2–3 | 1,10 s | 0,20 s | 0,25 s | 450 ms | 0,30 s |
| Chiêu mạnh / Slot 4 | 1,40 s | 0,30 s | 0,30 s | 600 ms | 0,30 s |
| Chiêu cuối / Slot 5 | 1,70 s | 0,30 s | 0,35 s | 650 ms | 0,40 s |

- Sát thương đăng ký đúng lúc `impact_ms`, không phải lúc bấm nút.
- Chí mạng: impact lớn 1,3–1,5 lần + flash trắng + hitstop 100–120 ms + tiếng `crit` thêm lớp cao.
- Trượt: chỉ whoosh + chữ MISS, KHÔNG phát tiếng nổ.
- Gục: 0,8–1,0 s ngã/mờ xám + tone trầm xuống, không dùng tiếng nổ lớn.
- Hiệu ứng không che Pokémon quá 0,35 s; chiêu mạnh tối đa 128–192 px trên mobile.

## 3. BẢNG 18 POKÉMON × 5 CHIÊU

Cột "VFX" ghi hiệu ứng Sakuga ưu tiên; cột "Âm thanh" ghi file đích trong `content/audio/sounds.md`. Cột "Sát thương / Cooldown / Tầm" ghi `—` = chưa có dữ liệu v17.

### 3.1. Charizard — Lửa — spd 260 — HP 400
| Slot | Chiêu | VFX (Sakuga) | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Ember | `fire_projectile_01` + `fire_impact_01` nhỏ | fire cast + fireball impact | 0,70 s | 250 ms | — / — / — |
| 2 | Flame | `fire_charge_01` + `fire_impact_01` | fire cast + fireball impact | 1,10 s | 450 ms | — / — / — |
| 3 | Blitz | `fire_slash_01` + `fire_impact_02` | whoosh + fire impact | 1,10 s | 450 ms | — / — / — |
| 4 | Pillar | `fire_charge_01` + `light_column_01` đổi màu lửa | fire roar + explosion nhỏ | 1,40 s | 600 ms | — / — / — |
| 5 | Meteor | `fire_impact_01` lớn + `rock_impact_01` | fireball impact lớn + explosion lớn | 1,70 s | 650 ms | — / 18 s (chiêu cuối, theo BRIEF) / — |

### 3.2. Dialga — Thép/Rồng — spd 240 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Breath | `light_projectile` kiểu Sakuga + `wind_impact_01` | spell cast + whoosh | 0,70 s | 250 ms | — / — / — |
| 2 | Roar | `thunder_impact_01` + shockwave | roar trầm + impact | 1,10 s | 450 ms | — / — / — |
| 3 | Warp | `dark_projectile_01` + teleport | teleport 1,37 s | 1,10 s | 450 ms | — / — / — |
| 4 | Thunder | `thunder_strike_01` | lightning 2,5 s (cắt) | 1,40 s | 600 ms | — / — / — |
| 5 | Time | `light_column_01` + `light_impact_01` lớn | spell cast + summon | 1,70 s | 650 ms | — / 18 s / — |

### 3.3. Infernape — Lửa/Đánh — spd 300 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Punch | `fire_slash_01` nhỏ | punch + hit | 0,70 s | 250 ms | — / — / — |
| 2 | Wheel | `fire_projectile_01` vòng lửa | fire cast + whoosh | 1,10 s | 450 ms | — / — / — |
| 3 | Combat | `fire_slash_01` ×2 | punch ×2 | 1,10 s | 450 ms | — / — / — |
| 4 | FirePunch | `fire_charge_01` + `fire_impact_01` | fire impact + punch nặng | 1,40 s | 600 ms | — / — / — |
| 5 | Phoenix | `fire_impact_01` lớn + `fire_aura_01` | fireball impact lớn + victory sting nhẹ | 1,70 s | 650 ms | — / 18 s / — |

### 3.4. Steelix — Thép/Đất — spd 200 — HP 520
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | IronTail | `rock_slash_01` | impact metal + thud | 0,70 s | 250 ms | — / — / — |
| 2 | Slide | `rock_impact_01` + dust | whoosh nặng + thud | 1,10 s | 450 ms | — / — / — |
| 3 | Quake | `rock_column_01` + `earth` (SpritePilot Earth 1,52 s) | earth impact + rock crumble | 1,10 s | 450 ms | — / — / — |
| 4 | Defense | `rock_shield_01` | magic shield 1,86 s | 1,40 s | 600 ms | — / — / — |
| 5 | Edge | `rock_impact_01` lớn + `light_slash_01` | explosion + metal clang | 1,70 s | 650 ms | — / 18 s / — |

### 3.5. Gyarados — Nước/Bay — spd 240 — HP 460
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | AquaTail | `water_slash_01` | splash + thud | 0,70 s | 250 ms | — / — / — |
| 2 | HydroPump | `water_column_01` | water rush + splash lớn | 1,10 s | 450 ms | — / — / — |
| 3 | TidalWave | `water_impact_01` lớn + `water_column_02` | splash lớn + boom trầm | 1,40 s | 600 ms | — / — / — |
| 4 | Whirlpool | `wind_vortex_01` đổi màu nước + `water_impact_01` | wind spell + splash | 1,40 s | 600 ms | — / — / — |
| 5 | Tsunami | `water_column_01` lớn + `water_impact_01` lớn | splash lớn + explosion nhỏ | 1,70 s | 650 ms | — / 18 s / — |

### 3.6. Keldeo — Nước/Đánh — spd 300 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | AquaBolt | `water_projectile` (Sakuga water) | water cast + splash | 0,70 s | 250 ms | — / — / — |
| 2 | Bubble | `water_impact_01` nhỏ + bubble | bubble + splash nhẹ | 1,10 s | 450 ms | — / — / — |
| 3 | AquaJet | `water_slash_01` + dash | whoosh nước + splash | 1,10 s | 450 ms | — / — / — |
| 4 | Sword | `light_slash_01` + `water_slash_01` | sword swing + splash | 1,40 s | 600 ms | — / — / — |
| 5 | Barrage | `water_impact_01` ×3 nhịp | splash ×3 | 1,70 s | 650 ms | — / 18 s / — |

### 3.7. Zeraora — Điện — spd 320 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Fists | `thunder_slash_01` nhỏ | punch + zap nhẹ | 0,70 s | 250 ms | — / — / — |
| 2 | VoltDash | `thunder_charge_01` + dash | zap + whoosh | 1,10 s | 450 ms | — / — / — |
| 3 | Chain | `thunder_impact_01` + chain lightning (PVFX) | lightning | 1,10 s | 450 ms | — / — / — |
| 4 | Field | `thunder_aura_01` (loop) | electric hum + zap | 1,40 s | 600 ms | — / — / — |
| 5 | Storm | `thunder_strike_01` lớn + `thunder_impact_01` lớn | lightning 2,5 s + thunder | 1,70 s | 650 ms | — / 18 s / — |

### 3.8. Suicune — Nước/Băng — spd 300 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | WaterPulse | `water_impact_01` nhỏ | splash | 0,70 s | 250 ms | — / — / — |
| 2 | IceBeam | `ice_projectile_01` | ice 1,48 s | 1,10 s | 450 ms | — / — / — |
| 3 | Blizzard | `ice_impact_01` lớn + `wind_vortex_01` | ice + wind spell | 1,40 s | 600 ms | — / — / — |
| 4 | IceSpikes | `ice_charge_01` + `ice_impact_02` | ice crack + glass | 1,40 s | 600 ms | — / — / — |
| 5 | Nova | `light_impact_01` lớn + `ice_impact_01` | spell cast + ice lớn | 1,70 s | 650 ms | — / 18 s / — |

### 3.9. Mew — Tâm linh — spd 310 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Psyshock | `light_slash_01` nhỏ | spell cast + zap nhẹ | 0,70 s | 250 ms | — / — / — |
| 2 | Psybeam | `light_projectile` (Sakuga light) | spell cast + laser nhẹ | 1,10 s | 450 ms | — / — / — |
| 3 | Teleport | `dark_projectile_01` + blink | teleport 1,37 s | 1,10 s | 450 ms | — / — / — |
| 4 | Barrier | `light_shield_01` | magic shield 1,86 s | 1,40 s | 600 ms | — / — / — |
| 5 | Psystrike | `light_column_01` lớn + `light_impact_01` | spell cast + summon | 1,70 s | 650 ms | — / 18 s / — |

### 3.10. Ponyta — Lửa — spd 290 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Stomp | `fire_slash_01` nhỏ + dust | thud + fire nhẹ | 0,70 s | 250 ms | — / — / — |
| 2 | Charge | `fire_charge_01` + dash | whoosh + fire cast | 1,10 s | 450 ms | — / — / — |
| 3 | FireSpin | `fire_projectile_01` xoáy | fire whoosh | 1,10 s | 450 ms | — / — / — |
| 4 | Inferno | `fire_impact_01` lớn | fireball impact lớn | 1,40 s | 600 ms | — / — / — |
| 5 | Stampede | `fire_impact_01` + `rock_impact_01` | fire + thud nặng | 1,70 s | 650 ms | — / 18 s / — |

### 3.11. Eevee — Thường — spd 310 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Tackle | dash + hit spark (PVFX) | punch + thud | 0,70 s | 250 ms | — / — / — |
| 2 | Quick | slash nhanh (PVFX quickdraw) | whoosh + hit | 1,10 s | 450 ms | — / — / — |
| 3 | Swift | `light_projectile` nhỏ ×3 | spell cast + hit ×3 | 1,10 s | 450 ms | — / — / — |
| 4 | Helping | `light_aura_01` (buff) | buff 1,49 s | 1,40 s | 600 ms | — / — / — |
| 5 | Last | `light_impact_01` lớn | impact lớn + crit | 1,70 s | 650 ms | — / 18 s / — |

### 3.12. Darkrai — Bóng tối — spd 290 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | DarkPulse | `dark_projectile_01` | curse (cắt) + whoosh | 0,70 s | 250 ms | — / — / — |
| 2 | ShadowBall | `dark_projectile_02` | dark cast + impact | 1,10 s | 450 ms | — / — / — |
| 3 | DarkVoid | `dark_aura_01` (loop) + `dark_impact_01` | debuff 1,5 s | 1,10 s | 450 ms | — / — / — |
| 4 | Nightmare | `dark_charge_01` + `dark_impact_02` | curse 2,47 s (cắt) | 1,40 s | 600 ms | — / — / — |
| 5 | Eclipse | `dark_impact_01` lớn + `light_impact_01` | summon + dark impact lớn | 1,70 s | 650 ms | — / 18 s / — |

### 3.13. Vaporeon — Nước — spd 280 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | WaterGun | `water_projectile` | water cast + splash | 0,70 s | 250 ms | — / — / — |
| 2 | HydroPump | `water_column_01` | water rush + splash lớn | 1,10 s | 450 ms | — / — / — |
| 3 | MuddyWater | `water_impact_01` + `rock_impact_01` | splash + earth | 1,10 s | 450 ms | — / — / — |
| 4 | AquaRing | `water_shield_01` (loop hồi) | heal 1,9 s (cắt) | 1,40 s | 600 ms | — / — / — |
| 5 | Surf | `water_column_01` lớn + `water_impact_01` lớn | splash lớn + boom trầm | 1,70 s | 650 ms | — / 18 s / — |

### 3.14. Umbreon — Bóng tối — spd 290 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Bite | `dark_slash_01` nhỏ | bite + thud | 0,70 s | 250 ms | — / — / — |
| 2 | Pursuit | `dark_projectile_01` + dash | whoosh + dark impact | 1,10 s | 450 ms | — / — / — |
| 3 | ShadowBall | `dark_projectile_02` | dark cast + impact | 1,10 s | 450 ms | — / — / — |
| 4 | MeanLook | `dark_aura_01` | debuff 1,5 s | 1,40 s | 600 ms | — / — / — |
| 5 | Moonblast | `light_impact_01` lớn + `dark_impact_01` | spell cast + impact lớn | 1,70 s | 650 ms | — / 18 s / — |

### 3.15. Haunter — Ma/Bóng tối — spd 270 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | NightShade | `dark_projectile_01` | curse (cắt) | 0,70 s | 250 ms | — / — / — |
| 2 | Hex | `dark_impact_01` nhỏ + `poison_impact_01` | debuff + impact | 1,10 s | 450 ms | — / — / — |
| 3 | Sneak | `dark_slash_01` + blink | whoosh + hit | 1,10 s | 450 ms | — / — / — |
| 4 | DreamEater | `dark_aura_01` + `light_impact_01` nhỏ | curse + heal nhẹ | 1,40 s | 600 ms | — / — / — |
| 5 | Destiny | `dark_impact_01` lớn + `light_column_01` | summon + dark impact lớn | 1,70 s | 650 ms | — / 18 s / — |

### 3.16. Cyndaquil — Lửa — spd 280 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Tackle | dash + hit spark | punch + thud | 0,70 s | 250 ms | — / — / — |
| 2 | Ember | `fire_projectile_01` nhỏ | fire cast + impact nhỏ | 1,10 s | 450 ms | — / — / — |
| 3 | Wheel | `fire_projectile_01` vòng lửa | fire whoosh | 1,10 s | 450 ms | — / — / — |
| 4 | Eruption | `fire_impact_01` + `rock_column_01` | fireball impact + earth | 1,40 s | 600 ms | — / — / — |
| 5 | Overheat | `fire_impact_01` lớn + `fire_aura_01` | fireball impact lớn | 1,70 s | 650 ms | — / 18 s / — |

### 3.17. Totodile — Nước — spd 280 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Bite | `water_slash_01` nhỏ | bite + splash nhẹ | 0,70 s | 250 ms | — / — / — |
| 2 | WaterGun | `water_projectile` | water cast + splash | 1,10 s | 450 ms | — / — / — |
| 3 | Crunch | `water_slash_01` + `rock_slash_01` | crunch + thud | 1,10 s | 450 ms | — / — / — |
| 4 | AquaTail | `water_slash_01` lớn | splash + thud | 1,40 s | 600 ms | — / — / — |
| 5 | HydroPump | `water_column_01` lớn | water rush + splash lớn | 1,70 s | 650 ms | — / 18 s / — |

### 3.18. Zekrom — Điện/Rồng — spd 270 — HP 400
| Slot | Chiêu | VFX | Âm thanh | Thời lượng ĐX | impact_ms ĐX | Sát thương / Cooldown / Tầm |
|---|---|---|---|---|---|---|
| 1 | Claw | `thunder_slash_01` nhỏ | slash + zap nhẹ | 0,70 s | 250 ms | — / — / — |
| 2 | BoltFang | `thunder_charge_01` + bite | zap + thud | 1,10 s | 450 ms | — / — / — |
| 3 | Charge | `thunder_aura_01` (tụ điện) | charge-up + zap | 1,10 s | 450 ms | — / — / — |
| 4 | Pulse | `thunder_impact_01` + `light_impact_01` | lightning | 1,40 s | 600 ms | — / — / — |
| 5 | FusionBolt | `thunder_strike_01` lớn + `fire_impact_01` | lightning 2,5 s + fire impact | 1,70 s | 650 ms | — / 18 s / — |

## 4. HIỆU ỨNG DÙNG CHUNG (KHÔNG THEO CHIÊU)

| Tình huống | VFX | Âm thanh | Thời lượng |
|---|---|---|---|
| Đánh thường trúng | PVFX hit spark | Proving Ground punch/hit | 0,25 s |
| Chí mạng | Sakuga impact lớn 1,4× + flash trắng | plinkfx crit | hitstop 100–120 ms |
| Trượt | Không có impact, chỉ whoosh bay qua | miss_whoosh, không tiếng nổ | 0,30 s |
| Khiên đỡ | Sakuga `*_shield_01` theo hệ | SpritePilot Magic shield 1,86 s | 0,40 s |
| Khiên vỡ | PVFX shield shatter | Proving Ground glass break | 0,40 s |
| Choáng (đánh thường ×3) | Torpil stun stars / PVFX confused | stun + hit | 1,00 s |
| Bị trúng đòn | Rung địch 6–10 px + nhấp nháy trắng | Proving Ground hurt | 0,25 s |
| Gục | Mờ xám + ngã | Proving Ground death + tone trầm | 0,80–1,00 s |
| Thắng / thua | Light column / dark aura | victory / game over sting | 1,00–2,00 s |

## 5. PHẦN CHƯA HOÀN THÀNH — PHẢI ĐỐI CHIẾU KHI CÓ FILE V17

- [ ] Sát thương, cooldown (trừ chiêu cuối 18 s), tầm của 90 chiêu — chưa có dữ liệu v17, bảng đang ghi `—`.
- [ ] Chiêu nào là đánh thường trong 5 tên của mỗi con — chưa rõ, cần đối chiếu code v17.
- [ ] File VFX / âm thanh thực tế chưa tải về repo; tên ID Sakuga / PVFX / Vinish trong bảng là tên đã kiểm chứng trên trang nguồn, chưa phải file đã có trong `content/audio/`.
- [ ] Chưa test đồng bộ âm thanh + hình ảnh trong trận thật; chưa test hiệu năng atlas 2048 px trên điện thoại — Muse 1 cần dùng bản 1024 / 512 px.
- [ ] Các file còn lại của Việc 3 chưa làm trong lần này: `content/unlock.md`, `content/balance.md`, `content/bot-difficulty.md`, `content/lobby-copy.md`, `test/checklist.md`, `test/bugs.md`.
- [ ] Ghi công bắt buộc: Sakuga — `@KanaWorks_AI`; Vinish — `VFX by vinish.dev (CC BY 4.0)`; PVFX — CC0 không bắt buộc nhưng nên ghi; SpritePilot / Proving Ground / plinkfx / Kenney — CC0 không bắt buộc.

## 6. PHIÊN BẢN LỘNG LẪY v2 — SKILL DÀI HƠN, NHIỀU LỚP HƠN (2026-12-05)

Theo yêu cầu của John: skill dài hơn và lộng lẫy hơn. Bản v2 KHÔNG thay bảng ở Mục 3 — bảng đó giữ nguyên làm bản chuẩn nhanh. Bản v2 là lớp phủ "grand" cho chiêu mạnh (Slot 4) và chiêu cuối (Slot 5), và là công thức chung để Muse 1 nâng cấp bất kỳ chiêu nào.

### 6.1. Chuẩn thời gian v2 (dài hơn v1)

| Loại chiêu | v1 | v2 lộng lẫy | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Nổ lan + aftermath |
|---|---|---|---|---|---|
| Đánh thường / Slot 1 | 0,70 s | **0,90 s** | 0,20 s | 0,15 s | 350 ms | 0,35 s tàn lửa/bọt |
| Chiêu tầm trung / Slot 2–3 | 1,10 s | **1,50 s** | 0,30 s | 0,35 s | 650 ms | 0,50 s |
| Chiêu mạnh / Slot 4 | 1,40 s | **2,00 s** | 0,45 s | 0,45 s | 900 ms | 0,65 s |
| Chiêu cuối / Slot 5 | 1,70 s | **2,80 s** | 0,60 s | 0,60 s | 1.200 ms | 1,00 s hào quang tan dần |

Cảnh báo nhịp game: chiêu cuối 2,8 s chỉ dùng khi đối thủ đang choáng / bị khóa, hoặc khi chiêu cuối có siêu giáp (không bị ngắt). Nếu trận đấu thời gian thực bị chậm vì chiêu dài, Muse 1 được phép cắt aftermath về 0,5 s mà vẫn giữ đủ 5 lớp.

### 6.2. Công thức 5 lớp cho mọi chiêu lộng lẫy

Mỗi chiêu v2 xếp 5 lớp, phát theo thứ tự, không phát cùng lúc:

1. **Lớp Aura (nền):** Sakuga `*_aura_01` loop quanh Pokémon dùng chiêu, 0,3–0,6 s. Màu theo hệ. Âm thanh: `charge` riser.
2. **Lớp Charge (tụ lực):** Sakuga `*_charge_01` tại tay/miệng/pháo, to dần, kèm rung nhẹ Pokémon 2–3 px. Âm thanh: riser lên cao + sparkle.
3. **Lớp Projectile / Column (bay):** Sakuga `*_projectile_01` loop bay, hoặc `*_column_01` mọc từ đất. Để lại vệt. Âm thanh: whoosh theo hệ.
4. **Lớp Impact (nổ chính):** Sakuga `*_impact_01` 64 frame + Vinish overlay 30 fps (nổ/khói/tia lửa) + flash trắng 1–2 frame + hitstop 100–120 ms (chiêu cuối 150 ms) + rung màn hình 120 ms. Âm thanh: impact + tiếng hệ + `sting` ngắn.
5. **Lớp Aftermath (tàn dư):** khói/bọt/tàn lửa/tuyết rơi 0,5–1,0 s, hào quang mờ dần, số sát thương bay lên, HP tụt mượt. Âm thanh: đuôi vang fade out, không cắt đột ngột.

Quy tắc lộng lẫy mà không rối: tối đa 2 lớp lớn cùng lúc trên màn hình; lớp 4 (impact) là lớp duy nhất được phép che 70% thân địch, các lớp khác chỉ viền ngoài; luôn giữ thanh HP và tên Pokémon nhìn thấy được.

### 6.3. 6 chiêu cuối mẫu — bản lộng lẫy đầy đủ (v2)

#### A. Charizard — Meteor — Lửa — 2,80 s
- Pha 1 Aura (0–600 ms): `fire_aura_01` quanh Charizard, cánh xòe, tiếng charge riser.
- Pha 2 Charge (600–1.200 ms): `fire_charge_01` tụ ở miệng, quả cầu lửa to dần, màn hình tối viền đỏ nhẹ.
- Pha 3 Bay (1.200–1.600 ms): thiên thạch lửa `fire_projectile_01` lớn rơi chéo từ trên xuống, kèm `rock_impact_01` nhỏ, tiếng fire roar.
- Pha 4 Impact (1.600 ms, `impact_ms` = 1.600): `fire_impact_01` 64 frame + Vinish explosion overlay + flash trắng + hitstop 150 ms + rung màn hình. Tiếng: fireball impact lớn + explosion lớn + sting brass.
- Pha 5 Aftermath (1.600–2.800 ms): lửa lan mặt đất `fire wall` (PVFX) + tàn lửa bay + khói, tiếng crackle fade out.

#### B. Gyarados — Tsunami — Nước — 2,80 s
- Pha 1 Aura (0–600 ms): `water_aura_01`, sóng cuộn quanh thân.
- Pha 2 Charge (600–1.200 ms): `water_charge_01`, nước xoáy tụ ở miệng.
- Pha 3 Bay (1.200–1.600 ms): sóng thần `water_column_01` lớn tràn ngang sân, tiếng water rush.
- Pha 4 Impact (1.600 ms): `water_impact_01` lớn + Vinish water splash overlay + flash trắng + hitstop 150 ms. Tiếng: splash lớn + boom trầm + sting.
- Pha 5 Aftermath (1.600–2.800 ms): bọt nước + sóng rút, tiếng bubble fade out.

#### C. Zeraora — Storm — Điện — 2,80 s
- Pha 1 Aura (0–600 ms): `thunder_aura_01` loop, tia điện chạy quanh người.
- Pha 2 Charge (600–1.200 ms): `thunder_charge_01`, điện tụ ở tay.
- Pha 3 Bay (1.200–1.600 ms): `thunder_strike_01` đánh từ trời xuống 3 nhịp, tiếng zap ×3.
- Pha 4 Impact (1.600 ms): `thunder_impact_01` lớn + Vinish lightning overlay + flash trắng. Tiếng: Lightning 2,5 s (cắt đuôi sấm nếu đánh liên tục) + thunder.
- Pha 5 Aftermath (1.600–2.800 ms): tia điện nhỏ lan trên mặt đất, tiếng crackle điện fade out.

#### D. Suicune — Nova — Nước/Băng — 2,80 s
- Pha 1 Aura (0–600 ms): `ice_aura_01` + `water_aura_01`, hơi lạnh tỏa ra.
- Pha 2 Charge (600–1.200 ms): `ice_charge_01`, tinh thể băng tụ trước mặt.
- Pha 3 Bay (1.200–1.600 ms): `ice_projectile_01` lớn bay + `light_column_01`, tiếng ice crack + spell cast.
- Pha 4 Impact (1.600 ms): `light_impact_01` lớn + `ice_impact_01` + Vinish ice shatter overlay + flash trắng. Tiếng: Ice 1,48 s + spell cast + sting.
- Pha 5 Aftermath (1.600–2.800 ms): tuyết rơi + băng vụn, tiếng shimmer lạnh fade out.

#### E. Darkrai — Eclipse — Bóng tối — 2,80 s
- Pha 1 Aura (0–600 ms): `dark_aura_01`, màn hình tối dần.
- Pha 2 Charge (600–1.200 ms): `dark_charge_01`, quả cầu tối tụ lại, tiếng Curse.
- Pha 3 Bay (1.200–1.600 ms): `dark_projectile_01` lớn bay chậm, nặng, tiếng whoosh trầm.
- Pha 4 Impact (1.600 ms): `dark_impact_01` lớn + `light_impact_01` (nhật thực: tối rồi sáng bừng) + flash trắng. Tiếng: dark impact lớn + summon + sting.
- Pha 5 Aftermath (1.600–2.800 ms): sương tối tan, tiếng Debuff fade out.

#### F. Zekrom — FusionBolt — Điện/Rồng — 2,80 s
- Pha 1 Aura (0–600 ms): `thunder_aura_01` + `fire_aura_01` (điện + lửa).
- Pha 2 Charge (600–1.200 ms): `thunder_charge_01` + `fire_charge_01`, hai hệ xoắn vào nhau.
- Pha 3 Bay (1.200–1.600 ms): `thunder_strike_01` + `fire_projectile_01` cùng đánh xuống, tiếng zap + fire roar.
- Pha 4 Impact (1.600 ms): `thunder_impact_01` lớn + `fire_impact_01` + Vinish explosion overlay + flash trắng + hitstop 150 ms. Tiếng: Lightning + Fireball impact + explosion.
- Pha 5 Aftermath (1.600–2.800 ms): lửa + điện tàn, tiếng crackle fade out.

### 6.4. Nguồn VFX bổ sung cho bản lộng lẫy
- ParticleFX Studio — 1.220+ hiệu ứng, tải sprite sheet / GIF / APNG miễn phí, không cần tài khoản, dùng thương mại không cần ghi công (trừ vài hiệu ứng chứa sprite CC BY 4.0 của CodeManu). Có 50 hiệu ứng pixel-art và hiệu ứng cartoon (Cel Explosion, khói, stun stars, manga impact frame). https://www.particlefx.studio/pixel-art — dùng làm lớp overlay cho pha Impact.
- Ember Flipbooks Lite (inkharbor, itch.io) — bản Lite miễn phí: Blaze, Fireball, Blast Shockwave, Arcane Burst, Charge Up, Heal Aura, Portal, Shield Bubble, Frost Nova, Ice Shatter, Lightning Arc/Strike, Poison Cloud, Water Splash, Ground Slam, Magic Sparkles. Frame 256×256, 30 fps. Bản đầy đủ 4,99 USD — chỉ dùng bản Lite khi chưa có quyết định mua.
