# BOT 4 MỨC KHÓ — PokéArena 2D v17 (Muse 3)

File: `content/bot-difficulty.md`
Ngày: 2026-12-05
Trạng thái: **ĐÃ TẠO — ĐỀ XUẤT, CHƯA TEST VỚI FILE V17.** BRIEF chỉ ghi 4 mức tên, không ghi số liệu hành vi bot.

## 0. 4 mức khó trong BRIEF

Đứng yên / Dễ / Thường / Khó. Yêu cầu vòng này: 4 mức phải khác nhau rõ rệt, không chỉ đổi tên.

## 1. Bảng hành vi đề xuất

| Hành vi | Đứng yên | Dễ | Thường | Khó |
|---|---|---|---|---|
| Di chuyển | Không di chuyển | Đi chậm, đi thẳng vào người chơi | Di chuyển vừa, né chiêu mạnh thỉnh thoảng | Di chuyển nhanh, né chiêu mạnh, giữ khoảng cách theo tầm chiêu |
| Ra chiêu | Không ra chiêu | Ra chiêu ngẫu nhiên, cooldown xong mới ra, không combo | Ra chiêu theo cooldown, ưu tiên chiêu trúng | Ra chiêu đúng lúc: chiêu mạnh khi đối thủ choáng / hết khiên, chiêu cuối khi đối thủ dưới 50% HP |
| Dùng khiên | Không dùng | Hiếm khi dùng, dùng sai lúc | Dùng khi thấy chiêu mạnh bay tới (tỉ lệ ~50%) | Dùng đúng lúc, chặn chiêu cuối, dùng khiên sau khi bị đánh thường 2 lần (tránh choáng ×3) |
| Lướt / nhảy | Không dùng | Hiếm khi dùng | Dùng để né chiêu mạnh | Dùng để né + áp sát / rút lui đúng lúc |
| Tốc độ phản ứng | — | Chậm: 0,8–1,2 s sau khi người chơi ra chiêu | Vừa: 0,4–0,7 s | Nhanh: 0,15–0,3 s |
| Độ chính xác chiêu | — | Thấp: hay bắn trượt | Vừa | Cao: gần như luôn trúng nếu người chơi đứng yên |
| Dùng chiêu cuối | Không | Dùng ngay khi hết cooldown, kể cả lúc đối thủ đầy HP | Dùng khi đối thủ dưới 70% HP | Dùng khi đối thủ dưới 50% HP hoặc đang choáng |
| Sai lầm cố ý | — | Có: đứng yên 1–2 s sau mỗi chiêu | Ít | Không |

## 2. Âm thanh / hiệu ứng theo mức khó (Muse 3)

- Bot mức Khó khi né thành công: tiếng whoosh + hiệu ứng dash (PVFX dash) — người chơi nghe là biết bot vừa né.
- Bot mức Khó khi chặn chiêu cuối: tiếng shield block + `*_shield_01` sáng lên — người chơi biết chiêu cuối bị chặn, không tưởng game lỗi.
- Bot mức Dễ khi ra chiêu trượt: chỉ whoosh + chữ MISS, không tiếng nổ (theo chuẩn miss trong `content/skill-effects.md`).

## 3. Cách test bot (xem thêm `test/checklist.md`)

- Mỗi mức: chơi 5 trận với cùng 1 Pokémon (Charizard) vs cùng 1 bot (Eevee).
- Ghi lại: số trận thắng, thời gian trận trung bình, số lần bot dùng khiên đúng lúc, số lần bot né chiêu cuối.
- Mức Khó phải thắng người chơi mới ở tỉ lệ cao, mức Dễ phải thua người chơi mới ở tỉ lệ cao — nếu không, 4 mức chưa khác nhau rõ rệt.

## 4. Phần chưa hoàn thành

- [ ] Chưa có số liệu bot thật trong file v17 (tốc độ phản ứng, tỉ lệ né, logic ra chiêu).
- [ ] Chưa test tay 4 mức khó.
- [ ] Các con số giây / tỉ lệ % trong bảng là đề xuất, cần Muse 1 đối chiếu code v17 và sửa lại.
