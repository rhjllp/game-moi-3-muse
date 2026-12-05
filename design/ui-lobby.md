# Thiết kế UI — Sảnh (Lobby) (Muse 2, Việc 2-C)

Phạm vi: chỉ THIẾT KẾ trình bày (bố cục, nhãn chữ, trạng thái). Không viết code.
Căn cứ: BRIEF.md v2 mục A — 17 nút sảnh hiện chỉ hiện toast "· sắp ra mắt":
Bạn bè, Xếp hạng, Nạp, Thư, Cài đặt, Sự kiện, Sổ sứ mệnh, Shop, Hoạt động, Chat,
Thành tích, Túi đồ, Trang bị, Nhiệm vụ, Tạo phòng, ID phòng, Chế độ giải trí.
Ngoài ra thanh điều hướng dưới đã có sẵn: Thành tích, Túi đồ, Tướng, Trang bị,
Nhiệm vụ, Chọn chế độ, Đấu thường, Đấu hạng (giữ nguyên vị trí, không thiết kế lại).

Nguyên tắc chung:
- Nút "làm thật": mở màn hình riêng theo mẫu khung ở dưới, có nút ‹ quay lại ở góc trái trên.
- Nút "ẩn/khóa": KHÔNG hiện toast. Hoặc bỏ hẳn khỏi sảnh (ẩn), hoặc hiện dạng thẻ mờ
  có icon 🔒 và dòng chữ lý do ngay trên thẻ (khóa) — người chơi nhìn là hiểu, không cần bấm thử.
- BRIEF "Không làm trong vòng này": chơi mạng thật (phòng/ID phòng/PVP online) và
  nạp tiền thật / Shop tiền thật → các nút liên quan thuộc nhóm ẩn/khóa.

Khung màn hình con chuẩn (dùng cho mọi màn "làm thật"):
```
┌──────────────────────────────┐
│ ‹  <Tên màn hình>        🪙💎 │  ← thanh tiêu đề, cao ~48px, nền tối
│ ──────────────────────────── │
│  (nội dung cuộn dọc)         │
│                              │
└──────────────────────────────┘
```

## Nhóm LÀM THẬT (9 nút)

### 1. Xếp hạng — làm thật
- Màn hình: bảng bậc rank hiện tại của người chơi (Đồng…Đại cao thủ theo BRIEF),
  số sao hiện có dạng ★★★☆☆, thanh tiến trình tới bậc kế tiếp.
- Dưới: 2 nút "Đấu hạng" (vào chọn chế độ rank) và "Đấu thường" (không tính sao).
- Nhãn phụ: "Thắng +1★ · Thua −1★ · Thoát giữa trận đấu hạng −1★".
- Lý do: dữ liệu rank đã có sẵn trong game (lưu local `pa_rank`) — chỉ thiếu màn hình hiển thị.

### 2. Cài đặt — làm thật
- Màn hình danh sách hàng (row) có công tắc bật/tắt:
  Âm thanh chiêu | Nhạc nền | Rung khi trúng đòn | Hiện FPS | Xoay ngang cố định.
- Hàng cuối: "Đặt lại dữ liệu rank" (nút đỏ, có hộp xác nhận 2 nút Hủy / Đặt lại).
- Lý do: toàn bộ là cài đặt cục bộ, không cần máy chủ.

### 3. Thư — làm thật (hộp thư hệ thống cục bộ)
- Màn hình: danh sách thư dạng thẻ (tiêu đề, 1 dòng xem trước, chấm đỏ khi chưa đọc).
- Thư mẫu hệ thống: "Chào mừng đến PokéArena", "Phần thưởng đăng nhập lần đầu: 1.000 🪙"
  (nút "Nhận" trong thư, nhận xong thư chuyển trạng thái đã nhận, nút mờ đi).
- Trạng thái rỗng: icon phong thư + chữ "Chưa có thư mới".
- Lý do: thư hệ thống + quà tặng lưu local làm được ngay; thư từ người chơi khác thì không (cần online).

### 4. Sự kiện — làm thật (bảng thông tin)
- Màn hình: thẻ sự kiện dọc — ảnh/banner trên, tên sự kiện, dòng thời gian "12/12 – 19/12",
  mô tả 2 dòng, nhãn trạng thái: Đang diễn ra (xanh) / Sắp tới (vàng) / Đã kết thúc (xám, mờ).
- Sự kiện mẫu vòng này: "Tuần lễ Đấu hạng — thắng 5 trận hạng nhận 500 🪙" (điều kiện tính bằng dữ liệu local).
- Lý do: hiển thị + điều kiện local; chưa cần máy chủ sự kiện.

### 5. Sổ sứ mệnh — làm thật
- Màn hình: danh sách mục tiêu dài hạn dạng hàng: icon, tên ("Vô địch Kim cương"),
  thanh tiến trình 7/10, phần thưởng ở cuối hàng.
- Khác "Nhiệm vụ" (ngắn hạn/ngày) ở khung thời gian — để người chơi phân biệt, tiêu đề phụ ghi rõ "Mục tiêu dài hạn".
- Lý do: tiến trình suy ra từ dữ liệu rank/trận đã lưu local.

