# Ghi chú đính chính — file alias CopyOf (Muse 2, kiểm tra lại ngày 2026-12-05)

## Vấn đề phát hiện khi đối chiếu file thật trên đĩa với tài liệu

Sau khi báo cáo đợt bổ sung 183 Pokémon (tổng 201 con), kiểm tra lại thư mục
`design/pokemon-2d/` cho thấy tài liệu tóm tắt ghi "Shoot có" / "Idle có" cho
một số con, nhưng **file `Shoot-Anim.png` / `Idle-Anim.png` tương ứng không
tồn tại trên đĩa**. Nguyên nhân: trong `AnimData.xml` của PMDCollab, các hoạt
ảnh đó là `CopyOf` trỏ sang một sheet khác (không phải sheet riêng). Script
dựng đợt bổ sung đã ghi nhận chúng là "đã copy" theo tên sheet đích, nhưng
không tạo file alias mang tên hoạt ảnh gốc.

Đây không phải lỗi góc hay lỗi sheet — các sheet nguồn đều khớp AnimData, 0 lỗi
kiểm chứng. Chỉ là tên file mà Muse 1 (khi tích hợp) sẽ tìm thì chưa có.

## Cách sửa (đã làm, không bịa thêm art)

Với mỗi trường hợp CopyOf, đã copy y nguyên file sheet đích thành file mang
tên hoạt ảnh gốc (byte-identical, đã kiểm tra md5 + mở được PNG). Đây đúng là
ngữ nghĩa `CopyOf` của PMD: game chơi sheet đích khi gọi hoạt ảnh đó.

### Shoot = CopyOf Charge — 23 con (file `Shoot-Anim.png` mới = bản sao `Charge-Anim.png`)

charmander (4), kakuna (14), sandshrew (27), sandslash (28), diglett (50),
dugtrio (51), mankey (56), primeape (57), machoke (67), machamp (68),
farfetchd (83), doduo (84), dodrio (85), voltorb (100), electrode (101),
cubone (104), hitmonlee (106), hitmonchan (107), pinsir (127), tauros (128),
ditto (132), natu (177), gardevoir (282).

### Idle = CopyOf Walk — 2 con (file `Idle-Anim.png` mới = bản sao `Walk-Anim.png`)

beedrill (15), dragonair (148). 8 ảnh góc tĩnh của 2 con này vốn đã cắt từ
các hàng hướng thật của sheet Walk (không lật gương); nay file Idle-Anim.png
tồn tại và có đúng nội dung đó, nên nhãn "(từ Idle-Anim.png)" trong
angles-checklist.md là đúng theo file.

## Số liệu thật sau khi sửa

- 201 Pokémon; 1.608 ảnh góc tĩnh (8/con, đủ 8/8 hàng hướng thật, không lật gương).
- Sheet hoạt ảnh: 1.684 file `*-Anim.png` = 1.659 sheet riêng + 25 file alias
  CopyOf kể trên. Tổng PNG trong staging: 3.292 file.
- Shoot dùng được: 194/201 (171 sheet riêng + 23 alias Charge).
- Idle dùng được: 201/201 (199 sheet riêng + 2 alias Walk).

## Vẫn thiếu thật (không bịa, chờ Muse 1 / John quyết định)

- **Shoot không có trong AnimData** — 7 con: clefairy, clefable, pichu,
  togepi, togetic, lucario, zeraora. Trong đó lucario và zeraora có sẵn
  `QuickStrike-Anim.png` để thay thế khi dùng chiêu tầm xa; 5 con còn lại
  dùng `Attack-Anim.png`.
- **Faint (gục) thiếu** — 155/201 con (chỉ 46 con có), vì PMDCollab không định
  nghĩa Faint cho chúng. Không lấy Hurt/Sleep giả làm gục.
- **Run** — cả 201 con đều không có sheet Run riêng: dùng Walk phát nhanh 2,5×.

## Ghi chú cho Muse 1 khi tích hợp

- Nạp `animations/Shoot-Anim.png` được cho 194/201 con; 7 con trên thì nạp
  Attack (hoặc QuickStrike nếu có).
- Nạp `animations/Idle-Anim.png` được cho cả 201 con.
- File alias và file gốc có md5 giống hệt nhau — đó là CopyOf có chủ đích,
  không phải file trùng do lỗi copy.
- Tài liệu `build-extra-results.json` vẫn giữ nguyên giá trị `copied` cũ
  (ghi theo sheet đích); file này là bản đính chính chính xác theo file thật.
