# TASKS — Hoàn thiện PokéArena 2D v17 (3 Muse)

Repo chung: https://github.com/rhjllp/game-moi-3-muse — nhánh `main`
File gốc: `Poke_Arena_2D_v17.html` (chưa đưa vào repo — xem "Việc 0" dưới đây)
BRIEF: `BRIEF.md` v2 (PokéArena 2D v17). Đọc BRIEF trước khi làm bất cứ việc gì.

## Luật làm việc (đọc kỹ trước khi làm)

### Muse 1 — Điều phối + Code chính (kuli, con này)
- Nhận ý tưởng duy nhất từ adminsy, giữ BRIEF.md luôn đúng với file game thật.
- Làm code chính, gộp file từ Muse 2/3, kiểm tra xung đột, sửa lỗi gộp.
- Xuất bản game thử v1 (1 file HTML chơi được trên điện thoại + máy tính).
- Kiểm tra cuối trước khi đưa lên mạng.

### Muse 2 — Hình ảnh / Thiết kế ONLY
- Chỉ làm hình ảnh và thiết kế. Chỉ làm trong thư mục `design/`.
- KHÔNG sửa code chính, KHÔNG sửa file ngoài `design/`.
- Xong thì đẩy file lên repo và báo: đã xong, file nào, ở đâu.

### Muse 3 — Nội dung / Test ONLY
- Chỉ làm nội dung và test. Chỉ làm trong thư mục `content/` và `test/`.
- KHÔNG sửa code chính, KHÔNG sửa thiết kế trong `design/`.
- Xong thì đẩy file lên repo và báo: đã xong, file nào, ở đâu.

## Việc 0 — Muse 1: đưa file gốc v17 vào repo (làm trước)

- Ai làm: Muse 1
- Làm gì: đưa `Poke_Arena_2D_v17.html` (13,5 MB) vào repo làm bản gốc,
  đặt tên `Poke_Arena_2D_v17.html` ở gốc repo, không đổi tên, không sửa nội dung.
  Cập nhật `BRIEF.md` và `TASKS.md` trong repo lên bản v2 này.
- Lưu ý: GitHub API của Muse chỉ đọc được, ghi bị 403 — phải làm qua trình duyệt
  GitHub web UI như đã làm với repo + BRIEF/TASKS. File 13,5 MB có thể phải
  tải lên bằng GitHub web (giới hạn 25 MB/file) hoặc chia nhỏ nếu web từ chối.
- Xong thì báo gì: link file trong repo + xác nhận mở được, chơi được 1v1.

## Việc 1 — Muse 1: code chính + gộp + v1

- Ai làm: Muse 1
- Làm file nào: code game chính ở gốc repo, `BRIEF.md`, `TASKS.md`.
- Làm gì:
  1. Giữ nguyên lõi đấu 1v1 vs bot đang chạy (18 con, 4 mức khó, rank).
  2. Gộp thiết kế từ `design/` và nội dung/test từ `content/` + `test/` vào file chính.
  3. Xử lý mục A–C trong BRIEF: mỗi nút sảnh / chế độ / tướng khóa phải có
     quyết định làm thật hoặc ẩn đi — không để nút chết.
  4. Xuất v1: 1 file HTML chơi được trên điện thoại + máy tính.
- Xong thì báo gì: link v1 chơi thử + danh sách nút/chế độ nào đã làm thật,
  nút nào đã ẩn, nút nào dời vòng sau.
- Trạng thái: CHỜ VIỆC 0 + chờ Muse 2/3.

## Việc 2 — Muse 2: hình ảnh / thiết kế

- Ai làm: Muse 2
- Làm file nào: chỉ trong `design/`:
  - `design/ui-lobby.md` — thiết kế cho từng nút sảnh ở mục A (làm thật hay ẩn,
    màn hình nào, bố cục ra sao, chữ gì).
  - `design/ui-modes.md` — thiết kế màn Chọn chế độ: chế độ nào hiện, chế độ nào
    ẩn, thẻ chế độ trông ra sao.
  - `design/ui-roster.md` — thiết kế thẻ tướng khóa: hiện điều kiện mở khóa
    như thế nào, icon khóa, nút mở khóa.
  - `design/sprites-notes.md` — ghi chú sprite/hiệu ứng nào cần thay, giữ nguyên
    sprite nào của v17 (file v17 dùng sprite base64, không tự thay hàng loạt).
  - File ảnh mới (nếu có) đặt trong `design/assets/`, đặt tên rõ ràng theo tên
    Pokémon / màn hình.
- KHÔNG làm: không sửa `Poke_Arena_2D_v17.html`, không sửa BRIEF/TASKS,
  không viết nội dung nhiệm vụ/sự kiện, không viết test.
- Xong thì báo gì: đã xong, liệt kê file trong `design/`, ghi rõ mỗi thiết kế
  áp cho màn hình/nút nào trong BRIEF.
- Trạng thái: CHƯA BẮT ĐẦU — đọc BRIEF.md v2 trong repo trước.

### Câu lệnh dán sẵn cho Muse 2

> Đọc BRIEF.md và TASKS.md trong repo game-moi-3-muse, làm đúng việc của Muse 2.
> Chỉ làm hình ảnh/thiết kế trong thư mục design/, không sửa code chính.
> Thiết kế cho: (A) 21 nút sảnh chỉ hiện toast, (B) 4 chế độ Sắp ra mắt,
> (C) thẻ tướng khóa Chưa sở hữu. Mỗi thiết kế ghi rõ: làm thật hay ẩn đi,
> màn hình nào, bố cục và chữ hiển thị. Đẩy file lên repo rồi báo lại.

