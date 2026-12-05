# CHECKLIST TEST — PokéArena 2D v17 (Muse 3)

File: `test/checklist.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — CHƯA CHẠY TEST NÀO.** File v1 chưa có, file v17 chưa có trong repo, nên chưa chạy được mục nào dưới đây. Mỗi mục khi chạy xong phải ghi: bước làm, kết quả đúng, kết quả thực tế, lỗi (nếu có).

## 0. Cách ghi kết quả

- ✅ Pass — kết quả thực tế = kết quả đúng.
- ❌ Fail — ghi rõ lỗi vào `test/bugs.md` (màn hình, con nào, bước tái hiện).
- ⏭️ Skip — ghi rõ vì sao skip (ví dụ: tính năng dời vòng sau, đã ẩn nút).

## 1. Chiêu thức — 18 con × 5 chiêu = 90 chiêu

Lặp lại cho mỗi con, mỗi chiêu:
- [ ] Chiêu có ra đúng hiệu ứng hình không (đúng hệ, đúng hướng, không che Pokémon quá 0,35 s)?
- [ ] Âm thanh có khớp `impact_ms` không (tiếng nổ đúng lúc trừ HP)?
- [ ] Sát thương có đúng số trong file v17 không?
- [ ] Cooldown có đúng không (chiêu cuối 18 s)?
- [ ] Tầm chiêu có đúng không?

| Pokémon | Chiêu 1 | Chiêu 2 | Chiêu 3 | Chiêu 4 | Chiêu 5 (cuối) |
|---|---|---|---|---|---|
| Charizard | ☐ | ☐ | ☐ | ☐ | ☐ |
| Dialga | ☐ | ☐ | ☐ | ☐ | ☐ |
| Infernape | ☐ | ☐ | ☐ | ☐ | ☐ |
| Steelix | ☐ | ☐ | ☐ | ☐ | ☐ |
| Gyarados | ☐ | ☐ | ☐ | ☐ | ☐ |
| Keldeo | ☐ | ☐ | ☐ | ☐ | ☐ |
| Zeraora | ☐ | ☐ | ☐ | ☐ | ☐ |
| Suicune | ☐ | ☐ | ☐ | ☐ | ☐ |
| Mew | ☐ | ☐ | ☐ | ☐ | ☐ |
| Ponyta | ☐ | ☐ | ☐ | ☐ | ☐ |
| Eevee | ☐ | ☐ | ☐ | ☐ | ☐ |
| Darkrai | ☐ | ☐ | ☐ | ☐ | ☐ |
| Vaporeon | ☐ | ☐ | ☐ | ☐ | ☐ |
| Umbreon | ☐ | ☐ | ☐ | ☐ | ☐ |
| Haunter | ☐ | ☐ | ☐ | ☐ | ☐ |
| Cyndaquil | ☐ | ☐ | ☐ | ☐ | ☐ |
| Totodile | ☐ | ☐ | ☐ | ☐ | ☐ |
| Zekrom | ☐ | ☐ | ☐ | ☐ | ☐ |

## 2. Đánh thường + choáng + khiên + lướt + nhảy

- [ ] Đánh thường trúng 3 lần liên tiếp gây choáng đối thủ 1 giây?
- [ ] Khi choáng: có chữ "Choáng!" + stun stars + tiếng stun không?
- [ ] Giữ khiên có chặn được sát thương không? Khiên vỡ có tiếng glass break + chữ "Khiên vỡ!" không?
- [ ] Lướt có né được chiêu không? Nhảy có né được chiêu mặt đất không?
- [ ] Chí mạng: có flash trắng + hitstop + chữ "CRITICAL!" + số to hơn không?
- [ ] Trượt: chỉ whoosh + chữ "MISS", không có tiếng nổ?

## 3. Bot 4 mức khó

- [ ] Đứng yên: bot không di chuyển, không ra chiêu?
- [ ] Dễ: bot ra chiêu ngẫu nhiên, hay trượt, hiếm khi dùng khiên?
- [ ] Thường: bot dùng khiên ~50% khi thấy chiêu mạnh, né thỉnh thoảng?
- [ ] Khó: bot né chiêu mạnh, chặn chiêu cuối, dùng khiên sau 2 đòn đánh thường?
- [ ] 4 mức có khác nhau rõ rệt không (chơi 5 trận/mức, cùng Charizard vs Eevee)?

## 4. Rank + lưu trữ

- [ ] Thắng Đấu hạng +1 sao, thua −1 sao?
- [ ] Thoát giữa trận Đấu hạng −1 sao, có hộp xác nhận trước khi thoát?
- [ ] Đấu thường không tính rank?
- [ ] Tải lại trang: rank, tiền 🪙, tiến độ mở khóa còn nguyên không?

## 5. Điện thoại + máy tính

- [ ] Điện thoại xoay ngang: joystick + nút chiêu không bị che, không lỗi joystick?
- [ ] Điện thoại: file 13,5 MB tải có chậm / giật không?
- [ ] Máy tính: WASD di chuyển, J đánh thường, U I O P chiêu, L/K khiên/lướt?
- [ ] Chiêu cuối lộng lẫy v2 (2,8 s) có làm giật trên điện thoại không? (Nếu giật: cắt aftermath về 0,5 s.)

## 6. Âm thanh + hiệu ứng chiêu có khớp hình không (Muse 3)

- [ ] Mỗi chiêu: tiếng cast lúc bắt đầu + tiếng hệ lúc chạm (2 tiếng, không phải 1)?
- [ ] Tiếng lửa / nước / điện / băng / gió / đất / bóng tối có khác nhau rõ không?
- [ ] Hồi máu (AquaRing): tiếng Heal + hiệu ứng hồi rõ, đối thủ nhìn thấy được?
- [ ] Buff / Debuff: tiếng đi lên (buff) vs đi xuống (debuff) có phân biệt được không?
- [ ] Pokémon gục: tone trầm xuống 0,8–1,0 s, không dùng tiếng nổ lớn?
- [ ] Thắng / thua: victory / game over sting có phát không?
- [ ] Nhạc nền trận đấu có loop liền mạch, không click giữa 2 vòng loop?

## 7. Mở khóa + sảnh

- [ ] 6 con mở sẵn từ đầu có chơi được ngay không?
- [ ] Thẻ Pokémon khóa có hiện điều kiện mở khóa + tiến độ không?
- [ ] Bấm thẻ khóa khi chưa đủ điều kiện: có hiện rõ còn thiếu gì không (không phải toast chung chung)?
- [ ] Không còn nút bấm được mà chỉ hiện toast "Sắp ra mắt" / "Chưa sở hữu" mà không có quyết định làm thật hoặc ẩn đi?