### 6. Hoạt động — làm thật (điểm danh + nhiệm vụ ngày gộp 1 màn)
- Màn hình: lưới điểm danh 7 ô (Ngày 1–7, ô hôm nay viền sáng, ô đã nhận có dấu ✓, ô tương lai mờ),
  nút "Điểm danh" lớn ở dưới; dưới nữa là 3 dòng hoạt động ngày ("Chơi 3 trận — 1/3").
- Lý do: toàn bộ tính bằng dữ liệu local theo ngày.

### 7. Thành tích — làm thật (đã có ở thanh dưới, thiết kế màn hình)
- Màn hình: lưới huy hiệu 3 cột; huy hiệu đạt rồi = màu + ngày đạt nhỏ bên dưới;
  chưa đạt = xám + dòng điều kiện ("Thắng 50 trận — hiện 32/50").

### 8. Túi đồ — làm thật (đã có ở thanh dưới, thiết kế màn hình)
- Màn hình: lưới ô vật phẩm (icon, tên, số lượng ở góc ô); chạm 1 ô → khung chi tiết dưới cùng:
  tên, mô tả, nút "Dùng" (chỉ bật với vật phẩm dùng được trong trận, ví dụ hồi máu — nếu vòng này chưa có vật phẩm thật thì hiện danh sách vật phẩm hệ thống mặc định: Bình hồi phục ×3, Vé đấu lại ×1, kèm chữ "Vật phẩm sẽ dùng được trong trận ở vòng sau" cho loại chưa dùng được).
- Không để ô trống bấm vào hiện toast.

### 9. Trang bị — làm thật (đã có ở thanh dưới, thiết kế màn hình)
- Màn hình: cột trái = Pokémon chính hiện tại (ảnh front.png từ `design/pokemon-2d/`),
  cột phải = 3 ô trang bị (Vuốt / Áo / Bùa) — ô trống ghi "+ Trống".
- Chạm ô → danh sách trang bị sở hữu dạng hàng (tên, chỉ số cộng, nút "Mang"/"Tháo").
- Chỉ số cộng hiển thị dạng "+5% tốc độ" ngay trên hàng, không giấu trong chi tiết.

### 10. Nhiệm vụ — làm thật (đã có ở thanh dưới, thiết kế màn hình)
- Màn hình: 3 thẻ nhiệm vụ ngày (tiêu đề, tiến trình x/y, thưởng 🪙, nút "Nhận" chỉ sáng khi đủ 100%),
  đồng hồ "Làm mới sau 07:32:10" ở đầu trang.

## Nhóm KHÓA có lý do (4 nút)

### 11. Bạn bè — khóa 🔒
- Thẻ ở sảnh hiện mờ + dòng chữ: "Cần chơi mạng — mở ở vòng sau".
- Lý do: bạn bè cần tài khoản online/máy chủ; BRIEF loại trừ online vòng này.
- Không vẽ màn hình giả bên trong.

### 12. Chat — khóa 🔒
- Như Bạn bè: thẻ mờ + "Chat mở khi có chế độ chơi mạng".
- Lý do: không có người thứ hai để chat trong game offline vs bot.

### 13. Shop — khóa 🔒 (chỉ khóa phần tiền thật)
- Thẻ ghi: "Shop tiền thật chưa mở".
- Phần mua bằng 🪙 trong game: nếu Muse 1 quyết làm, dùng lại khung Túi đồ dạng lưới +
  giá 🪙 dưới mỗi ô và nút "Mua" — thiết kế này để sẵn ở đây, nhưng vòng này mặc định KHÓA toàn bộ Shop
  cho tới khi Muse 1 chốt danh sách vật phẩm bán (tránh shop trống bấm vào không có gì).

### 14. Nạp — khóa 🔒
- Thẻ mờ + "Nạp tiền thật chưa mở ở vòng này". Không vẽ gói nạp giả, không để nút bấm được.

## Nhóm ẨN khỏi sảnh (3 nút)

### 15. Tạo phòng — ẩn
### 16. ID phòng — ẩn
- Cả hai chỉ có nghĩa khi có PVP online (BRIEF: không làm vòng này). Ẩn hẳn khỏi lưới nút sảnh
  để tránh nút chết; khi vòng online bắt đầu, vị trí dự kiến: trong màn Chọn chế độ, dưới thẻ 1v1 PVP.

### 17. Chế độ giải trí — ẩn khỏi sảnh, chuyển vào màn Chọn chế độ
- Không phải nút sảnh; nó là nhóm chế độ. Thiết kế của nó nằm ở `ui-modes.md`
  (thẻ "Hỗn loạn đường giữa" — vòng này ẩn/khóa tại màn chế độ, xem file đó).

## Tóm tắt quyết định

| Nút | Quyết định |
|---|---|
| Xếp hạng, Cài đặt, Thư, Sự kiện, Sổ sứ mệnh, Hoạt động, Thành tích, Túi đồ, Trang bị, Nhiệm vụ | Làm thật (màn hình theo khung chuẩn) |
| Bạn bè, Chat, Shop, Nạp | Khóa 🔒 + lý do in trên thẻ |
| Tạo phòng, ID phòng | Ẩn khỏi sảnh |
| Chế độ giải trí | Bỏ khỏi sảnh, xử lý trong ui-modes.md |
