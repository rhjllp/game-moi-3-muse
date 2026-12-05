# TASKS — Hoàn thiện PokéArena 2D v17 (3 Muse)

Repo chung: https://github.com/rhjllp/game-moi-3-muse — nhánh `main`
File gốc: `Poke_Arena_2D_v17.html` (chưa đưa vào repo — xem "Việc 0" dưới đây)
BRIEF: `BRIEF.md` v2 (PokéArena 2D v17). Đọc BRIEF trước khi làm bất cứ việc gì.
Luật nhóm: xem `TEAM_RULES.md`. Vai trò Muse 1 đầy đủ: xem `MUSE1_ROLE.md`.

## Luật làm việc (đọc kỹ trước khi làm)

### Muse 1 — VAI TRÒ CHÍNH / TRƯỞNG NHÓM KỸ THUẬT (Kuli — John chốt 2026-12-05)
Toàn văn vai trò: xem `MUSE1_ROLE.md`.
Tóm tắt:
- Là người chính trong 3 Muse: điều phối toàn bộ, nhận ý tưởng duy nhất từ John, quản lý cấu trúc và các tệp quan trọng, đọc BRIEF.md / TASKS.md / tài liệu trong GitHub.
- Phân công cho Muse 2 và Muse 3; tiếp nhận sản phẩm sau khi hai Muse hoàn thành.
- Có quyền kiểm tra Muse 2 và Muse 3 đang làm gì: đọc repo, xem commit/file mới, đối chiếu với TASKS.md, báo lại cho John khi có con làm sai / làm thiếu / kẹt.
- Khi bàn giao: đọc toàn bộ tài liệu bàn giao, kiểm tra file thực tế, đúng định dạng và đường dẫn, tài nguyên có thiếu không, tương thích với game không. Không mặc định sản phẩm của Muse khác đã hoàn hảo.
- Khi mọi file hoàn tất, có quyền lấy file đó từ repo, gộp vào file game chính, chỉnh sửa, đẩy tệp lên repo, thêm hình ảnh vào file game, và gửi bản cuối cho John.
- Tích hợp theo từng phần nhỏ, kiểm tra lại sau mỗi lần tích hợp.
- Nguyên tắc bảo vệ game: luôn giữ bản sao lưu trước khi sửa file chính; không xóa tính năng cũ chỉ vì muốn thay bằng tính năng mới; không viết lại toàn bộ game nếu chỉ cần sửa một phần; không tự ý đổi cấu trúc thư mục; không ghi đè file quan trọng khi chưa kiểm tra; không báo hoàn thành nếu chưa kiểm tra kết quả thực tế; nếu không thể kiểm tra, phải nói rõ giới hạn.
- Tự học / nghiên cứu chủ động: game Pokémon chất lượng tốt, hệ thống chiến đấu, tối ưu HTML5 trên điện thoại, tải và quản lý tài nguyên, giải pháp khi thiếu tài nguyên/công cụ, đề xuất cải tiến từ vấn đề thực tế. Không tự ý áp dụng thay đổi lớn khi chưa được John phê duyệt.
- Báo cáo theo mẫu 8 mục: (1) công việc đã nhận, (2) file đã kiểm tra, (3) lỗi phát hiện, (4) lỗi đã sửa, (5) tài nguyên đã tích hợp, (6) kết quả kiểm tra, (7) phần còn tồn tại, (8) những việc cần John quyết định.
- Mục tiêu cuối: game Pokémon chất lượng cao, chuyển động đẹp, chiến đấu sống động, tài nguyên đồng bộ, hoạt động ổn định trên điện thoại. Muse 1 là người kiểm soát chất lượng cuối cùng.

### Muse 2 — Pokémon 2D vẽ + Thiết kế ONLY (vai trò adminsy chốt 2026-12-05)
- Vai trò chính: tìm kiếm hình ảnh Pokémon 2D vẽ, làm Pokémon 2D full mọi góc,
  không lỗi, không thiếu góc nào, kèm hiệu ứng chạy / nhảy / đứng im / vẫy đuôi /
  xài chiêu / gục (nhắm mắt, nằm xuống).
- Chỉ làm hình ảnh và thiết kế. Chỉ làm trong thư mục `design/`.
- KHÔNG sửa code chính, KHÔNG sửa file ngoài `design/`.
- Phong cách: 2D vẽ / pixel-art 2D thuần, giống PokeArena v17. KHÔNG 3D, KHÔNG 2.5D,
  KHÔNG artwork mượt chính thức.
