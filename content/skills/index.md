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
| Suicune | `suicune.md` | 400 | 300 |
| Mew | `mew.md` | 400 | 310 |
| Ponyta | `ponyta.md` | 400 | 290 |
| Eevee | `eevee.md` | 400 | 310 |
| Darkrai | `darkrai.md` | 400 | 290 |
| Vaporeon | `vaporeon.md` | 400 | 280 |
| Umbreon | `umbreon.md` | 400 | 290 |
| Haunter | `haunter.md` | 400 | 270 |
| Cyndaquil | `cyndaquil.md` | 400 | 280 |
| Totodile | `totodile.md` | 400 | 280 |
| Zekrom | `zekrom.md` | 400 | 270 |

## Lưu ý chung

- Sát thương / cooldown (trừ chiêu cuối 18 s) / tầm của 90 chiêu đang ghi `—` trong từng file — chưa có dữ liệu v17, không bịa số.
- Chiêu nào là đánh thường trong 5 tên của mỗi con: chưa rõ, cần đối chiếu file v17.
- File VFX / âm thanh thực tế chưa tải về repo; tên ID trong file là tên đã kiểm chứng trên trang nguồn.
- Bảng tổng vẫn ở `content/skill-effects.md`; 18 file này là bản tách riêng từng Pokémon để Muse 1 lấy dùng luôn.
