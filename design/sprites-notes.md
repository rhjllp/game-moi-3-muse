# Ghi chú Sprite — giữ gì của v17, thay gì bằng tài nguyên 2D mới (Muse 2, Việc 2-C)

Nguyên tắc (theo TASKS Việc 2-C): v17 nhúng sprite dạng base64 trong file HTML.
**Không thay hàng loạt.** Chỉ đề xuất thay khi 1 con đã có đủ 8 góc + đủ hoạt ảnh
thay thế tương ứng. Quyết định gộp cuối cùng là của Muse 1.

## Hiện trạng v17 (từ BRIEF.md v2 + kiểm tra vòng trước)

- 18 tướng gốc của v17 dùng sheet pixel-art nhúng sẵn trong file (phong cách pixel kiểu Gen 5),
  mỗi con 1 sheet đóng gói riêng, vẽ qua hàm vẽ tướng của game.
- Bộ PMD mới (thư mục `design/pokemon-2d/`) là pixel-art Mystery Dungeon: đủ 8 hướng thật,
  nhiều hoạt ảnh riêng theo từng hành động (Idle/Walk/Hop/Attack/Shoot/Hurt/Faint…),
  kích thước frame nhỏ hơn sheet v17 (thường 24–144 px) — khi đưa vào game cần phóng theo
  tỉ lệ nguyên (×2, ×3) để không vỡ nét; việc tích hợp là của Muse 1.

## Đề xuất theo nhóm

### Nhóm 1 — Thay được ngay khi Muse 1 duyệt (8 con đủ cả Faint)
Charizard, Mew, Ponyta, Eevee, Darkrai, Umbreon, Cyndaquil, Totodile.
- Đủ: 8/8 góc tĩnh (Idle), Idle/Walk/Hop/Attack/Shoot/Hurt/Faint đều 8 hướng.
- Thay được cả 3 lớp: ảnh thẻ roster (front.png), ảnh tĩnh 8 góc, sheet hoạt ảnh trong trận.
- Lưu ý riêng: Eevee có thêm TailWhip trong nguồn thư viện nếu cần vòng vẫy đuôi riêng.

### Nhóm 2 — Thay 1 phần, GIỮ phần gục của v17 (9 con thiếu Faint ở nguồn PMD)
Dialga, Infernape, Steelix, Gyarados, Keldeo, Suicune, Vaporeon, Haunter, Zekrom.
- Thay được: ảnh thẻ + 8 góc tĩnh + Idle/Walk/Hop/Attack/Shoot/Hurt (tất cả 8 hướng).
- GIỮ NGUYÊN: hành vi/hình gục hiện tại của v17 cho các con này, vì nguồn PMD không có
  animation Faint (đã kiểm chứng AnimData + nguồn phụ Spriters Resource — xem angles-checklist.md).
- Không được lấy Hurt hoặc Sleep của PMD giả làm Faint khi chưa có quyết định của Muse 1.

### Nhóm 3 — Thay 1 phần, thiếu thêm Shoot (1 con)
Zeraora: như nhóm 2, và thêm: không có Shoot trong AnimData.
- Chiêu tầm xa: giữ hiệu ứng/hình của v17, hoặc dùng Attack/QuickStrike của PMD (Zeraora có QuickStrike 8 hướng) — Muse 1 quyết.

## Những thứ GIỮ NGUYÊN của v17, không đụng vào

- Toàn bộ sprite/hiệu ứng của các hệ thống ngoài 18 tướng (giao diện, bản đồ, hiệu ứng chiêu đã vẽ trong code):
  phần hiệu ứng chiêu bằng số liệu/âm thanh thuộc Muse 3; hiệu ứng hình trong code chính thuộc Muse 1.
- Cách đóng gói base64 và hàm vẽ hiện tại — Muse 2 chỉ bàn giao file PNG rời + tài liệu;
  cách nhúng vào file game là việc của Muse 1 ở Bước gộp.
- Thứ tự ưu tiên khi gộp (đề xuất): (1) ảnh thẻ roster front.png cho 18 con →
  (2) sheet hoạt ảnh nhóm 1 → (3) sheet hoạt ảnh nhóm 2/3 trừ Faint/Shoot còn thiếu.

## Rủi ro / khác biệt phong cách cần Muse 1 biết

- PMD sprite nhỏ và tỉ lệ người khác sheet Gen 5 của v17: trộn 2 phong cách trong cùng 1 trận
  sẽ lệch mắt nếu chỉ thay 1 trong 2 tướng đang đấu. Nên thay theo cặp đối đầu hoặc thay cả 18 con cùng lúc cho các lớp đã đủ.
- Frame PMD có kích thước khác nhau giữa các hoạt ảnh của cùng 1 con (ví dụ Charizard Idle 40×48, Attack 80×88):
  điểm neo (anchor) khi vẽ phải lấy theo AnimData từng hoạt ảnh — số liệu đầy đủ ở `animations.md`.
- Giấy phép PMDCollab: phi thương mại + credit — xem `pokemon-2d/sources.md`. Nếu game có ý định thương mại sau này,
  toàn bộ sprite PMD phải được thay bằng tài nguyên tự vẽ/có phép thương mại (việc quyết định thuộc John/Muse 1).