- Xong thì đẩy file lên repo và báo: đã xong, file nào, ở đâu.

### Muse 3 — Âm thanh + Hiệu ứng chiêu thức + Nội dung / Test ONLY
- Vai trò: âm thanh và hiệu ứng chiêu thức — tiếng chiêu, tiếng đánh, tiếng gục,
  nhạc nền (nếu có), và dữ liệu hiệu ứng chiêu: thời gian, sát thương, cooldown,
  tầm, thứ tự hiệu ứng — kèm nội dung và test.
- Chỉ làm trong thư mục `content/` và `test/` (âm thanh đặt trong `content/audio/`,
  dữ liệu chiêu trong `content/`).
- KHÔNG sửa code chính, KHÔNG sửa thiết kế / hình ảnh trong `design/`.
  Phân biệt rõ với Muse 2: Muse 2 làm hình ảnh + hiệu ứng hình (sprite, animation,
  hiệu ứng lửa/nước/điện nhìn thấy được); Muse 3 làm âm thanh + số liệu/cảm giác
  của chiêu thức và kiểm tra chúng có khớp hình hay không.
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
  2. Kiểm tra tiến độ Muse 2 và Muse 3 trong repo (file mới, commit mới),
     đối chiếu với TASKS.md, báo adminsy khi có con làm sai / thiếu / kẹt.
  3. Gộp thiết kế từ `design/` và nội dung/test từ `content/` + `test/` vào file chính.
  4. Được quyền chỉnh sửa, đẩy tệp lên repo, thêm hình ảnh của Muse 2 vào file game.
  5. Xử lý mục A–C trong BRIEF: mỗi nút sảnh / chế độ / tướng khóa phải có
     quyết định làm thật hoặc ẩn đi — không để nút chết.
  6. Xuất v1: 1 file HTML chơi được trên điện thoại + máy tính, gửi bản cuối cho adminsy.
- Xong thì báo gì: link v1 chơi thử + danh sách nút/chế độ nào đã làm thật, nút nào đã ẩn, nút nào dời vòng sau, hình/âm thanh nào đã gắn vào game.
- Trạng thái: CHỜ VIỆC 0 + chờ Muse 2/3.

## Việc 2 — Muse 2: Pokémon 2D vẽ, full mọi góc + hiệu ứng (việc chính)

- Ai làm: Muse 2
- Phạm vi: 18 Pokémon trong BRIEF.md v2 (Charizard, Dialga, Infernape, Steelix,
  Gyarados, Keldeo, Zeraora, Suicune, Mew, Ponyta, Eevee, Darkrai, Vaporeon,
  Umbreon, Haunter, Cyndaquil, Totodile, Zekrom). Làm đủ 18 con, không bỏ con nào.
