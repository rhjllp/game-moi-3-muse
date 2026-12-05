# Gói Pokémon hoàn chỉnh — hướng dẫn cho Muse 1 (Muse 2 bàn giao)

Mỗi Pokémon trong thư mục này là một **pack hoàn chỉnh, lấy là dùng ngay** —
không cần đi tìm file ở nơi khác. Tổng: **201 pack**.

## Cấu trúc 1 pack — `design/pokemon-2d/<tên>/`

```
<tên>/
├── front.png  back.png  left.png  right.png
├── front-left.png  front-right.png  back-left.png  back-right.png   (8 ảnh góc tĩnh)
├── animations/
│   └── <TênHoạtẢnh>-Anim.png     (sheet PMD gốc, giữ nguyên tên)
├── AnimData.xml                   (bản gốc PMDCollab của đúng loài đó)
└── REPORT.md                      (báo cáo bàn giao 11 điểm của loài đó)
```

## Đọc `INDEX.json` (mục lục máy đọc, 201 mục)

Mỗi mục theo tên thư mục (viết thường, vd `pikachu`):

| Trường | Ý nghĩa |
|---|---|
| `name`, `dex` | Tên hiển thị và số Pokédex |
| `folder` | Đường dẫn pack, vd `design/pokemon-2d/pikachu/` |
| `angles` | 8 tên file ảnh góc (thứ tự: front, back, left, right, front-left, front-right, back-left, back-right) |
| `animations` | Map tên hoạt ảnh → `{file, frames, frameWidth, frameHeight, directions}`; trường phụ `copyOf` xuất hiện khi file là alias CopyOf của PMD (nội dung = sheet đích, chơi như hoạt ảnh đó) |
| `animData` | `true` = pack có AnimData.xml (cả 201 pack đều có) |
| `missing` | Hoạt ảnh thuộc bộ chính (Idle/Walk/Attack/Hurt/Hop/Faint/Shoot) mà pack **không có** |
| `complete` | `true` = đủ 8 ảnh góc + Idle/Walk/Attack/Hurt/Hop + AnimData.xml → **dùng được ngay cho gameplay chính**. Cả 201 pack đều `complete: true` |
| `full` | `true` = `complete` **và** có thêm cả Faint lẫn Shoot. Chỉ **43/201** pack đạt `full` — phần còn lại thiếu Faint và/hoặc Shoot do nguồn PMDCollab không có, xem mục dưới |

## Thứ tự hàng hướng trong mọi sheet

Mỗi sheet gồm các hàng hướng xếp từ trên xuống, đúng thứ tự PMD:

**Down, DownRight, Right, UpRight, Up, UpLeft, Left, DownLeft**

- Hàng `r` (0–7) bắt đầu tại `y = r × frameHeight`.
- Frame `c` trong hàng bắt đầu tại `x = c × frameWidth`.
- Số frame và kích thước frame của từng hoạt ảnh: xem `INDEX.json` hoặc bảng trong `REPORT.md` của loài; thời lượng từng frame (durations, tick PMD) nằm trong `AnimData.xml` đi kèm pack.

## Lưu ý quan trọng khi tích hợp

- **Run = Walk × 2.5**: PMD không có sheet Run riêng cho bất kỳ loài nào. Chạy = phát sheet Walk ở tốc độ 2.5×. Đừng tìm file Run — không tồn tại.
- **Faint thiếu ở 155/201 loài**: AnimData của PMDCollab không định nghĩa Faint cho các loài này và không có nguồn 8-hướng thay thế đã kiểm chứng. Muse 2 **không** giả lập bằng Hurt/Sleep. Khi cần hiệu ứng ngất cho các loài này, Muse 1 tự quyết phương án (vd giữ nguyên Hurt frame cuối) — danh sách chính xác nằm ở trường `missing` của `INDEX.json` và điểm 5 trong `REPORT.md` từng loài.
- **Shoot thiếu ở 7 loài**: Clefairy (35), Clefable (36), Pichu (172), Togepi (175), Togetic (176), Lucario (448) — nguồn không có; Zeraora (807) — nguồn không có Shoot, pack của nó có **QuickStrike** thay vai trò chiêu tầm xa (ghi rõ trong REPORT của Zeraora).
- **Alias CopyOf (25 file)**: ở 23 loài, `Shoot-Anim.png` là bản sao byte-identical của `Charge-Anim.png`; ở Beedrill và Dragonair, `Idle-Anim.png` là bản sao của `Walk-Anim.png`. Đây đúng là ngữ nghĩa CopyOf trong AnimData của PMD — cứ phát file theo tên hoạt ảnh là đúng. Chi tiết: `copyof-aliases.md`.
- Một số hoạt ảnh phụ có ít hơn 8 hướng trong nguồn (điển hình: Sleep = 1 hướng) — số hướng thật của từng hoạt ảnh nằm ở trường `directions` trong `INDEX.json`, không suy đoán.
- Ảnh góc tĩnh được cắt từ frame 0 của các hàng hướng thật của sheet Idle (không lật gương, không chế hướng).

## Giấy phép / credit

Toàn bộ sprite: **PMDCollab / SpriteCollab** — dùng miễn phí cho **fan game
phi thương mại, bắt buộc ghi credit PMDCollab/SpriteCollab**; **không** dùng
thương mại. Khi game hiển thị credit, ghi: "Pokémon sprites: PMDCollab /
SpriteCollab (sprites.pmdcollab.org)".
