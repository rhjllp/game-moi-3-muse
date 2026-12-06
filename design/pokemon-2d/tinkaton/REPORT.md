# Báo cáo bàn giao Muse 2 — Tinkaton (Dex #959)

1. **Pokémon:** Tinkaton — Pokédex #959
2. **Nguồn:** PMDCollab / SpriteCollab — thư viện nội bộ `~/workspace/pokemon-skills-library/sprite/0959/` (gốc: https://github.com/PMDCollab/SpriteCollab/tree/master/sprite/0959)
3. **Hoạt ảnh có trong pack:** Idle, Walk, Attack, Shoot, Hurt, Hop, Charge, Sleep
4. **Hoạt ảnh đủ 8 hướng:** Idle, Walk, Attack, Shoot, Hurt, Hop, Charge
5. **Hoạt ảnh thiếu hướng / thiếu hẳn:**
   - Ít hơn 8 hướng: Sleep = 1 hướng
   - Thiếu hẳn trong bộ chính: Faint
   - Run không có sheet riêng trong nguồn PMD — dùng Walk phát nhanh ×2.5.
6. **Số frame mỗi hoạt ảnh chính** và 7. **kích thước frame** — xem bảng dưới.
8. **AnimData.xml:** CÓ — đã copy nguyên bản từ thư viện vào thư mục này (AnimData.xml)
9. **Lỗi / ghi chú kiểm tra:** Shoot = CopyOf → Charge (file trong pack là bản sao byte-identical của sheet Charge, đúng ngữ nghĩa PMD)
10. **Đường dẫn file trong pack:** `design/pokemon-2d/tinkaton/` — 8 ảnh góc (front/back/left/right/front-left/front-right/back-left/back-right.png), `animations/<Tên>-Anim.png`, `AnimData.xml`, `REPORT.md` này; mục lục máy đọc: `design/pokemon-2d/INDEX.json`.
11. **Credit / giấy phép:** PMDCollab / SpriteCollab — free for non-commercial fan use with credit to PMDCollab/SpriteCollab; NOT for commercial use.

| Hoạt ảnh | Số frame | Kích thước frame (px) | Số hướng | File |
|---|---:|---|---:|---|
| Idle | 10 | 88×96 | 8 | animations/Idle-Anim.png |
| Walk | 4 | 80×96 | 8 | animations/Walk-Anim.png |
| Attack | 12 | 120×112 | 8 | animations/Attack-Anim.png |
| Shoot | 10 | 88×56 | 8 | animations/Shoot-Anim.png |
| Hurt | 2 | 104×120 | 8 | animations/Hurt-Anim.png |
| Hop | 10 | 80×136 | 8 | animations/Hop-Anim.png |
| Charge | 10 | 88×56 | 8 | animations/Charge-Anim.png |
| Sleep | 2 | 48×48 | 1 | animations/Sleep-Anim.png |
