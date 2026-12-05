# CHIÊU THỨC — Charizard — PokéArena 2D v17 (Muse 3)

File: `content/skills/charizard.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — CHƯA KIỂM TRA TRONG GAME** (chưa có file v17 để đối chiếu, chưa test tay).
Phạm vi: chỉ `content/`, theo TASKS.md. Muse 3 làm âm thanh + số liệu/cảm giác của chiêu, KHÔNG vẽ lại hình (hình là việc Muse 2).

## Thông tin Pokémon

- **Pokémon:** Charizard
- **Hệ:** Lửa
- **HP:** 400 (theo BRIEF)
- **Tốc độ:** 260 (theo BRIEF)
- **Số chiêu:** 5 (1 đánh thường + 4 chiêu theo BRIEF; chưa rõ chiêu nào là đánh thường — cần đối chiếu file v17)

## Cách dùng file này (cho Muse 1)

1. Mở file này là đủ để tích hợp 5 chiêu của Pokémon này — không cần mò lại bảng tổng `content/skill-effects.md`.
2. Mỗi chiêu có đủ: VFX chính (ID Sakuga), 5 lớp hiệu ứng, âm thanh cast + impact, timing và `impact_ms`.
3. Sát thương / cooldown / tầm đang ghi `—` vì file v17 chưa có trong repo — điền số thật khi có file v17, không dùng số trong file này làm số thật.
4. Ghi công bắt buộc: Sakuga — `@KanaWorks_AI`; Vinish — `VFX by vinish.dev (CC BY 4.0)`; PVFX / SpritePilot / Proving Ground / plinkfx / Kenney — CC0, không bắt buộc nhưng nên ghi.

## Chiêu 1: Ember

- **Loại:** Đánh thường — Slot 1
- **Hệ:** fire
- **VFX chính:** `fire_projectile_01` + `fire_impact_01` nhỏ
- **Sát thương:** — (chưa có dữ liệu v17, không bịa số)
- **Cooldown:** — (chưa có dữ liệu v17)
- **Tầm:** — (chưa có dữ liệu v17)

### Timing (đề xuất v2 lộng lẫy)

| Tổng | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Hồi phục |
|---|---|---|---|---|
| 0,90 s | 0,20 s | 0,15 s | 350 ms | 0,35 s |

Sát thương đăng ký đúng lúc `impact_ms`, không phải lúc bấm nút.

### 5 lớp hiệu ứng (phát theo thứ tự, không phát cùng lúc)

1. **Aura:** `fire_aura_01` quanh Pokémon, 0,3–0,6 s. Âm thanh: SpritePilot Spell cast (cắt 0–0,3 s) (riser đi lên).
2. **Charge:** `fire_charge_01` tụ tại tay/miệng, to dần, rung nhẹ Pokémon 2–3 px. Âm thanh: riser lên cao + sparkle.
3. **Bay / cột:** `fire_projectile_01` bay (loop) hoặc mọc từ đất, để lại vệt. Âm thanh: whoosh theo hệ.
4. **Impact (nổ chính):** `fire_impact_01` 64 frame + Vinish overlay 30 fps (nổ/khói/tia lửa) + flash trắng 1–2 frame + hitstop 100–120 ms (chiêu cuối 150 ms) + rung màn hình 120 ms. Âm thanh: SpritePilot Fireball 1,47 s + sting ngắn (chiêu cuối).
5. **Aftermath:** lửa lan mặt đất (PVFX fire wall) + tàn lửa bay + khói, 0,5–1,0 s, hào quang mờ dần. Âm thanh: fire crackle fade out 0,4–0,8 s.

### Ghi chú cho Muse 1 khi tích hợp

- VFX: lấy ID Sakuga trong mục trên, dùng bản atlas 1024 px (hoặc 512 px) cho mobile, không lấy cả 90 hiệu ứng. Dự phòng: PVFX Foundry (CC0) hoặc Vinish (CC BY 4.0, ghi công).
- Âm thanh: 1 chiêu = 2 tiếng chính (cast lúc bắt đầu + impact lúc chạm), lớp aftermath fade out, không cắt đột ngột. File đích OGG, 44,1/48 kHz, peak dưới -1 dBTP.
- Khi file v17 vào repo: đối chiếu và điền sát thương / cooldown / tầm thật vào bảng trên, thay `—` bằng số thật.

## Chiêu 2: Flame

- **Loại:** Chiêu tầm trung — Slot 2
- **Hệ:** fire
- **VFX chính:** `fire_charge_01` + `fire_impact_01`
- **Sát thương:** — (chưa có dữ liệu v17, không bịa số)
- **Cooldown:** — (chưa có dữ liệu v17)
- **Tầm:** — (chưa có dữ liệu v17)

### Timing (đề xuất v2 lộng lẫy)

| Tổng | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Hồi phục |
|---|---|---|---|---|
| 1,50 s | 0,30 s | 0,35 s | 650 ms | 0,50 s |

Sát thương đăng ký đúng lúc `impact_ms`, không phải lúc bấm nút.

### 5 lớp hiệu ứng (phát theo thứ tự, không phát cùng lúc)

1. **Aura:** `fire_aura_01` quanh Pokémon, 0,3–0,6 s. Âm thanh: SpritePilot Spell cast (cắt 0–0,3 s) (riser đi lên).
2. **Charge:** `fire_charge_01` tụ tại tay/miệng, to dần, rung nhẹ Pokémon 2–3 px. Âm thanh: riser lên cao + sparkle.
3. **Bay / cột:** `fire_projectile_01` bay (loop) hoặc mọc từ đất, để lại vệt. Âm thanh: whoosh theo hệ.
4. **Impact (nổ chính):** `fire_impact_01` 64 frame + Vinish overlay 30 fps (nổ/khói/tia lửa) + flash trắng 1–2 frame + hitstop 100–120 ms (chiêu cuối 150 ms) + rung màn hình 120 ms. Âm thanh: SpritePilot Fireball 1,47 s + sting ngắn (chiêu cuối).
5. **Aftermath:** lửa lan mặt đất (PVFX fire wall) + tàn lửa bay + khói, 0,5–1,0 s, hào quang mờ dần. Âm thanh: fire crackle fade out 0,4–0,8 s.

### Ghi chú cho Muse 1 khi tích hợp

- VFX: lấy ID Sakuga trong mục trên, dùng bản atlas 1024 px (hoặc 512 px) cho mobile, không lấy cả 90 hiệu ứng. Dự phòng: PVFX Foundry (CC0) hoặc Vinish (CC BY 4.0, ghi công).
- Âm thanh: 1 chiêu = 2 tiếng chính (cast lúc bắt đầu + impact lúc chạm), lớp aftermath fade out, không cắt đột ngột. File đích OGG, 44,1/48 kHz, peak dưới -1 dBTP.
- Khi file v17 vào repo: đối chiếu và điền sát thương / cooldown / tầm thật vào bảng trên, thay `—` bằng số thật.

## Chiêu 3: Blitz

- **Loại:** Chiêu tầm trung — Slot 3
- **Hệ:** fire
- **VFX chính:** `fire_slash_01` + `fire_impact_02`
- **Sát thương:** — (chưa có dữ liệu v17, không bịa số)
- **Cooldown:** — (chưa có dữ liệu v17)
- **Tầm:** — (chưa có dữ liệu v17)

### Timing (đề xuất v2 lộng lẫy)

| Tổng | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Hồi phục |
|---|---|---|---|---|
| 1,50 s | 0,30 s | 0,35 s | 650 ms | 0,50 s |

Sát thương đăng ký đúng lúc `impact_ms`, không phải lúc bấm nút.

### 5 lớp hiệu ứng (phát theo thứ tự, không phát cùng lúc)

1. **Aura:** `fire_aura_01` quanh Pokémon, 0,3–0,6 s. Âm thanh: SpritePilot Spell cast (cắt 0–0,3 s) (riser đi lên).
2. **Charge:** `fire_charge_01` tụ tại tay/miệng, to dần, rung nhẹ Pokémon 2–3 px. Âm thanh: riser lên cao + sparkle.
3. **Bay / cột:** `fire_projectile_01` bay (loop) hoặc mọc từ đất, để lại vệt. Âm thanh: whoosh theo hệ.
4. **Impact (nổ chính):** `fire_impact_01` 64 frame + Vinish overlay 30 fps (nổ/khói/tia lửa) + flash trắng 1–2 frame + hitstop 100–120 ms (chiêu cuối 150 ms) + rung màn hình 120 ms. Âm thanh: whoosh + fire impact + sting ngắn (chiêu cuối).
5. **Aftermath:** lửa lan mặt đất (PVFX fire wall) + tàn lửa bay + khói, 0,5–1,0 s, hào quang mờ dần. Âm thanh: fire crackle fade out 0,4–0,8 s.

### Ghi chú cho Muse 1 khi tích hợp

- VFX: lấy ID Sakuga trong mục trên, dùng bản atlas 1024 px (hoặc 512 px) cho mobile, không lấy cả 90 hiệu ứng. Dự phòng: PVFX Foundry (CC0) hoặc Vinish (CC BY 4.0, ghi công).
- Âm thanh: 1 chiêu = 2 tiếng chính (cast lúc bắt đầu + impact lúc chạm), lớp aftermath fade out, không cắt đột ngột. File đích OGG, 44,1/48 kHz, peak dưới -1 dBTP.
- Khi file v17 vào repo: đối chiếu và điền sát thương / cooldown / tầm thật vào bảng trên, thay `—` bằng số thật.

## Chiêu 4: Pillar

- **Loại:** Chiêu mạnh — Slot 4
- **Hệ:** fire
- **VFX chính:** `fire_charge_01` + `light_column_01` đổi màu lửa
- **Sát thương:** — (chưa có dữ liệu v17, không bịa số)
- **Cooldown:** — (chưa có dữ liệu v17)
- **Tầm:** — (chưa có dữ liệu v17)

### Timing (đề xuất v2 lộng lẫy)

| Tổng | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Hồi phục |
|---|---|---|---|---|
| 2,00 s | 0,45 s | 0,45 s | 900 ms | 0,65 s |

Sát thương đăng ký đúng lúc `impact_ms`, không phải lúc bấm nút.

### 5 lớp hiệu ứng (phát theo thứ tự, không phát cùng lúc)

1. **Aura:** `fire_aura_01` quanh Pokémon, 0,3–0,6 s. Âm thanh: SpritePilot Spell cast (cắt 0–0,3 s) (riser đi lên).
2. **Charge:** `fire_charge_01` tụ tại tay/miệng, to dần, rung nhẹ Pokémon 2–3 px. Âm thanh: riser lên cao + sparkle.
3. **Bay / cột:** `fire_projectile_01` bay (loop) hoặc mọc từ đất, để lại vệt. Âm thanh: whoosh theo hệ.
4. **Impact (nổ chính):** `fire_impact_01` 64 frame + Vinish overlay 30 fps (nổ/khói/tia lửa) + flash trắng 1–2 frame + hitstop 100–120 ms (chiêu cuối 150 ms) + rung màn hình 120 ms. Âm thanh: fire roar + explosion nhỏ + sting ngắn (chiêu cuối).
5. **Aftermath:** lửa lan mặt đất (PVFX fire wall) + tàn lửa bay + khói, 0,5–1,0 s, hào quang mờ dần. Âm thanh: fire crackle fade out 0,4–0,8 s.

### Ghi chú cho Muse 1 khi tích hợp

- VFX: lấy ID Sakuga trong mục trên, dùng bản atlas 1024 px (hoặc 512 px) cho mobile, không lấy cả 90 hiệu ứng. Dự phòng: PVFX Foundry (CC0) hoặc Vinish (CC BY 4.0, ghi công).
- Âm thanh: 1 chiêu = 2 tiếng chính (cast lúc bắt đầu + impact lúc chạm), lớp aftermath fade out, không cắt đột ngột. File đích OGG, 44,1/48 kHz, peak dưới -1 dBTP.
- Khi file v17 vào repo: đối chiếu và điền sát thương / cooldown / tầm thật vào bảng trên, thay `—` bằng số thật.

## Chiêu 5: Meteor

- **Loại:** Chiêu cuối — Slot 5
- **Hệ:** fire
- **VFX chính:** `fire_impact_01` lớn + `rock_impact_01`
- **Sát thương:** — (chưa có dữ liệu v17, không bịa số)
- **Cooldown:** 18 s (chiêu cuối, theo BRIEF)
- **Tầm:** — (chưa có dữ liệu v17)

### Timing (đề xuất v2 lộng lẫy)

| Tổng | Wind-up | Bay / tụ | Va chạm (`impact_ms`) | Hồi phục |
|---|---|---|---|---|
| 2,80 s | 0,60 s | 0,60 s | 1.200 ms | 1,00 s |

Sát thương đăng ký đúng lúc `impact_ms`, không phải lúc bấm nút.

### 5 lớp hiệu ứng (phát theo thứ tự, không phát cùng lúc)

1. **Aura:** `fire_aura_01` quanh Pokémon, 0,3–0,6 s. Âm thanh: SpritePilot Spell cast (cắt 0–0,3 s) (riser đi lên).
2. **Charge:** `fire_charge_01` tụ tại tay/miệng, to dần, rung nhẹ Pokémon 2–3 px. Âm thanh: riser lên cao + sparkle.
3. **Bay / cột:** `fire_projectile_01` bay (loop) hoặc mọc từ đất, để lại vệt. Âm thanh: whoosh theo hệ.
4. **Impact (nổ chính):** `fire_impact_01` 64 frame + Vinish overlay 30 fps (nổ/khói/tia lửa) + flash trắng 1–2 frame + hitstop 100–120 ms (chiêu cuối 150 ms) + rung màn hình 120 ms. Âm thanh: fireball impact lớn + explosion lớn + sting ngắn (chiêu cuối).
5. **Aftermath:** lửa lan mặt đất (PVFX fire wall) + tàn lửa bay + khói, 0,5–1,0 s, hào quang mờ dần. Âm thanh: fire crackle fade out 0,4–0,8 s.

### Ghi chú cho Muse 1 khi tích hợp

- VFX: lấy ID Sakuga trong mục trên, dùng bản atlas 1024 px (hoặc 512 px) cho mobile, không lấy cả 90 hiệu ứng. Dự phòng: PVFX Foundry (CC0) hoặc Vinish (CC BY 4.0, ghi công).
- Âm thanh: 1 chiêu = 2 tiếng chính (cast lúc bắt đầu + impact lúc chạm), lớp aftermath fade out, không cắt đột ngột. File đích OGG, 44,1/48 kHz, peak dưới -1 dBTP.
- Khi file v17 vào repo: đối chiếu và điền sát thương / cooldown / tầm thật vào bảng trên, thay `—` bằng số thật.
