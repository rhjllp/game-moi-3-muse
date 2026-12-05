# Thiết kế UI — Màn Chọn chế độ (Muse 2, Việc 2-C)

Phạm vi: chỉ thiết kế trình bày. Căn cứ BRIEF.md v2 mục B + danh sách chế độ hiện có:
5V5, Cup vinh quang, 3v3, 1v1 PVP, Thao trường, Hỗn loạn đường giữa.
**Thực tế v17: chỉ 1v1 PVP và Thao trường chạy thật.** BRIEF cũng loại trừ chơi mạng
thật vòng này, nên "1v1 PVP" trong game hiện tại = đấu 1v1 với bot (đấu thường/đấu hạng).

## Quyết định hiện / ẩn

| Chế độ | Vòng này | Cách trình bày |
|---|---|---|
| 1v1 PVP (vs bot) | ✅ HIỆN — chơi được | Thẻ chính, nút "Chơi" |
| Thao trường | ✅ HIỆN — chơi được | Thẻ chính, nút "Vào thao trường" |
| 5V5 | 🔒 KHÓA | Thẻ mờ + 🔒 + "Cần chơi mạng nhiều người — vòng sau" |
| 3v3 | 🔒 KHÓA | Thẻ mờ + 🔒 + "Cần chơi mạng nhiều người — vòng sau" |
| Cup vinh quang | 🔒 KHÓA | Thẻ mờ + 🔒 + "Mở khi có giải đấu — vòng sau" |
| Hỗn loạn đường giữa | 🙈 ẨN | Không hiện thẻ (chế độ phụ chưa có luật chơi chốt; hiện thẻ khóa thứ 4 gây rối mắt) |

Không chế độ nào ở trạng thái "bấm được mà chỉ hiện toast Sắp ra mắt".

## Bố cục màn hình (điện thoại xoay ngang, khớp cách chơi của game)

```
┌────────────────────────────────────────────────┐
│ ‹  CHỌN CHẾ ĐỘ                          🪙 💎  │
│ ┌──────────────────┐  ┌──────────────────┐     │
│ │  ⚔ 1v1 PVP       │  │  🎯 THAO TRƯỜNG   │     │
│ │  Đấu 1 đấu 1     │  │  Luyện tập vs bot │     │
│ │  với máy           │  │  4 mức khó        │     │
│ │ [Đấu thường][Hạng]│  │ [ Vào thao trường]│    │
│ └──────────────────┘  └──────────────────┘     │
│ ┌────────┐ ┌────────┐ ┌────────┐               │
│ │🔒 5V5  │ │🔒 3v3  │ │🔒 Cup  │  (nhỏ, mờ)    │
│ │ vòng sau│ │ vòng sau│ │ vòng sau│              │
│ └────────┘ └────────┘ └────────┘               │
└────────────────────────────────────────────────┘
```

## Thiết kế thẻ chế độ

Thẻ chơi được (2 thẻ lớn, hàng trên):
- Kích thước: mỗi thẻ ~46% chiều rộng màn hình, cao ~38% vùng nội dung.
- Trên cùng: icon lớn của chế độ (⚔ / 🎯) hoặc ảnh nền mờ là ảnh `front.png` của Pokémon chính của người chơi.
- Tên chế độ chữ lớn in đậm; dưới là 1 dòng mô tả ngắn (theo bảng trên).
- 1v1 PVP có 2 nút con xếp ngang: "Đấu thường" (nút viền) và "Đấu hạng" (nút đặc, màu nhấn) —
  vì đây là 2 lối vào khác nhau của cùng 1 chế độ (rank chỉ tính ở Đấu hạng).
- Trạng thái hover/nhấn: thẻ sáng viền, co nhẹ 98% khi chạm (cảm giác bấm thật).

Thẻ khóa (3 thẻ nhỏ, hàng dưới):
- Nền xám tối, toàn thẻ giảm độ sáng ~55%, icon 🔒 ở góc phải trên.
- Tên chế độ + đúng 1 dòng lý do (theo bảng). Không có nút, không bấm được (bấm vào không xảy ra gì —
  khác toast: thông tin đã nằm sẵn trên mặt thẻ).
- Hàng thẻ khóa có nhãn nhóm nhỏ phía trên: "Sắp mở".

Thẻ ẩn: Hỗn loạn đường giữa không xuất hiện ở bất kỳ đâu trong màn này vòng này.
Khi được mở ở vòng sau, vị trí dự kiến: thẻ nhỏ thứ 4 ở hàng khóa/chơi được tùy trạng thái lúc đó.

## Chữ (labels) chốt

- Tiêu đề màn: "CHỌN CHẾ ĐỘ"
- 1v1 PVP — mô tả: "Đấu 1 đấu 1 với máy" — nút: "Đấu thường" / "Đấu hạng"
- Thao trường — mô tả: "Luyện tập với bot · 4 mức khó: Đứng yên / Dễ / Thường / Khó" — nút: "Vào thao trường"
- Nhãn nhóm khóa: "Sắp mở"
- Dòng lý do khóa dùng đúng câu ở bảng trên, không dùng chữ "Sắp ra mắt" chung chung.