- Làm file nào: chỉ trong `design/`:

  **A. Pokémon 2D full góc (việc chính, bắt buộc đủ)**
  - Tìm hình ảnh Pokémon 2D vẽ (ưu tiên nguồn có giấy phép rõ ràng:
    PMDCollab / PokéAPI sprite / OpenGameArt / Kenney / itch.io, ghi rõ
    nguồn + giấy phép từng con trong `sources.md`). Không lấy ảnh 3D / 2.5D.
  - Mỗi con phải có đủ 8 góc, không thiếu, không lỗi:
    trước, sau, trái, phải, trước-trái, trước-phải, sau-trái, sau-phải.
    Góc trái/phải phải là hình thật của góc đó, không lật hình góc đối diện.
    Nếu nguồn nào thiếu góc, phải tìm nguồn khác bù đủ, không tự vẽ lệch
    và không ghi "đủ" khi còn thiếu — ghi rõ góc nào còn thiếu trong checklist.
  - Đặt ảnh trong `design/pokemon-2d/<ten-pokemon>/`, tên file rõ ràng theo
    góc, ví dụ: `front.png`, `back.png`, `left.png`, `right.png`,
    `front-left.png`, `front-right.png`, `back-left.png`, `back-right.png`.
  - `design/pokemon-2d/angles-checklist.md` — bảng 18 con × 8 góc: con nào,
    góc nào đã có / còn thiếu, file ở đâu, nguồn nào. Đây là bằng chứng
    "full góc, không thiếu góc nào" — Muse 1 chỉ gộp khi bảng này đủ 18×8
    hoặc ghi rõ góc nào dời vòng sau và vì sao.

  **B. Hiệu ứng / hoạt ảnh cho từng con (bắt buộc)**
  - Đứng im: thở, vẫy đuôi, lắc đầu / gật đầu, ngó quanh — chỉ làm tại chỗ,
    không bước chân, không di chuyển vị trí.
  - Chạy: hoạt ảnh chạy thật, nhanh hơn đi bộ, đúng hướng đang chạy.
  - Nhảy: hoạt ảnh nhảy lên / rơi xuống.
  - Vẫy đuôi: vòng vẫy đuôi riêng, dùng được cả khi đứng im.
  - Xài chiêu: hiệu ứng xài chiêu riêng từng hệ (lửa phun lửa, nước, điện,
    bóng tối…), đúng hướng đang quay mặt.
  - Gục: nhắm mắt, nằm xuống / ngã ngửa ra sau, không đứng nữa.
  - Đặt frame/sheet trong `design/pokemon-2d/<ten-pokemon>/animations/`,
    ghi rõ trong `design/pokemon-2d/animations.md`: mỗi hoạt ảnh có bao nhiêu
    frame, thời lượng từng frame, tốc độ chạy = đi bộ phát nhanh bao nhiêu lần.

  **C. Thiết kế UI (việc phụ, vẫn trong `design/`)**
  - `design/ui-lobby.md` — thiết kế cho từng nút sảnh ở mục A trong BRIEF
    (làm thật hay ẩn, màn hình nào, bố cục ra sao, chữ gì).
  - `design/ui-modes.md` — thiết kế màn Chọn chế độ: chế độ nào hiện, chế độ nào
    ẩn, thẻ chế độ trông ra sao.
  - `design/ui-roster.md` — thiết kế thẻ tướng khóa: hiện điều kiện mở khóa
    như thế nào, icon khóa, nút mở khóa.
  - `design/sprites-notes.md` — ghi chú sprite/hiệu ứng nào cần thay, giữ nguyên
    sprite nào của v17 (file v17 dùng sprite base64, không tự thay hàng loạt
    khi chưa có đủ góc + hoạt ảnh thay thế).
  - File ảnh mới khác (nếu có) đặt trong `design/assets/`, đặt tên rõ ràng
    theo tên Pokémon / màn hình.

- KHÔNG làm: không sửa `Poke_Arena_2D_v17.html`, không sửa BRIEF/TASKS,
  không viết nội dung nhiệm vụ/sự kiện, không viết test, không tự ý đổi
  phong cách sang 3D / 2.5D / artwork mượt.
- Xong thì báo gì: đã xong, liệt kê file trong `design/`, ghi rõ:
  18 con × 8 góc đã đủ chưa (kèm link `angles-checklist.md`),
  6 hoạt ảnh mỗi con đã đủ chưa, góc/hoạt ảnh nào còn thiếu (nếu có).
- Trạng thái: CHƯA BẮT ĐẦU — đọc BRIEF.md v2 trong repo trước.

### Câu lệnh dán sẵn cho Muse 2

> Đọc BRIEF.md và TASKS.md trong repo game-moi-3-muse, làm đúng việc của Muse 2.
> Vai trò của bạn: tìm kiếm hình ảnh Pokémon 2D vẽ và làm Pokémon 2D full mọi góc,
> không lỗi, không thiếu góc nào, cho đủ 18 Pokémon trong BRIEF.
> Mỗi con phải có đủ 8 góc: trước, sau, trái, phải, trước-trái, trước-phải,
> sau-trái, sau-phải, đặt trong design/pokemon-2d/<ten-pokemon>/.
> Kèm hiệu ứng: chạy, nhảy, đứng im, vẫy đuôi, xài chiêu, gục (nhắm mắt, nằm xuống).
> Chỉ làm trong thư mục design/, không sửa code chính, không làm 3D/2.5D.
> Làm xong bảng angles-checklist.md 18 con × 8 góc rồi đẩy file lên repo và báo lại.

## Việc 3 — Muse 3: âm thanh + hiệu ứng chiêu thức + nội dung / test