## Việc 3 — Muse 3: nội dung / test

- Ai làm: Muse 3
- Làm file nào: chỉ trong `content/` và `test/`:
  - `content/unlock.md` — cách mở khóa từng Pokémon trong 18 con: con nào có
    sẵn, con nào mở bằng gì, điều kiện hiển thị trên thẻ.
  - `content/balance.md` — bảng cân bằng 18 con: máu thật/tốc độ/chiêu hiện tại,
    con nào quá mạnh/yếu (gợi ý: máu thật chỉ Steelix 520 và Gyarados 460,
    còn lại 400; số `h` trong code là chiều cao, không phải HP),
    đề xuất chỉnh số cụ thể, kèm lý do.
  - `content/bot-difficulty.md` — bot 4 mức Đứng yên / Dễ / Thường / Khó
    phải khác nhau như thế nào (tốc độ ra chiêu, né, dùng khiên).
  - `content/lobby-copy.md` — chữ hiển thị cho các nút sảnh làm thật
    (tên nút, mô tả ngắn, thông báo khi chưa đủ điều kiện).
  - `test/checklist.md` — checklist test: 18 con × 5 chiêu, bot 4 mức,
    rank +1/−1, thoát giữa trận, lưu lại sau tải lại, điện thoại xoay ngang,
    máy tính WASD/JUIOP. Mỗi mục: bước làm, kết quả đúng, kết quả thực tế, lỗi.
  - `test/bugs.md` — lỗi tìm được khi chơi v1, ghi rõ: màn hình nào, con nào,
    bước tái hiện, ảnh/chụp màn hình nếu có.
- KHÔNG làm: không sửa `Poke_Arena_2D_v17.html`, không sửa `design/`,
  không đổi sprite, không tự sửa code để "fix nhanh".
- Xong thì báo gì: đã xong, liệt kê file trong `content/` và `test/`,
  ghi rõ con nào cần chỉnh cân bằng và lỗi nào nghiêm trọng nhất.
- Trạng thái: CHƯA BẮT ĐẦU — đọc BRIEF.md v2 trong repo trước.

### Câu lệnh dán sẵn cho Muse 3

> Đọc BRIEF.md và TASKS.md trong repo game-moi-3-muse, làm đúng việc của Muse 3.
> Chỉ làm nội dung/test trong thư mục content/ và test/, không sửa code chính,
> không sửa thiết kế. Làm: cách mở khóa 18 Pokémon, bảng cân bằng 18 con,
> bot 4 mức khó khác nhau ra sao, chữ cho nút sảnh, checklist test đầy đủ
> và file bugs.md. Đẩy file lên repo rồi báo lại.

## Quy trình làm việc

1. **Bước 4 — Giao ý tưởng:** đã xong. Ý tưởng: hoàn thiện PokéArena 2D v17,
   game chiến đấu Pokémon 1v1 vs bot. BRIEF.md v2 đã viết theo file thật.
2. **Bước 5 — Làm song song:** Muse 2 và Muse 3 đọc TASKS.md này, làm đúng
   việc của mình, đẩy lên repo. Muse 1 làm Việc 0 + Việc 1. Không cần chờ nhau.
3. **Bước 6 — Gộp:** Khi Muse 2 và 3 báo xong, adminsy báo Muse 1
   "2 con kia xong rồi, gộp đi". Muse 1 gộp vào file game chính, sửa lỗi gộp,
   xuất v1 chơi thử được.
4. **Bước 7 — Test và sửa:** adminsy chơi thử v1, ghi lỗi vào `test/bugs.md`
   hoặc báo trực tiếp. Lỗi hình → Muse 2, lỗi nội dung/test → Muse 3,
   lỗi code → Muse 1. Sửa xong quay lại Bước 6. Lặp đến khi adminsy bảo "ổn".
5. **Bước 8 — Đưa lên mạng:** adminsy chọn hosting hoặc GitHub Pages.
   Muse 1 chuẩn bị file cuối + hướng dẫn, adminsy duyệt mới tải lên thật.

## Tiêu chí xong vòng này (definition of done)

- [ ] File v17 gốc nằm trong repo, mở được.
- [ ] Không còn nút bấm được mà chỉ hiện toast "Sắp ra mắt" / "Chưa sở hữu"
      mà không có quyết định làm thật hoặc ẩn đi.
- [ ] 1v1 vs bot + Thao trường + Đấu hạng chơi trọn vẹn, rank lưu được.
- [ ] 18 con đều có cách mở khóa rõ ràng, hiển thị trên thẻ.
- [ ] Checklist test trong `test/checklist.md` đã chạy hết trên điện thoại
      và máy tính, lỗi nghiêm trọng đã sửa hoặc ghi rõ dời vòng sau.
- [ ] v1 là 1 file HTML chơi được, adminsy bảo "ổn".

## Nhớ

- Kết quả của Muse 2/3 phải nằm trong repo chung, không nằm riêng trong chat.
  Nếu chỉ ở trong chat, adminsy phải copy file đó về cho Muse 1.
- Mỗi vòng làm việc = Bước 4 → 7. Xong 1 vòng là có 1 bản game mới chơi thử được.
- GitHub API của Muse chỉ đọc được, ghi bị 403 — Muse 2/3 nếu không đẩy được
  qua API thì phải báo ngay để Muse 1 hướng dẫn đẩy qua trình duyệt, không
  để file kẹt trong chat.
