# Thiết kế UI — Thẻ tướng khóa trong Roster (Muse 2, Việc 2-C)

Phạm vi: chỉ thiết kế TRÌNH BÀY thẻ tướng. Điều kiện mở khóa cụ thể của từng con
do Muse 3 chốt trong `content/unlock.md` — file này thiết kế cách hiển thị các
trạng thái đó, dùng biến <điều kiện> để Muse 1 điền dữ liệu thật khi gộp.
Căn cứ BRIEF.md v2 mục C: hiện tại ô khóa chỉ hiện 🔒 "Chưa sở hữu" và bấm vào ra
toast "Gửi GIF …" — vòng này phải hiện điều kiện ngay trên thẻ.

## Ba trạng thái thẻ

### Trạng thái 1 — Đã sở hữu (bình thường)
```
┌──────────────┐
│   [ảnh       │
│    front.png]│
│  Charizard   │
│  🔥 Lửa      │
└──────────────┘
```
- Ảnh: `design/pokemon-2d/<tên>/front.png` (ảnh góc trước 2D mới), nền thẻ theo màu hệ.
- Tên + hệ ở dưới ảnh. Chạm → mở chi tiết tướng như hiện tại (chỉ số, 5 chiêu, nút đặt Pokémon chính).

### Trạng thái 2 — Chưa sở hữu, mở khóa được (thẻ khóa có điều kiện)
```
┌──────────────┐
│  [ảnh xám,   │
│   mờ 60%] 🔒 │
│  Darkrai     │
│  🌑 Bóng tối │
│ ⚠ Chưa sở hữu│
│ ĐK: Đạt rank │
│ Vàng III     │
│ [  Mở khóa   ]│  ← chỉ hiện khi ĐÃ đủ điều kiện
└──────────────┘
```
Quy tắc trình bày:
- Ảnh vẫn là ảnh thật của Pokémon nhưng chuyển xám + mờ ~60% (người chơi nhận ra con gì,
  khác hẳn ô trống vô danh). Icon 🔒 nhỏ ở góc phải trên của vùng ảnh, nền tròn tối.
- Dưới tên/hệ: dòng trạng thái "Chưa sở hữu" (chữ nhỏ, màu cảnh báo).
- Dòng điều kiện mở khóa LUÔN hiện trên mặt thẻ, tối đa 2 dòng, dạng:
  "ĐK: <điều kiện>" — ví dụ mẫu theo loại điều kiện Muse 3 có thể chốt:
  tiền trong game → "ĐK: 2.000 🪙"; rank → "ĐK: Đạt rank Vàng III";
  nhiệm vụ → "ĐK: Thắng 20 trận Đấu hạng"; mặc định sở hữu → con đó thuộc trạng thái 1, không vào trạng thái này.
- Nút "Mở khóa": chỉ xuất hiện khi người chơi ĐÃ đủ điều kiện (nút đặc, màu nhấn).
  Khi chưa đủ điều kiện: KHÔNG hiện nút — thay bằng thanh tiến trình nhỏ nếu điều kiện đếm được
  (ví dụ "1.250 / 2.000 🪙" hoặc "12 / 20 trận"), để người chơi biết còn thiếu bao nhiêu.
- Chạm vào thẻ chưa đủ điều kiện: mở trang chi tiết dạng xem trước (chỉ số + chiêu, ảnh vẫn xám)
  với banner trên cùng lặp lại điều kiện — không hiện toast.

### Trạng thái 3 — Đang là Pokémon chính
- Như trạng thái 1, cộng: viền màu nhấn quanh thẻ + nhãn nhỏ "Đang dùng" ở góc trái trên.

## Vị trí các phần tử (chốt để Muse 1 gộp)

| Phần tử | Vị trí | Ghi chú |
|---|---|---|
| Icon 🔒 | Góc phải trên, trong vùng ảnh | Chỉ trạng thái 2; nền tròn tối bán trong suốt |
| Nhãn "Đang dùng" | Góc trái trên, trong vùng ảnh | Chỉ trạng thái 3 |
| Tên + hệ | Dưới ảnh, trái | Cả 3 trạng thái |
| Dòng "Chưa sở hữu" | Ngay dưới tên | Chỉ trạng thái 2 |
| Dòng "ĐK: …" | Dưới dòng trạng thái, tối đa 2 dòng | Chỉ trạng thái 2 — bắt buộc, đây là yêu cầu của BRIEF mục C |
| Thanh tiến trình điều kiện | Thay vị trí nút khi chưa đủ ĐK | Chỉ khi điều kiện đếm được bằng số |
| Nút "Mở khóa" | Đáy thẻ, full chiều rộng thẻ | Chỉ trạng thái 2 + đã đủ điều kiện |

## Trạng thái nút "Mở khóa" (đủ 3 trạng thái nút)

1. **Đủ điều kiện**: nút đặc màu nhấn, chữ "Mở khóa" (+ giá nếu mở bằng 🪙: "Mở khóa · 2.000 🪙"). Bấm được.
2. **Chưa đủ điều kiện**: nút KHÔNG hiện; thay bằng tiến trình (xem trên). Không vẽ nút mờ giả.
3. **Sau khi mở thành công**: thẻ chuyển ngay sang trạng thái 1, nút biến mất, hiệu ứng mở khóa
   do Muse 1 quyết (thiết kế đề xuất: ảnh từ xám → màu trong 0,5 giây + 🔓 thay 🔒 rồi ẩn).

## Ghi chú bàn giao

- File này không chốt điều kiện của bất kỳ con nào — đó là `content/unlock.md` (Muse 3).
- Khi Muse 3 chốt xong, Muse 1 chỉ cần đổ dữ liệu vào đúng các vị trí ở bảng trên.
- Ảnh thẻ dùng bộ ảnh 2D mới trong `design/pokemon-2d/<tên>/` (front.png); nếu 1 con chưa có ảnh mới
  thì giữ ảnh v17 cho tới khi có — xem `sprites-notes.md`.
