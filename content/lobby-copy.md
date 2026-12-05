# CHỮ HIỂN THỊ — NÚT SẢNH LÀM THẬT — PokéArena 2D v17 (Muse 3)

File: `content/lobby-copy.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — ĐỀ XUẤT, CHƯA ĐƯỢC JOHN / MUSE 1 DUYỆT.** Chỉ viết chữ cho các nút sảnh làm thật trong vòng này; các nút dời vòng sau thì ẩn đi, không viết chữ "Sắp ra mắt" để bấm vào.

## 0. Nguyên tắc viết chữ

- 1 nút = 1 câu ngắn, đọc trong 2 giây.
- Không dùng chữ "Sắp ra mắt" cho nút bấm được. Nút nào chưa làm thì ẩn, không để bấm vào chỉ hiện toast.
- Khi chưa đủ điều kiện: nói rõ còn thiếu gì + con số, ví dụ "Cần thêm 2 trận thắng".

## 1. Nút sảnh chính (đã chạy thật trong v17)

| Nút | Chữ hiển thị | Thông báo khi bấm |
|---|---|---|
| Đấu thường | "Đấu thường" | Vào màn Thao trường |
| Đấu hạng | "Đấu hạng" | Vào màn Thao trường (tính rank) |
| Tướng | "Tướng" | Vào lưới 18 Pokémon |
| Thành tích | "Thành tích" | Xem danh sách thành tích (nếu chưa có dữ liệu: "Chưa có thành tích nào. Thắng 1 trận Đấu hạng để mở thành tích đầu tiên.") |
| Túi đồ | "Túi đồ" | Xem vật phẩm (nếu trống: "Túi đồ đang trống.") |
| Trang bị | "Trang bị" | Xem trang bị (nếu chưa có: "Chưa có trang bị nào.") |
| Nhiệm vụ | "Nhiệm vụ" | Xem nhiệm vụ hằng ngày |

## 2. Nút trong trận đấu

| Nút / tình huống | Chữ hiển thị |
|---|---|
| Thắng | "Chiến thắng!" + "+1 sao" (Đấu hạng) / "Thắng!" (Đấu thường) |
| Thua | "Thất bại" + "−1 sao" (Đấu hạng) |
| Thoát giữa trận Đấu hạng | "Thoát giữa trận sẽ bị −1 sao. Thoát không?" — nút "Ở lại" / "Thoát" |
| HP thấp | Hiệu ứng HP đỏ + tiếng low-health (plinkfx `low-health`), không cần chữ thêm |
| Choáng | Chữ "Choáng!" nhỏ trên đầu Pokémon bị choáng |
| Chí mạng | Chữ "CRITICAL!" + số sát thương to hơn |
| Trượt | Chữ "MISS" mờ dần |
| Khiên vỡ | Chữ "Khiên vỡ!" + tiếng glass break |

## 3. Nút mở khóa Pokémon (xem thêm `content/unlock.md`)

- Đã sở hữu: "Đặt làm Pokémon chính".
- Chưa sở hữu, đủ điều kiện: "Mở khóa" (+ giá 🪙 nếu có).
- Chưa sở hữu, chưa đủ điều kiện: "Cần thắng thêm 2 trận Đấu hạng để mở Mew." — hiện tiến độ "8/10".
- Mở khóa thành công: "Đã mở khóa Mew!" + hiệu ứng Summon.

## 4. Âm thanh đi kèm chữ (Muse 3)

- Bấm nút sảnh: click ngắn (Kenney Interface Sounds).
- Mở khóa thành công: Summon 1,93 s + victory sting.
- Không đủ điều kiện: error ngắn, không phát tiếng phép.
- Thắng: victory sting; Thua: game over sting (Proving Ground).

## 5. Phần chưa hoàn thành

- [ ] Chưa được John / Muse 1 duyệt — danh sách nút nào làm thật / ẩn đi là quyết định của Muse 1 (mục A–C trong BRIEF).
- [ ] Chưa biết trong v17 có bao nhiêu nút sảnh đang chỉ hiện toast (BRIEF ghi 21 tên nút `data-t`).
