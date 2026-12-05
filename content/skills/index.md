# DANH MỤC FILE CHIÊU THỨC — 18 Pokémon — PokéArena 2D v17 (Muse 3)

File: `content/skills/index.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — CHƯA KIỂM TRA TRONG GAME.**

## Cách dùng

Muse 1 chỉ cần mở đúng file của Pokémon cần tích hợp — mỗi file có đủ 5 chiêu, mỗi chiêu có VFX (ID Sakuga), 5 lớp hiệu ứng, âm thanh, timing và `impact_ms`. Không cần đọc lại bảng tổng.

## Danh sách 18 file

| Pokémon | File | HP | Tốc độ |
|---|---|---:|---:|
| Charizard | `charizard.md` | 400 | 260 |
| Dialga | `dialga.md` | 400 | 240 |
| Infernape | `infernape.md` | 400 | 300 |
| Steelix | `steelix.md` | 520 | 200 |
| Gyarados | `gyarados.md` | 460 | 240 |
| Keldeo | `keldeo.md` | 400 | 300 |
| Zeraora | `zeraora.md` | 400 | 320 |
| Suicune | `suicune.md` | 440 | 300 |
| Mew | `mew.md` | 400 | 310 |
| Ponyta | `ponyta.md` | 400 | 290 |
| Eevee | `eevee.md` | 360 | 310 |
| Darkrai | `darkrai.md` | 400 | 290 |
| Vaporeon | `vaporeon.md` | 400 | 280 |
| Umbreon | `umbreon.md` | 440 | 290 |
| Haunter | `haunter.md` | 400 | 270 |
| Cyndaquil | `cyndaquil.md` | 360 | 280 |
| Totodile | `totodile.md` | 400 | 280 |
| Zekrom | `zekrom.md` | 480 | 270 |

## Lưu ý chung

- Sát thương / cooldown / tầm của 90 chiêu đã điền số thật từ code v17 trong file v1 ngày 2026-12-05 (xem `content/v17-numbers.md`). Ngoại lệ: cooldown/tầm của Charizard vẫn ghi `—` vì Charizard không có trong file v1; đánh thường Zekrom gây 0 trong file v1.
- Slot 1 của mỗi con là đánh thường theo code v17.
- File VFX / âm thanh thực tế đã lên repo: 127 file trong `content/assets/` (ngày 2026-12-05).
- Bảng tổng vẫn ở `content/skill-effects.md`; 18 file này là bản tách riêng từng Pokémon để Muse 1 lấy dùng luôn.
