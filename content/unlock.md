# CÁCH MỞ KHÓA POKÉMON — PokéArena 2D v17 (Muse 3)

File: `content/unlock.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — ĐỀ XUẤT, CHƯA ĐƯỢC JOHN / MUSE 1 DUYỆT.** Đây là đề xuất để xử lý mục C trong BRIEF ("Tướng khóa 'Chưa sở hữu'"), không phải quyết định cuối.

## 0. Vấn đề cần giải quyết (theo BRIEF)

- Một số ô trong màn Tướng hiện 🔒 "Chưa sở hữu", bấm vào chỉ hiện toast "Gửi GIF … để thêm vào game".
- Yêu cầu vòng này: chốt cách mở khóa cho từng con, hiển thị điều kiện mở khóa ngay trên thẻ, không để toast chung chung.

## 1. Nguyên tắc đề xuất

1. Không khóa Pokémon mà người chơi cần để học game. Ít nhất 6 con mở sẵn từ đầu, đủ các hệ: Lửa, Nước, Điện, Thường, Bóng tối, Tâm linh.
2. Điều kiện mở khóa phải đọc được trong 1 câu trên thẻ, ví dụ: "Thắng 3 trận Đấu hạng" — không giấu điều kiện trong toast.
3. Không dùng tiền thật để mở khóa trong vòng này (BRIEF: không làm nạp tiền thật).
4. Tiền trong game đã có hiển thị tĩnh 🪙 121k / 💎 0 — đề xuất dùng 🪙 (tiền kiếm trong game), KHÔNG dùng 💎 cho mở khóa Pokémon trong vòng này, để tránh cảm giác pay-to-win.
5. Khi chưa đủ điều kiện: nút hiển thị tiến độ (ví dụ "2/3 trận thắng"), bấm vào hiện rõ còn thiếu gì, không hiện toast chung chung.

## 2. Bảng mở khóa đề xuất — 18 Pokémon

| Pokémon | Hệ | Trạng thái đề xuất | Điều kiện hiển thị trên thẻ |
|---|---|---|---|
| Charizard | Lửa | Có sẵn từ đầu | "Pokémon chính mặc định" |
| Eevee | Thường | Có sẵn từ đầu | "Có sẵn" |
| Ponyta | Lửa | Có sẵn từ đầu | "Có sẵn" |
| Totodile | Nước | Có sẵn từ đầu | "Có sẵn" |
| Cyndaquil | Lửa | Có sẵn từ đầu | "Có sẵn" |
| Zeraora | Điện | Có sẵn từ đầu | "Có sẵn" |
| Vaporeon | Nước | Thắng 3 trận Đấu thường | "Thắng 3 trận Đấu thường (0/3)" |
| Gyarados | Nước/Bay | Thắng 5 trận Đấu thường | "Thắng 5 trận Đấu thường (0/5)" |
| Keldeo | Nước/Đánh | Đạt rank Bạc | "Đạt rank Bạc" |
| Suicune | Nước/Băng | Đạt rank Vàng | "Đạt rank Vàng" |
| Mew | Tâm linh | Thắng 10 trận Đấu hạng | "Thắng 10 trận Đấu hạng (0/10)" |
| Dialga | Thép/Rồng | Đạt rank Bạch kim | "Đạt rank Bạch kim" |
| Darkrai | Bóng tối | Thắng 15 trận Đấu hạng | "Thắng 15 trận Đấu hạng (0/15)" |
| Umbreon | Bóng tối | 5.000 🪙 | "Mở bằng 5.000 🪙" |
| Haunter | Ma/Bóng tối | 5.000 🪙 | "Mở bằng 5.000 🪙" |
| Infernape | Lửa/Đánh | 8.000 🪙 | "Mở bằng 8.000 🪙" |
| Steelix | Thép/Đất | 8.000 🪙 | "Mở bằng 8.000 🪙" |
| Zekrom | Điện/Rồng | Đạt rank Kim cương | "Đạt rank Kim cương" |

## 3. Chữ hiển thị trên thẻ (đề xuất, xem thêm `content/lobby-copy.md`)

- Đã sở hữu: không hiện khóa, nút "Đặt làm Pokémon chính".
- Chưa sở hữu: icon 🔒 + 1 dòng điều kiện + thanh tiến độ (nếu điều kiện đếm được).
- Chưa đủ điều kiện, bấm vào: "Cần thắng thêm 2 trận Đấu hạng để mở Mew." — không dùng toast "Sắp ra mắt".
- Đủ điều kiện, bấm vào: nút "Mở khóa" → trừ 🪙 (nếu có) → hiệu ứng mở khóa (âm thanh: SpritePilot Summon 1,93 s + victory sting) → thẻ sáng lên.

## 4. Âm thanh / hiệu ứng mở khóa (Muse 3)

- Mở khóa thành công: Summon (SpritePilot, 1,93 s) + `light_column_01` (Sakuga) + victory sting ngắn.
- Không đủ điều kiện: tiếng error ngắn (Proving Ground UI error), không phát tiếng phép.

## 5. Phần chưa hoàn thành

- [ ] Chưa được John / Muse 1 duyệt — số trận / số 🪙 / rank trong bảng là đề xuất, chưa phải số trong game.
- [ ] Chưa biết trong v17 hiện có bao nhiêu con đang khóa thật (file v17 chưa có trong repo).
- [ ] Chưa có dữ liệu tiền 🪙 kiếm được mỗi trận là bao nhiêu, nên giá 5.000 / 8.000 🪙 chưa kiểm chứng được có hợp lý không.
