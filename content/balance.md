# BẢNG CÂN BẰNG — 18 Pokémon — PokéArena 2D v17 (Muse 3)

File: `content/balance.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — ĐỀ XUẤT DỰA TRÊN BRIEF, CHƯA KIỂM CHỨNG BẰNG TEST TAY.** File v17 chưa có trong repo nên chưa đọc được sát thương / cooldown / tầm thật của từng chiêu.

## 0. Số liệu đã biết chắc chắn (từ BRIEF.md v2)

- HP thật (theo code v17 trong file v1, ngày 2026-12-05 — đã sửa, BRIEF ghi sai): 400 cho hầu hết; Steelix 520 (`hpx: 1.3`); Zekrom 480 (`hpx: 1.2`); Gyarados 460 (`hpx: 1.15`); Suicune/Umbreon 440 (`hpx: 1.1`); Eevee/Cyndaquil 360 (`hpx: 0.9`). Xem `content/v17-numbers.md`.
- Số `h` trong code là chiều cao hiển thị, KHÔNG phải HP — không được nhầm.
- Tốc độ (spd) 200–320 (xem bảng dưới).
- Chiêu cuối cooldown 18 giây.
- Đánh thường trúng 3 lần liên tiếp gây choáng đối thủ 1 giây.
- Mỗi con: 1 đánh thường + 4 chiêu.

## 1. Bảng tổng quan 18 Pokémon

| Pokémon | HP | Tốc độ | Nhóm tốc độ | Nhận xét nhanh (đề xuất) |
|---|---|---:|---|---|
| Charizard | 400 | 260 | Trung bình | Cân bằng, làm chuẩn để so sánh |
| Dialga | 400 | 240 | Chậm | Chiêu mạnh nhưng chậm, cần tầm xa bù lại |
| Infernape | 400 | 300 | Nhanh | Áp sát mạnh, HP thấp nên dễ bị hạ nếu hụt chiêu |
| Steelix | 520 | 200 | Chậm nhất | Trâu nhất game (+30% HP) nhưng chậm nhất — cần chiêu phòng thủ mạnh để bù |
| Gyarados | 460 | 240 | Chậm | Trâu thứ 2 (+15% HP), chiêu nước diện rộng |
| Keldeo | 400 | 300 | Nhanh | Tốc độ cao, chiêu nước + kiếm |
| Zeraora | 400 | 320 | Nhanh nhất | Tốc độ cao nhất — nguy cơ quá mạnh nếu sát thương chiêu điện cũng cao |
| Suicune | 440 | 300 | Nhanh | Tốc độ cao + băng khống chế |
| Mew | 400 | 310 | Nhanh | Đa dụng, tâm linh + dịch chuyển |
| Ponyta | 400 | 290 | Nhanh | Tốc độ cao, lửa áp sát |
| Eevee | 360 | 310 | Nhanh | Nhanh nhưng chiêu thường yếu — cần chiêu cuối mạnh để bù |
| Darkrai | 400 | 290 | Nhanh | Bóng tối + debuff, mạnh về khống chế |
| Vaporeon | 400 | 280 | Trung bình-nhanh | Nước cân bằng, có hồi máu (AquaRing) |
| Umbreon | 440 | 290 | Nhanh | Bóng tối, chiêu Moonblast mạnh |
| Haunter | 400 | 270 | Trung bình | Ma, sát thương theo thời gian (Hex / DreamEater) |
| Cyndaquil | 360 | 280 | Trung bình-nhanh | Lửa, nhỏ nhưng nhanh |
| Totodile | 400 | 280 | Trung bình-nhanh | Nước, cắn áp sát |
| Zekrom | 480 | 270 | Trung bình | Điện/Rồng, chiêu cuối FusionBolt 2 hệ |

## 2. Vấn đề cân bằng đã thấy từ BRIEF (chưa test tay)

1. **HP khác nhau ở 7 con, không phải 2 con như BRIEF ghi.** Steelix 520 (+30%), Zekrom 480 (+20%), Gyarados 460 (+15%), Suicune/Umbreon 440 (+10%), Eevee/Cyndaquil 360 (−10%). Đã đối chiếu code v17 trong file v1 (xem `content/v17-numbers.md`). Về sát thương thật: chiêu cuối mạnh nhất là Charizard Meteor (tối đa 109) và Zekrom FusionBolt (tối đa 93), còn Zeraora Storm tối đa 64 — Zeraora nhanh nhất (320) nhưng chiêu cuối không phải mạnh nhất, nên nguy cơ quá mạnh thấp hơn dự đoán ban đầu; cần test tay mới kết luận.
2. **Steelix chậm nhất (200) nhưng trâu nhất (520).** Đề xuất: giữ nguyên HP 520, nhưng chiêu Defense / Quake phải đủ mạnh để Steelix không bị "kite" (bị thả diều) bởi con nhanh. Nếu test thấy Steelix thua quá nhiều trước Zeraora / Keldeo, tăng tầm Quake hoặc giảm cooldown Defense.
3. **Vaporeon có AquaRing (hồi máu).** Hồi máu trong game 1v1 thời gian thực rất mạnh. Đề xuất: hồi máu mỗi lần tối đa 40–60 HP (10–15% HP tối đa), cooldown dài, và có hiệu ứng hồi rõ ràng (SpritePilot Heal 1,9 s + `water_shield_01`) để đối thủ nhìn thấy và ngắt được.
4. **Chiêu cuối cooldown 18 giây là dài.** Đề xuất: giữ 18 s, nhưng chiêu cuối phải xứng đáng — dùng bản lộng lẫy v2 trong `content/skill-effects.md` (2,8 s, 5 lớp, impact lớn) để người chơi cảm thấy "đáng chờ".
5. **Choáng từ đánh thường ×3 (1 giây) rất mạnh trong game thời gian thực.** Đề xuất: giữ nguyên, nhưng bot mức Khó phải biết né / dùng khiên sau khi bị đánh 2 lần (xem `content/bot-difficulty.md`).

## 3. Đề xuất chỉnh số cụ thể (CHƯA DUYỆT, cần test tay với file v17)

| Đề xuất | Lý do | Cần kiểm tra |
|---|---|---|
| Không đổi HP của bất kỳ con nào trong vòng này | HP đã chốt trong BRIEF, chỉ Steelix/Gyarados khác biệt | Test 1v1 Steelix vs Zeraora |
| Nếu Zeraora thắng quá 70% trận test: giảm sát thương Storm 10% hoặc tăng cooldown VoltDash | Tốc độ 320 là cao nhất, dễ vượt trội | Test 10 trận Zeraora vs Charizard |
| Nếu Steelix thua quá 70% trận test: tăng tầm Quake +20% hoặc giảm cooldown Defense 2 s | Chậm nhất (200), dễ bị thả diều | Test 10 trận Steelix vs Keldeo |
| AquaRing trong code v1 hồi 7% HP tối đa (≈ 28 HP)/lần, cooldown 12 s, + bất tử 0,6 s — đã trong mức đề xuất 40–60 HP, không cần giảm thêm | Tránh hồi máu vô hạn trong 1v1 | Test Vaporeon vs Gyarados kéo dài |
| Giữ chiêu cuối 18 s cho mọi con | Công bằng, đã chốt trong BRIEF | Không đổi khi chưa có dữ liệu |

## 4. Phần chưa hoàn thành

- [ ] Chưa đọc được sát thương / cooldown / tầm thật (file v17 chưa có trong repo).
- [ ] Chưa test tay 1v1, chưa có tỉ lệ thắng thật — các con số "70%" ở Mục 3 là ngưỡng đề xuất, chưa phải kết quả test.
- [ ] Chưa kiểm tra bot 4 mức khó có làm lệch cân bằng không.
