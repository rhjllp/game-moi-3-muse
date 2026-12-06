# Báo cáo bàn giao Muse 2 — Toedscool (Dex #948)

1. **Pokémon:** Toedscool — Pokédex #948
2. **Nguồn:** PMDCollab / SpriteCollab — thư viện nội bộ `~/workspace/pokemon-skills-library/sprite/0948/` (gốc: https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0948)
3. **Hoạt ảnh có trong pack:** Idle, Walk, Sleep
4. **Hoạt ảnh đủ 8 hướng:** Idle, Walk
5. **Hoạt ảnh thiếu hướng / thiếu hẳn:**
   - Ít hơn 8 hướng: Sleep = 1 hướng
   - Thiếu hẳn trong bộ chính: Attack, Hurt, Hop, Faint, Shoot
   - Run không có sheet riêng trong nguồn PMD — dùng Walk phát nhanh ×2.5.
6. **Số frame mỗi hoạt ảnh chính** và 7. **kích thước frame** — xem bảng dưới.
8. **AnimData.xml:** CÓ — đã copy nguyên bản từ thư viện vào thư mục này (AnimData.xml)
9. **Lỗi / ghi chú kiểm tra:** không phát hiện lỗi — mọi sheet trong pack đã đối chiếu trực tiếp với AnimData.xml (kích thước frame, số frame = bề rộng sheet ÷ bề rộng frame, số hướng = bề cao sheet ÷ bề cao frame, số Duration khớp số frame)
10. **Đường dẫn file trong pack:** `design/pokemon-2d/toedscool/` — 8 ảnh góc (front/back/left/right/front-left/front-right/back-left/back-right.png), `animations/<Tên>-Anim.png`, `AnimData.xml`, `REPORT.md` này; mục lục máy đọc: `design/pokemon-2d/INDEX.json`.
11. **Credit / giấy phép:** PMDCollab / SpriteCollab — free for non-commercial fan use with credit to PMDCollab/SpriteCollab; NOT for commercial use.

| Hoạt ảnh | Số frame | Kích thước frame (px) | Số hướng | File |
|---|---:|---|---:|---|
| Idle | 1 | 24×48 | 8 | animations/Idle-Anim.png |
| Walk | 4 | 24×48 | 8 | animations/Walk-Anim.png |
| Sleep | 2 | 32×24 | 1 | animations/Sleep-Anim.png |
