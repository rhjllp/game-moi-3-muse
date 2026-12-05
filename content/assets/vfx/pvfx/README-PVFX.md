# 2 HIỆU ỨNG PROJECTILE CÒN THIẾU — PVFX Foundry (CC0)

Ngày: 2026-12-05
Trạng thái: **ĐÃ CÓ FILE THẬT — CHƯA KIỂM TRA TRONG GAME** (chưa tích hợp, việc của Muse 1).
Nguồn: PVFX Studio — https://pvfx.deimos.studio/ — bản web của pack PVFX Foundry 1.3.0
(https://nerijs.itch.io/pvfx-foundry), giấy phép **CC0 1.0** — dùng thương mại thoải mái,
không bắt buộc ghi công (ghi công nên có: *VFX from PVFX Foundry by Pixel VFX Studio*).
Xuất ngày 2026-12-05 bằng preset Phaser 3, tier Lit, scale 1×, layout Packed.
Không trả tiền, không đăng nhập.

Lý do dùng Studio thay vì tải zip itch.io: file zip PVFX-Foundry-1.3.0.zip (39 MB) trên itch.io
không tải được bằng script lẫn trình duyệt tự động (nút Download mở popup/CDN bị chặn, thử
nhiều lần đều không bắt đầu truyền file). Studio xuất đúng 2 hiệu ứng cần dùng, không cần
tải cả pack 1.984 sprite sheet.

## File trong thư mục này (12 file)

Mỗi hiệu ứng = 1 PNG (sprite sheet) + 1 `.phaser.json` (atlas Phaser 3) +
1 `.manifest.json` (mô tả đầy đủ từng frame: thời lượng, pivot, pixel hash).

| File PNG | Khung hình | Thời lượng | Loop? | Sheet (packed) | Cell gốc |
|---|---|---|---|---|---|
| `water-bolt-flight.png` | 6 | 70 ms/khung = 420 ms | loop | 127×40 | 56×28 |
| `water-bolt-impact.png` | 18 | 70 ms/khung = 1.260 ms | 1 lần | 256×138 | 72×52 |
| `holy-lance-flight.png` | 8 | 70 ms/khung = 560 ms | loop | 68×192 | 72×28 |
| `holy-lance-impact.png` | 17 | 70 ms/khung = 1.190 ms | 1 lần | 243×113 | 72×72 |

## Dùng cho chiêu nào (thay cho 2 ID Sakuga không tồn tại)

| ID cũ trong file chiêu | File thật thay thế | Chiêu dùng |
|---|---|---|
| `water_projectile` | `water-bolt-flight.png` (bay) + `water-bolt-impact.png` (chạm) | Keldeo AquaBolt, Vaporeon WaterGun, Totodile WaterGun |
| `light_projectile` | `holy-lance-flight.png` (bay) + `holy-lance-impact.png` (chạm) | Dialga Breath, Mew Psybeam, Eevee Swift (×3 viên nhỏ) |

Đã cập nhật tên file thật vào đúng 6 file chiêu: `content/skills/dialga.md`,
`content/skills/eevee.md`, `content/skills/keldeo.md`, `content/skills/mew.md`,
`content/skills/totodile.md`, `content/skills/vaporeon.md`.

## Cách Muse 1 dùng (khác file Sakuga ở 1 điểm)

1. **Layout Packed, không phải grid đều:** sheet đã trim từng frame, nên KHÔNG cắt theo
   `grid`/`cell` như file `.flipbook.json` của Sakuga. Đọc rect từng frame trong
   `.phaser.json` (`textures[0].frames`) hoặc trong `.manifest.json` (`frames[].sheet`
   kèm `trim_bounds`/`trimmed_pivot`) để vẽ đúng frame.
2. **Flight loop trong lúc bay, impact lúc chạm:** phát `*-flight.png` lặp trong khi đạn bay,
   đổi sang `*-impact.png` đúng frame va chạm — thời điểm đăng ký sát thương vẫn theo
   `impact_ms` trong file chiêu thức.
3. **Pixel-art:** dùng nearest-neighbour filtering, không nén/làm mờ texture.
4. **`holy-lance-flight.png` là ảnh dọc (68×192):** ngọn giáo hướng lên. Nếu chiêu bay ngang
   (Dialga Breath, Mew Psybeam, Eevee Swift) thì xoay 90° khi vẽ, hoặc dùng
   `holy-lance-impact.png` làm tia sáng ngang.
5. Tốc độ gốc 70 ms/khung (~14,3 fps). Nếu muốn khớp nhịp 30 fps của Sakuga thì phát mỗi
   frame 2 lần liên tiếp (không đổi thứ tự frame).