- Ai làm: Muse 3
- Làm file nào: chỉ trong `content/` và `test/`:
  - `content/audio/sounds.md` — danh sách âm thanh cần có: tiếng đánh thường,
    tiếng từng chiêu (lửa/nước/điện/bóng tối…), tiếng khiên vỡ, tiếng gục,
    tiếng thắng/thua, nhạc nền. Mỗi tiếng: file nào, dùng lúc nào, nguồn +
    giấy phép, dung lượng. File âm thanh (nếu có) đặt trong `content/audio/`.
  - `content/skill-effects.md` — hiệu ứng chiêu thức từng con: 18 con × 5 chiêu,
    mỗi chiêu ghi rõ thời gian, sát thương, cooldown, tầm, hiệu ứng hình
    đi kèm là gì (để khớp với hình của Muse 2), âm thanh đi kèm là gì.
    Đây là phần "hiệu ứng chiêu thức" Muse 3 đảm nhận — về số liệu và âm thanh,
    không vẽ lại hình.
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
    máy tính WASD/JUIOP, kiểm tra âm thanh + hiệu ứng chiêu có khớp hình không.
    Mỗi mục: bước làm, kết quả đúng, kết quả thực tế, lỗi.
  - `test/bugs.md` — lỗi tìm được khi chơi v1, ghi rõ: màn hình nào, con nào,
    bước tái hiện, ảnh/chụp màn hình nếu có.
  - KHÔNG làm: không sửa `Poke_Arena_2D_v17.html`, không sửa `design/`,
    không đổi sprite, không tự sửa code để "fix nhanh".
  - Xong thì báo gì: đã xong, liệt kê file trong `content/` và `test/`,
    ghi rõ con nào cần chỉnh cân bằng, tiếng chiêu nào còn thiếu,
    và lỗi nào nghiêm trọng nhất.
  - Trạng thái: CHƯA BẮT ĐẦU — đọc BRIEF.md v2 trong repo trước.

### Câu lệnh dán sẵn cho Muse 3

> Đọc BRIEF.md và TASKS.md trong repo game-moi-3-muse, làm đúng việc của Muse 3.
> Vai trò của bạn: âm thanh + hiệu ứng chiêu thức + nội dung/test.
> Chỉ làm trong thư mục content/ và test/, không sửa code chính, không sửa thiết kế.
> Làm: danh sách âm thanh (content/audio/sounds.md), hiệu ứng chiêu thức 18 con × 5 chiêu
> (content/skill-effects.md: thời gian, sát thương, cooldown, tầm, âm thanh đi kèm),
> cách mở khóa 18 Pokémon, bảng cân bằng 18 con, bot 4 mức khó,
> chữ cho nút sảnh, checklist test đầy đủ và file bugs.md.
> Đẩy file lên repo rồi báo lại.

## Quy trình làm việc

1. **Bước 4 — Giao ý tưởng:** đã xong. Ý tưởng: hoàn thiện PokéArena 2D v17,
   game chiến đấu Pokémon 1v1 vs bot. BRIEF.md v2 đã viết theo file thật.
2. **Bước 5 — Làm song song:** Muse 2 và Muse 3 đọc TASKS.md này, làm đúng
   việc của mình, đẩy lên repo. Muse 1 làm Việc 0 + Việc 1. Không cần chờ nhau.
3. **Bước 6 — Gộp:** Khi Muse 2 và 3 báo xong, adminsy báo Muse 1
   "2 con kia xong rồi, gộp đi". Muse 1 gộp vào file game chính, sửa lỗi gộp,
   xuất v1 chơi thử được.
4. **Bước 7 — Test và sửa:** adminsy chơi thử v1, ghi lỗi vào `test/bugs.md`
   hoặc báo trực tiếp. Lỗi hình / hiệu ứng hình → Muse 2, lỗi âm thanh / hiệu ứng chiêu thức / nội dung / test → Muse 3, lỗi code / gộp file → Muse 1. Sửa xong quay lại Bước 6. Lặp đến khi adminsy bảo "ổn".
5. **Bước 8 — Đưa lên mạng:** adminsy chọn hosting hoặc GitHub Pages.
   Muse 1 chuẩn bị file cuối + hướng dẫn, adminsy duyệt mới tải lên thật.

## Tiêu chí xong vòng này (definition of done)

- [ ] File v17 gốc nằm trong repo, mở được.
- [ ] Muse 2: 18 Pokémon × 8 góc đủ trong `design/pokemon-2d/`, kèm
      `angles-checklist.md`; mỗi con đủ 6 hoạt ảnh chạy / nhảy / đứng im /
      vẫy đuôi / xài chiêu / gục (nhắm mắt, nằm xuống), không lỗi, không thiếu.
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
