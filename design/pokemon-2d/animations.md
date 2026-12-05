# Animations — dữ liệu từng hoạt ảnh (Muse 2, Việc 2)

Số frame, kích thước frame, thời lượng (durations, đơn vị tick PMD — 1 tick = 1/60 giây trong dữ liệu AnimData gốc)
và số hàng hướng đều đọc trực tiếp từ `AnimData.xml` của PMDCollab/SpriteCollab và đối chiếu với kích thước PNG thực tế
(chiều rộng sheet ÷ bề rộng frame = số cột/frame; chiều cao sheet ÷ bề cao frame = số hàng hướng; tất cả đều khớp, 0 lỗi).

**Tốc độ chạy: Run = Walk × 2.5** cho cả 18 con (PMD không có sheet Run riêng).
Sheet đã copy vào `design/pokemon-2d/<tên>/animations/` giữ nguyên tên gốc `<Anim>-Anim.png`.
Mục CopyOf trong AnimData trỏ về sheet gốc ghi trong cột Ghi chú; file đã copy là sheet gốc đó.

## Charizard (Dex 6) — thư mục nguồn thư viện: sprite/0006

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 80×88 | 8 | 2, 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Faint | 4 | 48×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Hop | 10 | 48×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 64×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×48 | 8 | 15, 15, 15, 15 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 56×56 | 8 | 4, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×48 | 1 | 30, 35 | Sleep-Anim.png | — |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | 13 | 72×80 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 88×96 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dialga (Dex 483) — thư mục nguồn thư viện: sprite/0483

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 96×128 | 8 | 2, 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2, 1, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 72×112 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×128 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 72×160 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 80×120 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 72×104 | 8 | 80, 45 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 11 | 72×120 | 8 | 2, 4, 4, 6, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 72×104 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → RearUp | — |
| Scratch | 8 | 88×120 | 8 | 2, 2, 6, 2, 2, 4, 6, 2 | Scratch-Anim.png | — |
| Shoot | 12 | 72×120 | 8 | 1, 2, 8, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 64×64 | 1 | 30, 35 | Sleep-Anim.png | — |
| Swing | 9 | 88×112 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 72×104 | 8 | 12, 14, 12, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Infernape (Dex 392) — thư mục nguồn thư viện: sprite/0392

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×88 | 8 | 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 1, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×72 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×56 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 15 | 40×64 | 8 | 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 2, 3, 4, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| LookUp | 2 | 32×48 | 1 | 6, 6 | LookUp-Anim.png | — |
| MultiStrike | 15 | 80×96 | 8 | 2, 4, 1, 1, 2, 4, 2, 2, 4, 2, 2, 4, 2, 2, 2 | MultiStrike-Anim.png | — |
| Nod | 3 | 32×56 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Rotate | 9 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×56 | 8 | 2, 2, 8, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×48 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | 9 | 72×88 | 8 | 2, 6, 1, 1, 2, 6, 1, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×56 | 8 | 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Steelix (Dex 208) — thư mục nguồn thư viện: sprite/0208

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | 6 | 64×112 | 8 | 8, 2, 8, 2, 8, 2 | Appeal-Anim.png | — |
| Attack | 11 | 120×152 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 64×112 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | — | — | — | — | CopyOf → Appeal | — |
| Double | 16 | 80×128 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Emit | — | — | — | — | CopyOf → Appeal | — |
| Hop | 10 | 88×152 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 64×112 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 64×112 | 8 | 18, 8, 18, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 64×112 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 96×120 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 48×48 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 120×128 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 72×112 | 8 | 10, 14, 10, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Gyarados (Dex 130) — thư mục nguồn thư viện: sprite/0130

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 104×136 | 8 | 4, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 96×112 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 80×152 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 96×168 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 72×120 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 72×128 | 8 | 18, 8, 18, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 12 | 88×160 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 72×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → RearUp | — |
| Shoot | 12 | 104×128 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 72×112 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 136×128 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 88×128 | 8 | 10, 14, 10, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Keldeo (Dex 647) — thư mục nguồn thư viện: sprite/0647

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 32×40 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 11 | 32×48 | 8 | 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 4 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×56 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Zeraora (Dex 807) — thư mục nguồn thư viện: sprite/0807

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| Hop | 10 | 48×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 48×48 | 8 | 40, 2, 2, 4, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | — |
| QuickStrike | 15 | 112×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| RearUp | 12 | 48×56 | 8 | 4, 1, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Sleep | 2 | 40×32 | 1 | 30, 35 | Sleep-Anim.png | — |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | 9 | 64×72 | 8 | 2, 6, 1, 2, 2, 6, 1, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 88×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 48×40 | 8 | 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Suicune (Dex 245) — thư mục nguồn thư viện: sprite/0245

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×88 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 48×48 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | — | — | — | — | CopyOf → SpAttack | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 56×56 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | — |
| SpAttack | 12 | 48×56 | 8 | 2, 4, 1, 2, 6, 2, 2, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 10, 12, 10, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Mew (Dex 151) — thư mục nguồn thư viện: sprite/0151

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×88 | 8 | 2, 2, 1, 3, 1, 3, 2, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×56 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×48 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×56 | 8 | 12, 8, 12, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×88 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×40 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×56 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×56 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | — |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×64 | 8 | 2, 2, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 6 | 24×56 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 88×104 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×48 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | 10 | 32×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 6, 2 | Twirl-Anim.png | — |
| Wake | 5 | 32×48 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 6 | 40×64 | 8 | 8, 8, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ponyta (Dex 77) — thư mục nguồn thư viện: sprite/0077

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×48 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 9 | 32×40 | 1 | 4, 4, 4, 2, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 32×40 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×48 | 8 | 12, 2, 8 | Pose-Anim.png | — |
| Pull | 7 | 24×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| RearUp | 11 | 32×48 | 8 | 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 4 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×48 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Eevee (Dex 133) — thư mục nguồn thư viện: sprite/0133

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → TailWhip | — |
| Attack | 11 | 64×72 | 8 | 4, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×16 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×32 | 8 | 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×40 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | — |
| Pull | 7 | 40×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 8 | 32×40 | 8 | 4, 6, 4, 2, 4, 4, 4, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| TailWhip | 12 | 24×32 | 8 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | TailWhip-Anim.png | — |
| Trip | 5 | 40×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 9 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×32 | 8 | 8, 4, 14, 8, 4, 4 | Wake-Anim.png | — |
| Walk | 7 | 40×48 | 8 | 4, 4, 4, 4, 6, 2, 2 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Darkrai (Dex 491) — thư mục nguồn thư viện: sprite/0491

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 80×104 | 8 | 2, 2, 6, 1, 1, 1, 2, 4, 3, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×80 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×80 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 72×96 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×48 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×80 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 40×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×80 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×120 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×96 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 7 | 40×80 | 8 | 20, 6, 6, 20, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 40×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 32×112 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 32×64 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×64 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×72 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×72 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 4 | 32×80 | 8 | 4, 2, 2, 4 | Pose-Anim.png | — |
| Pull | 7 | 40×64 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| QuickStrike | 13 | 128×152 | 8 | 2, 2, 6, 1, 1, 1, 1, 1, 2, 4, 3, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| RearUp | 13 | 48×96 | 8 | 2, 2, 3, 4, 2, 2, 2, 2, 2, 4, 3, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 24 | 32×80 | 8 | 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×64 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×72 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×48 | 1 | 30, 35 | Sleep-Anim.png | — |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Swing | 9 | 80×104 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×72 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×48 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×72 | 8 | 8, 6, 15, 8, 9 | Wake-Anim.png | — |
| Walk | 8 | 40×80 | 8 | 7, 7, 9, 9, 9, 7, 7, 7 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Vaporeon (Dex 134) — thư mục nguồn thư viện: sprite/0134

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 56×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 40×56 | 8 | 60, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 11 | 40×56 | 8 | 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 56×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | — |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 104×104 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Umbreon (Dex 197) — thư mục nguồn thư viện: sprite/0197

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| Emit | — | — | — | — | CopyOf → Withdraw | — |
| EventSleep | 2 | 24×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 24×48 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×40 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | — |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 32×48 | 8 | 6, 2, 6, 4, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 9 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×40 | 8 | 8, 4, 14, 8, 4, 4 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 8 | 32×48 | 8 | 4, 6, 2, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Haunter (Dex 93) — thư mục nguồn thư viện: sprite/0093

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 72×80 | 8 | 2, 2, 2, 6, 2, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×56 | 8 | 14, 8, 14, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Lick | 13 | 64×72 | 8 | 2, 2, 4, 4, 2, 1, 2, 2, 2, 2, 2, 2, 2 | Lick-Anim.png | — |
| MultiStrike | 13 | 64×72 | 8 | 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 56×56 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 32×56 | 1 | 8, 8, 20, 8, 8, 20 | Sleep-Anim.png | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 10 | 32×56 | 8 | 6, 6, 6, 10, 6, 6, 6, 6, 10, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Cyndaquil (Dex 155) — thư mục nguồn thư viện: sprite/0155

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×32 | 8 | 40, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×24 | 8 | 12, 2, 8 | Pose-Anim.png | — |
| Pull | 7 | 24×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 32×48 | 8 | 3, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×24 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 24×24 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Totodile (Dex 158) — thư mục nguồn thư viện: sprite/0158

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 7 | 32×48 | 8 | 30, 4, 2, 6, 3, 2, 3 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | — |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 40×48 | 8 | 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | — |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | 9 | 64×72 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 4 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Zekrom (Dex 644) — thư mục nguồn thư viện: sprite/0644

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 88×136 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 72×88 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 88×112 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 72×144 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 80×104 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 72×96 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 72×96 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 96×88 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 56×40 | 1 | 30, 35 | Sleep-Anim.png | — |
| Swing | 9 | 112×136 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 72×104 | 8 | 10, 10, 15, 20, 10, 15 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Đợt bổ sung — theo lệnh trực tiếp của John

**Tốc độ chạy: Run = Walk × 2.5** cho các con dưới đây (PMD không có sheet Run riêng).

## Bulbasaur (Dex 1) — thư mục nguồn thư viện: sprite/0001

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×72 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| Dance | — | — | — | — | CopyOf → Shake | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 3 | 32×40 | 8 | 40, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×32 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | 6 | 24×32 | 8 | 6, 6, 6, 6, 6, 6 | Shake-Anim.png | — |
| Shoot | 6 | 32×32 | 8 | 12, 4, 4, 4, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×24 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×24 | 8 | 8, 4, 12, 4, 10, 4 | Wake-Anim.png | — |
| Walk | 6 | 40×40 | 8 | 4, 4, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ivysaur (Dex 2) — thư mục nguồn thư viện: sprite/0002

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 9 | 64×64 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | — | — | — | — | CopyOf → Shake | — |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×32 | 8 | 40, 12, 12, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | 6 | 32×32 | 8 | 6, 6, 6, 6, 6, 6 | Shake-Anim.png | — |
| Shoot | 6 | 32×40 | 8 | 12, 4, 4, 4, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Venusaur (Dex 3) — thư mục nguồn thư viện: sprite/0003

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×72 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | — | — | — | — | CopyOf → Shake | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×32 | 8 | 30, 16, 12, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | 6 | 40×40 | 8 | 6, 6, 6, 6, 6, 6 | Shake-Anim.png | — |
| Shoot | 6 | 40×40 | 8 | 12, 4, 4, 4, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 8, 16, 8, 16 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Charmander (Dex 4) — thư mục nguồn thư viện: sprite/0004

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×64 | 8 | 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 12, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Kick | 11 | 56×56 | 8 | 2, 6, 2, 4, 2, 2, 2, 2, 2, 2, 2 | Kick-Anim.png | — |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 9 | 56×56 | 8 | 2, 6, 2, 4, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Charmeleon (Dex 5) — thư mục nguồn thư viện: sprite/0005

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 2, 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 48×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×56 | 8 | 40, 2, 3, 3, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×96 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×48 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | 13 | 64×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 48×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×32 | 8 | 8, 6, 8, 8, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Squirtle (Dex 7) — thư mục nguồn thư viện: sprite/0007

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×32 | 8 | 30, 2, 2, 4, 4, 4, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 40×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 40×32 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×32 | 8 | 8, 6, 10, 8, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 12, 8, 12, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 7 | 32×16 | 8 | 20, 2, 2, 1, 1, 2, 2 | Withdraw-Anim.png | — |

## Wartortle (Dex 8) — thư mục nguồn thư viện: sprite/0008

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×72 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×40 | 8 | 40, 2, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Ricochet | 17 | 64×72 | 8 | 6, 2, 2, 4, 3, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Ricochet-Anim.png | — |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 9 | 32×40 | 8 | 2, 8, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 7 | 32×16 | 8 | 20, 2, 2, 1, 1, 2, 2 | Withdraw-Anim.png | — |

## Blastoise (Dex 9) — thư mục nguồn thư viện: sprite/0009

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×40 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 40×40 | 8 | 32, 12, 4, 4, 4, 4, 4, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Ricochet | 17 | 64×72 | 8 | 6, 2, 2, 4, 3, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Ricochet-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 6 | 48×56 | 8 | 4, 2, 6, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 14, 8, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 7 | 32×24 | 8 | 20, 2, 2, 1, 1, 2, 2 | Withdraw-Anim.png | — |

## Caterpie (Dex 10) — thư mục nguồn thư viện: sprite/0010

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×64 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 10 | 32×32 | 8 | 8, 8, 8, 8, 8, 8, 8, 4, 10, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 8 | 32×40 | 8 | 2, 2, 2, 2, 2, 1, 1, 6 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×64 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 3 | 32×32 | 8 | 10, 10, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Metapod (Dex 11) — thư mục nguồn thư viện: sprite/0011

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 10, 14, 10, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 32×48 | 8 | 4, 2, 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 10 | 32×48 | 8 | 4, 2, 2, 2, 2, 4, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Butterfree (Dex 12) — thư mục nguồn thư viện: sprite/0012

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 2, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| FlapAround | 24 | 32×56 | 8 | 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | FlapAround-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×56 | 8 | 8, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 16 | 40×56 | 8 | 2, 2, 1, 1, 1, 1, 1, 2, 2, 3, 6, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 35, 30 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 12 | 32×56 | 8 | 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Weedle (Dex 13) — thư mục nguồn thư viện: sprite/0013

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×64 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 40, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Jab | — | — | — | — | CopyOf → Strike | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 32×40 | 8 | 2, 2, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 11 | 72×72 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Strike-Anim.png | — |
| Swing | 9 | 80×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 3 | 32×40 | 8 | 8, 10, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Kakuna (Dex 14) — thư mục nguồn thư viện: sprite/0014

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 6, 1, 1, 1, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 24×40 | 8 | 40, 1, 1, 4, 1, 1 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 17 | 24×48 | 8 | 4, 3, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 4, 4, 2, 2 | Twirl-Anim.png | — |
| Walk | 5 | 24×40 | 8 | 8, 4, 4, 4, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Beedrill (Dex 15) — thư mục nguồn thư viện: sprite/0015

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 18 | 64×80 | 8 | 2, 2, 4, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 1 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 12 | 32×48 | 8 | 1, 3, 1, 3, 1, 3, 1, 3, 1, 3, 1, 3 | Hover-Anim.png | — |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | — | — | — | — | CopyOf → Walk | — |
| Jab | 14 | 72×80 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Jab-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 48×56 | 8 | 2, 2, 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×56 | 1 | 16, 8, 16, 16, 8, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Pidgey (Dex 16) — thư mục nguồn thư viện: sprite/0016

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×72 | 8 | 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×24 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×24 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×16 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| FlapAround | 18 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | FlapAround-Anim.png | — |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 9 | 32×32 | 1 | 4, 4, 4, 2, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 24×40 | 8 | 30, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×64 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×24 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×24 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×24 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×32 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×24 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 24×48 | 8 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×24 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×24 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×16 | 1 | 35, 30 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 24×24 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 24×24 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 5 | 32×32 | 8 | 6, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Pidgeotto (Dex 17) — thư mục nguồn thư viện: sprite/0017

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×80 | 8 | 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| FlapAround | 18 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | FlapAround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 2, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 32×56 | 8 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 6, 10, 6, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Pidgeot (Dex 18) — thư mục nguồn thư viện: sprite/0018

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×72 | 8 | 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| FlapAround | 18 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | FlapAround-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 2, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 32×64 | 8 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Rattata (Dex 19) — thư mục nguồn thư viện: sprite/0019

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×32 | 8 | 40, 2, 2, 2, 4, 2, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 32×40 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| TailWhip | 12 | 32×40 | 8 | 2, 2, 2, 2, 2, 4, 2, 2, 2, 2, 2, 2 | TailWhip-Anim.png | ✅ animations/TailWhip-Anim.png |
| Walk | 7 | 48×40 | 8 | 6, 4, 4, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Raticate (Dex 20) — thư mục nguồn thư viện: sprite/0020

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×72 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×48 | 8 | 30, 6, 3, 4, 3, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 32×40 | 8 | 2, 2, 4, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 35, 30 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| TailWhip | 8 | 32×32 | 8 | 3, 3, 3, 3, 3, 3, 3, 3 | TailWhip-Anim.png | ✅ animations/TailWhip-Anim.png |
| Walk | 6 | 40×48 | 8 | 4, 6, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Spearow (Dex 21) — thư mục nguồn thư viện: sprite/0021

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×80 | 8 | 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 11 | 24×48 | 8 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 1 | Hover-Anim.png | — |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 24×40 | 8 | 40, 2, 3, 4, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×48 | 8 | 2, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 5 | 32×40 | 8 | 6, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Fearow (Dex 22) — thư mục nguồn thư viện: sprite/0022

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×72 | 8 | 2, 2, 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 72×88 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 14 | 40×72 | 8 | 2, 3, 2, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 10 | 40×72 | 8 | 40, 20, 4, 4, 4, 4, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×64 | 8 | 3, 3, 3, 3, 1, 2, 2, 2, 2, 2, 2, 2, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 40×64 | 8 | 4, 5, 6, 4, 5, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ekans (Dex 23) — thư mục nguồn thư viện: sprite/0023

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×72 | 8 | 4, 2, 4, 6, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 56×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 48×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 48×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×48 | 8 | 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×32 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×104 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×48 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×48 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 40×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×56 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×64 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 64×64 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×48 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×48 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 48×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 48×56 | 8 | 8, 6, 8, 16, 4 | Wake-Anim.png | — |
| Walk | 6 | 40×48 | 8 | 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Arbok (Dex 24) — thư mục nguồn thư viện: sprite/0024

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×88 | 8 | 2, 4, 6, 2, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×56 | 8 | 32, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 72×72 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 6 | 40×56 | 8 | 6, 6, 8, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Pikachu (Dex 25) — thư mục nguồn thư viện: sprite/0025

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×48 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×48 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 40×56 | 8 | 40, 2, 3, 3, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×32 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 5 | 24×72 | 1 | 6, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 32×40 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| QuickStrike | 10 | 120×136 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shock | 13 | 48×64 | 8 | 8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | Shock-Anim.png | — |
| Shoot | 11 | 40×56 | 8 | 1, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 80×96 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×40 | 8 | 8, 6, 4, 14, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Raichu (Dex 26) — thư mục nguồn thư viện: sprite/0026

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 40×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×48 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 32×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 40×56 | 8 | 40, 2, 4, 4, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 5 | 32×80 | 1 | 6, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 32×40 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 48×64 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×48 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| QuickStrike | 10 | 128×136 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shock | 13 | 56×64 | 8 | 8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | Shock-Anim.png | — |
| Shoot | 11 | 40×56 | 8 | 1, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×48 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×48 | 8 | 8, 6, 6, 12, 10 | Wake-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Sandshrew (Dex 27) — thư mục nguồn thư viện: sprite/0027

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×16 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 24×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 40, 2, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 4, 4, 4 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 1, 3, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 64×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×32 | 8 | 8, 4, 14, 8, 4, 4 | Wake-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 6, 10, 6, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 5 | 24×24 | 8 | 16, 2, 2, 2, 6 | Withdraw-Anim.png | — |

## Sandslash (Dex 28) — thư mục nguồn thư viện: sprite/0028

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 25, 10, 25, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×40 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 72×88 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 5 | 32×40 | 8 | 16, 2, 2, 2, 6 | Withdraw-Anim.png | — |

## Nidoran-F (Dex 29) — thư mục nguồn thư viện: sprite/0029

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 24×40 | 8 | 24, 6, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiScratch | 12 | 64×64 | 8 | 2, 4, 1, 1, 2, 2, 1, 4, 2, 2, 2, 2 | MultiScratch-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 32×40 | 8 | 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 7 | 40×48 | 8 | 6, 4, 4, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Nidorina (Dex 30) — thư mục nguồn thư viện: sprite/0030

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×40 | 8 | 40, 2, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiScratch | 15 | 72×72 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1 | MultiScratch-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×40 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×32 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Nidoqueen (Dex 31) — thư mục nguồn thư viện: sprite/0031

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 9 | 72×80 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×40 | 8 | 20, 6, 6, 6, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiScratch | 12 | 72×80 | 8 | 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 1, 1 | MultiScratch-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 48×56 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Nidoran-M (Dex 32) — thư mục nguồn thư viện: sprite/0032

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → Emit | — |
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Emit | 12 | 32×48 | 8 | 2, 2, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2 | Emit-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×48 | 8 | 30, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×48 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Emit | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 40×48 | 8 | 6, 6, 5, 6, 6, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Nidorino (Dex 33) — thư mục nguồn thư viện: sprite/0033

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → Emit | — |
| Attack | 11 | 72×88 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Emit | 12 | 40×48 | 8 | 1, 1, 3, 1, 1, 4, 3, 3, 2, 2, 3, 3 | Emit-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 10 | 40×40 | 8 | 40, 10, 2, 2, 2, 2, 2, 2, 2, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 56×64 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Emit | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×40 | 8 | 6, 12, 6, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Nidoking (Dex 34) — thư mục nguồn thư viện: sprite/0034

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×80 | 8 | 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×48 | 8 | 35, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 14 | 40×64 | 8 | 1, 2, 2, 2, 2, 1, 2, 4, 4, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → RearUp | — |
| Shoot | 15 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Sound | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 14, 8, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Clefairy (Dex 35) — thư mục nguồn thư viện: sprite/0035

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | 6 | 32×40 | 8 | 6, 4, 6, 4, 6, 4 | Dance-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×40 | 8 | 30, 3, 4, 5, 4, 3 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 24×40 | 8 | 8, 4, 8, 4, 8, 4, 8, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 11 | 24×40 | 8 | 1, 2, 4, 2, 1, 4, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Clefable (Dex 36) — thư mục nguồn thư viện: sprite/0036

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | 6 | 32×40 | 8 | 6, 4, 6, 4, 6, 4 | Dance-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×48 | 8 | 30, 6, 6, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 32×48 | 8 | 8, 6, 6, 6, 8, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 22 | 32×48 | 8 | 1, 1, 2, 2, 2, 2, 4, 1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1 | Withdraw-Anim.png | — |

## Vulpix (Dex 37) — thư mục nguồn thư viện: sprite/0037

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → RearUp | — |
| Attack | 11 | 72×72 | 8 | 4, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×24 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×32 | 8 | 40, 12, 20, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×40 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| RearUp | 13 | 32×40 | 8 | 2, 2, 3, 2, 2, 2, 3, 2, 3, 2, 3, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×40 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×32 | 8 | 8, 4, 14, 8, 4, 4 | Wake-Anim.png | — |
| Walk | 5 | 32×40 | 8 | 6, 4, 4, 4, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ninetales (Dex 38) — thư mục nguồn thư viện: sprite/0038

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → RearUp | — |
| Attack | 9 | 64×72 | 8 | 2, 4, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 11 | 40×96 | 8 | 2, 1, 2, 3, 3, 3, 3, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 40×40 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 32×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 32×40 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| RearUp | 13 | 32×56 | 8 | 2, 2, 3, 2, 2, 2, 3, 2, 3, 2, 3, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×40 | 8 | 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 40×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×40 | 8 | 8, 6, 14, 6, 10 | Wake-Anim.png | — |
| Walk | 4 | 40×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Jigglypuff (Dex 39) — thư mục nguồn thư viện: sprite/0039

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×80 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×24 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×16 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 24×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 24×32 | 8 | 25, 8, 15, 8, 15 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×40 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Slam | 12 | 72×80 | 8 | 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 5 | 32×40 | 8 | 6, 4, 4, 4, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 11 | 24×40 | 8 | 1, 2, 4, 2, 1, 4, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Wigglytuff (Dex 40) — thư mục nguồn thư viện: sprite/0040

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 4, 6, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×56 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | 14 | 72×72 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 11 | 32×56 | 8 | 1, 2, 4, 2, 1, 4, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Zubat (Dex 41) — thư mục nguồn thư viện: sprite/0041

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×80 | 8 | 2, 3, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | — | — | — | — | CopyOf → Shoot | — |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×56 | 8 | 10, 6, 6, 6, 6, 6, 6, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 32×56 | 8 | 6, 6, 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Golbat (Dex 42) — thư mục nguồn thư viện: sprite/0042

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×88 | 8 | 2, 3, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×88 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 15 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×56 | 8 | 6, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×96 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 40×64 | 8 | 6, 6, 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Oddish (Dex 43) — thư mục nguồn thư viện: sprite/0043

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 72×80 | 8 | 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 24×40 | 8 | 30, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 48×40 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 19 | 24×48 | 8 | 2, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2 | Twirl-Anim.png | — |
| Walk | 8 | 24×40 | 8 | 8, 4, 8, 6, 8, 4, 8, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Gloom (Dex 44) — thư mục nguồn thư viện: sprite/0044

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 72×80 | 8 | 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×32 | 8 | 30, 8, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 48×40 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 18 | 32×56 | 8 | 6, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2 | Twirl-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Vileplume (Dex 45) — thư mục nguồn thư viện: sprite/0045

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 72×72 | 8 | 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 12 | 32×40 | 8 | 30, 3, 3, 8, 3, 3, 30, 3, 3, 8, 3, 3 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 40×48 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 35, 30 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 18 | 32×56 | 8 | 6, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2 | Twirl-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Paras (Dex 46) — thư mục nguồn thư viện: sprite/0046

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×72 | 8 | 2, 2, 4, 1, 3, 3, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×40 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×24 | 8 | 24, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 1, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 64×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×24 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Parasect (Dex 47) — thư mục nguồn thư viện: sprite/0047

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 19 | 72×72 | 8 | 2, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 3 | 32×32 | 8 | 40, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 1, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 80×80 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Venonat (Dex 48) — thư mục nguồn thư viện: sprite/0048

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 1, 1, 2, 3, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×40 | 8 | 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×24 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 6 | 56×64 | 8 | 2, 8, 1, 2, 4, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | 14 | 24×56 | 8 | 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 4, 2 | Twirl-Anim.png | — |
| Wake | 5 | 32×40 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 5 | 32×48 | 8 | 8, 6, 6, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Venomoth (Dex 49) — thư mục nguồn thư viện: sprite/0049

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 2, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| FlapAround | 16 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | FlapAround-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×56 | 8 | 12, 12, 12, 12, 12, 12, 12, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 20 | 40×48 | 8 | 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×48 | 1 | 30, 8, 8, 30, 8, 8 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 12 | 40×48 | 8 | 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Diglett (Dex 50) — thư mục nguồn thư viện: sprite/0050

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 9 | 64×56 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 7 | 32×24 | 8 | 2, 10, 2, 2, 2, 2, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 32×32 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×24 | 8 | 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Pose | 4 | 24×24 | 8 | 8, 3, 3, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 3 | 40×40 | 8 | 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dugtrio (Dex 51) — thư mục nguồn thư viện: sprite/0051

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 9 | 80×72 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 7 | 40×40 | 8 | 2, 10, 2, 2, 2, 2, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×40 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×32 | 8 | 12, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Pose | 4 | 32×32 | 8 | 8, 3, 3, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Charge | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 3 | 56×48 | 8 | 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Meowth (Dex 52) — thư mục nguồn thư viện: sprite/0052

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×32 | 8 | 12, 12, 12, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| MultiStrike | 13 | 64×72 | 8 | 2, 2, 2, 2, 2, 4, 2, 4, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Nod | 3 | 24×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 24×40 | 8 | 2, 1, 2, 3, 3, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 9 | 64×72 | 8 | 8, 1, 1, 1, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 24×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 6, 10, 6, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Persian (Dex 53) — thư mục nguồn thư viện: sprite/0053

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 16 | 64×80 | 8 | 2, 2, 6, 2, 2, 1, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 1 | 32×48 | 8 | 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×56 | 8 | 2, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×16 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Charge | — |
| Strike | 13 | 72×88 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Psyduck (Dex 54) — thư mục nguồn thư viện: sprite/0054

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×72 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×40 | 8 | 16, 20, 16, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiScratch | 12 | 64×80 | 8 | 1, 1, 6, 2, 6, 2, 4, 2, 4, 2, 2, 2 | MultiScratch-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 32×48 | 8 | 2, 4, 5, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Golduck (Dex 55) — thư mục nguồn thư viện: sprite/0055

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×80 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 40, 20, 40, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiScratch | 11 | 72×80 | 8 | 4, 2, 2, 2, 2, 6, 2, 2, 2, 2, 2 | MultiScratch-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 40×56 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Mankey (Dex 56) — thư mục nguồn thư viện: sprite/0056

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×80 | 8 | 2, 4, 4, 2, 2, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Chop | — | — | — | — | CopyOf → MultiStrike | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×56 | 8 | 40, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiStrike | 16 | 72×80 | 8 | 2, 4, 1, 1, 2, 2, 2, 2, 1, 2, 1, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 14 | 32×64 | 8 | 2, 6, 2, 2, 1, 2, 2, 2, 1, 1, 1, 2, 4, 2 | Twirl-Anim.png | — |
| Walk | 8 | 32×56 | 8 | 8, 4, 4, 4, 8, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Primeape (Dex 57) — thư mục nguồn thư viện: sprite/0057

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×56 | 8 | 22, 4, 6, 4, 22, 4, 6, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiStrike | 14 | 72×80 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 72×80 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Growlithe (Dex 58) — thư mục nguồn thư viện: sprite/0058

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×80 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 3 | 40×48 | 8 | 40, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | 13 | 40×56 | 8 | 2, 2, 3, 3, 3, 2, 4, 2, 2, 2, 2, 2, 2 | Rumble-Anim.png | — |
| Shoot | 12 | 40×40 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Rumble | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Arcanine (Dex 59) — thư mục nguồn thư viện: sprite/0059

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×88 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 1 | 40×48 | 8 | 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| QuickStrike | 13 | 120×136 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | 13 | 40×64 | 8 | 2, 2, 3, 3, 3, 2, 4, 2, 2, 2, 2, 2, 2 | Rumble-Anim.png | — |
| Shoot | 12 | 48×56 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Rumble | — |
| Swing | 9 | 72×96 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Poliwag (Dex 60) — thư mục nguồn thư viện: sprite/0060

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | 14 | 40×56 | 8 | 1, 2, 4, 2, 1, 1, 4, 1, 2, 4, 2, 1, 1, 4 | Appeal-Anim.png | — |
| Attack | 11 | 72×72 | 8 | 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×40 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 40×48 | 8 | 30, 8, 6, 6, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | — | — | — | — | CopyOf → Appeal | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×48 | 8 | 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 5 | 32×40 | 8 | 8, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Poliwhirl (Dex 61) — thư mục nguồn thư viện: sprite/0061

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×40 | 8 | 40, 2, 4, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 6 | 32×48 | 8 | 6, 6, 6, 6, 6, 6 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 56×72 | 8 | 1, 1, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Poliwrath (Dex 62) — thư mục nguồn thư viện: sprite/0062

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 72×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 2, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 6 | 40×56 | 8 | 6, 6, 6, 6, 6, 6 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 48×72 | 8 | 1, 1, 2, 2, 2, 1, 1, 6, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Abra (Dex 63) — thư mục nguồn thư viện: sprite/0063

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×80 | 8 | 4, 2, 4, 1, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 24×48 | 8 | 24, 8, 8, 24, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Jab | — | — | — | — | CopyOf → Strike | — |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×56 | 8 | 2, 2, 2, 2, 2, 6, 1, 1, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Charge | — |
| Strike | 9 | 72×64 | 8 | 4, 6, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×40 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 8 | 32×48 | 8 | 8, 10, 8, 10, 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Kadabra (Dex 64) — thư mục nguồn thư viện: sprite/0064

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 9 | 40×56 | 8 | 4, 4, 6, 6, 6, 6, 6, 6, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×56 | 8 | 2, 3, 4, 4, 3, 1, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 12 | 40×56 | 8 | 2, 2, 2, 3, 3, 3, 3, 3, 3, 2, 2, 2 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Alakazam (Dex 65) — thư mục nguồn thư viện: sprite/0065

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 1, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×48 | 8 | 6, 6, 6, 6, 6, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×48 | 8 | 2, 2, 4, 6, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 9 | 32×48 | 8 | 2, 2, 6, 2, 4, 2, 2, 2, 4 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Machop (Dex 66) — thư mục nguồn thư viện: sprite/0066

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×40 | 8 | 40, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Kick | 11 | 64×80 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 4 | Kick-Anim.png | — |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 5 | 32×32 | 8 | 10, 8, 12, 8, 4 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 24×40 | 8 | 2, 3, 6, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×24 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 9 | 64×72 | 8 | 4, 6, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 9 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 4, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Machoke (Dex 67) — thư mục nguồn thư viện: sprite/0067

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 4, 2, 2, 2, 2, 2, 2, 3, 1, 1, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Kick | 12 | 72×80 | 8 | 2, 2, 2, 2, 6, 2, 2, 2, 2, 2, 4, 2 | Kick-Anim.png | — |
| Punch | 9 | 64×80 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 4 | Punch-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Machamp (Dex 68) — thư mục nguồn thư viện: sprite/0068

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×88 | 8 | 2, 2, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 10 | 40×48 | 8 | 40, 2, 2, 2, 2, 2, 2, 2, 2, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Kick | 13 | 72×96 | 8 | 4, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Kick-Anim.png | — |
| Punch | 11 | 72×88 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Punch-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Bellsprout (Dex 69) — thư mục nguồn thư viện: sprite/0069

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×32 | 8 | 20, 22 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 40×48 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 10 | 72×88 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Weepinbell (Dex 70) — thư mục nguồn thư viện: sprite/0070

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×32 | 8 | 16, 8, 16, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiStrike | 13 | 72×64 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×48 | 8 | 2, 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×32 | 1 | 12, 10, 12, 12, 10, 12 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Victreebel (Dex 71) — thư mục nguồn thư viện: sprite/0071

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 9 | 32×56 | 8 | 35, 3, 3, 5, 5, 5, 3, 3, 3 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 56×64 | 8 | 2, 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 14 | 64×72 | 8 | 2, 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×56 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Tentacool (Dex 72) — thư mục nguồn thư viện: sprite/0072

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×72 | 8 | 2, 2, 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 7 | 24×48 | 8 | 4, 8, 8, 4, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 7 | 48×56 | 8 | 8, 1, 2, 6, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | 12 | 64×72 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Slam | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 10 | 40×56 | 8 | 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Twirl-Anim.png | — |
| Walk | 4 | 24×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Tentacruel (Dex 73) — thư mục nguồn thư viện: sprite/0073

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×72 | 8 | 2, 2, 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 7 | 32×48 | 8 | 6, 10, 10, 6, 10, 10, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×48 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | 12 | 64×80 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Slam | — |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Geodude (Dex 74) — thư mục nguồn thư viện: sprite/0074

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×24 | 8 | 8, 12, 8, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Punch | 9 | 64×72 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2 | Punch-Anim.png | — |
| Rotate | 9 | 32×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 48×40 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 32×32 | 1 | 9, 8, 20, 9, 8, 20 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Graveler (Dex 75) — thư mục nguồn thư viện: sprite/0075

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| Double | 16 | 64×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 40×48 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → Shoot | — |
| Shoot | 12 | 40×72 | 8 | 4, 1, 2, 4, 4, 2, 1, 1, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | 12 | 72×80 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Special0 | 6 | 24×40 | 8 | 6, 6, 6, 6, 6, 6 | Special0-Anim.png | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 6, 10, 6, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Golem (Dex 76) — thư mục nguồn thư viện: sprite/0076

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 72×80 | 8 | 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×40 | 8 | 30, 25 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×40 | 8 | 2, 2, 2, 2, 2, 4, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Special0 | 6 | 24×32 | 8 | 6, 6, 6, 6, 6, 6 | Special0-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 5 | 24×32 | 8 | 16, 2, 2, 2, 6 | Withdraw-Anim.png | — |

## Rapidash (Dex 78) — thư mục nguồn thư viện: sprite/0078

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×88 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 14 | 40×56 | 8 | 60, 10, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 11 | 40×72 | 8 | 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 4 | RearUp-Anim.png | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×56 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Slowpoke (Dex 79) — thư mục nguồn thư viện: sprite/0079

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×64 | 8 | 2, 4, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 40, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×40 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×16 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Slowbro (Dex 80) — thư mục nguồn thư viện: sprite/0080

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → Shake | — |
| Attack | 18 | 64×72 | 8 | 6, 6, 1, 1, 1, 2, 2, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 1 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 40×40 | 8 | 30, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | 11 | 40×64 | 8 | 4, 2, 1, 2, 3, 3, 3, 3, 2, 1, 2 | Shake-Anim.png | — |
| Shoot | 13 | 48×48 | 8 | 8, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Magnemite (Dex 81) — thư mục nguồn thư viện: sprite/0081

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 19 | 72×72 | 8 | 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 10, 14, 10, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 7 | 32×32 | 8 | 2, 2, 6, 1, 2, 4, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×32 | 1 | 20, 8, 8, 20, 8, 8 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 11 | 32×40 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 24×32 | 8 | 8, 6, 6, 8, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Magneton (Dex 82) — thư mục nguồn thư viện: sprite/0082

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 14, 10, 14, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 7 | 32×48 | 8 | 2, 2, 6, 1, 2, 4, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×48 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 11 | 32×48 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 32×48 | 8 | 8, 8, 8, 8, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Farfetch'd (Dex 83) — thư mục nguồn thư viện: sprite/0083

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 88×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 30, 12, 30, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 72×80 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×32 | 8 | 6, 12, 6, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Doduo (Dex 84) — thư mục nguồn thư viện: sprite/0084

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 80×72 | 8 | 1, 2, 4, 3, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×40 | 8 | 40, 6, 12, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Jab | 16 | 72×72 | 8 | 2, 4, 1, 1, 2, 4, 2, 4, 2, 2, 2, 1, 1, 1, 1, 1 | Jab-Anim.png | — |
| MultiStrike | 15 | 64×72 | 8 | 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dodrio (Dex 85) — thư mục nguồn thư viện: sprite/0085

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 1, 2, 4, 3, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 40×48 | 8 | 40, 10, 16, 10, 16, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Jab | 16 | 64×80 | 8 | 2, 4, 1, 1, 2, 4, 2, 4, 2, 2, 2, 1, 1, 1, 1, 1 | Jab-Anim.png | — |
| MultiStrike | 15 | 64×80 | 8 | 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Seel (Dex 86) — thư mục nguồn thư viện: sprite/0086

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 72×72 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×32 | 8 | 30, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 40×40 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 7 | 32×40 | 8 | 8, 6, 8, 10, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dewgong (Dex 87) — thư mục nguồn thư viện: sprite/0087

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 48×40 | 8 | 30, 12, 8, 12, 8, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×48 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 7 | 40×48 | 8 | 8, 6, 6, 6, 10, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Grimer (Dex 88) — thư mục nguồn thư viện: sprite/0088

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×72 | 8 | 2, 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 40, 8, 30, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×48 | 8 | 2, 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 6 | 32×32 | 8 | 8, 8, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Muk (Dex 89) — thư mục nguồn thư viện: sprite/0089

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 72×72 | 8 | 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×40 | 8 | 40, 8, 30, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 56×56 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 96×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 5 | 48×40 | 8 | 10, 8, 6, 10, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Shellder (Dex 90) — thư mục nguồn thư viện: sprite/0090

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 14, 40, 14, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×40 | 8 | 2, 5, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×32 | 1 | 24, 10, 10, 24, 10, 10 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 24×32 | 8 | 10, 6, 10, 10, 6, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 6 | 24×32 | 8 | 20, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Cloyster (Dex 91) — thư mục nguồn thư viện: sprite/0091

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×80 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×48 | 8 | 12, 12, 12, 14, 12, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 40×56 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×48 | 1 | 22, 15, 10, 22, 15, 10 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 32×48 | 8 | 8, 8, 8, 10, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 6 | 32×40 | 8 | 20, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Gastly (Dex 92) — thư mục nguồn thư viện: sprite/0092

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 3 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 48×56 | 8 | 10, 10, 10, 10, 10, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Lick | 12 | 56×72 | 8 | 2, 2, 2, 4, 5, 6, 2, 2, 2, 2, 2, 2 | Lick-Anim.png | — |
| Rotate | 9 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×64 | 8 | 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 8 | 24×56 | 1 | 6, 6, 6, 16, 6, 6, 6, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 88×104 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 12 | 48×64 | 8 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Gengar (Dex 94) — thư mục nguồn thư viện: sprite/0094

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×80 | 8 | 4, 2, 4, 1, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 32×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×48 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×40 | 8 | 40, 4, 3, 3, 3, 3, 3, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 30 | Laying-Anim.png | — |
| LeapForth | 6 | 32×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| Lick | — | — | — | — | CopyOf → Shoot | — |
| LookUp | 3 | 32×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 4 | 32×40 | 8 | 12, 2, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 56×64 | 8 | 2, 4, 1, 1, 10, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 10 | 72×72 | 8 | 2, 2, 4, 2, 2, 2, 2, 2, 2, 4 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 32×40 | 8 | 6, 4, 8, 4, 6 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Onix (Dex 95) — thư mục nguồn thư viện: sprite/0095

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 128×152 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 56×104 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×120 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 88×160 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 80×88 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 96×104 | 8 | 16, 16, 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 64×104 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 96×112 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | — | — | — | — | CopyOf → Attack | — |
| Sleep | 2 | 40×64 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 120×120 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 88×112 | 8 | 10, 14, 10, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Drowzee (Dex 96) — thư mục nguồn thư viện: sprite/0096

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 80×72 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 40, 10, 6, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 56×56 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | 13 | 72×72 | 8 | 2, 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Hypno (Dex 97) — thư mục nguồn thư viện: sprite/0097

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 40×48 | 8 | 30, 1, 2, 3, 3, 3, 2, 1 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Punch | 14 | 64×80 | 8 | 2, 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Punch-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 56×48 | 8 | 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 22 | 48×40 | 8 | 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | SpAttack-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Krabby (Dex 98) — thư mục nguồn thư viện: sprite/0098

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 16 | 72×80 | 8 | 1, 2, 3, 2, 1, 3, 1, 1, 1, 2, 2, 2, 2, 4, 2, 1 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×40 | 8 | 30, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×48 | 8 | 4, 2, 2, 2, 2, 2, 2, 1, 2, 4, 2, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slam | 12 | 72×88 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Slam-Anim.png | — |
| Sleep | 2 | 24×16 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Kingler (Dex 99) — thư mục nguồn thư viện: sprite/0099

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 16 | 72×72 | 8 | 1, 2, 3, 2, 1, 3, 1, 1, 1, 2, 2, 2, 2, 4, 2, 1 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×48 | 8 | 30, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×56 | 8 | 4, 2, 2, 2, 2, 2, 2, 1, 2, 4, 2, 1 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 12 | 72×80 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Voltorb (Dex 100) — thư mục nguồn thư viện: sprite/0100

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×24 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×24 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 24×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 24×32 | 8 | 22, 6, 2, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×64 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×24 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×24 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×24 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×32 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×32 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| RearUp | — | — | — | — | CopyOf → Twirl | — |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×24 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 24×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | 23 | 32×48 | 8 | 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 6, 1, 1, 3, 1, 1, 1, 1 | Twirl-Anim.png | — |
| Wake | 6 | 24×24 | 8 | 8, 4, 14, 8, 4, 4 | Wake-Anim.png | — |
| Walk | 8 | 32×40 | 8 | 6, 6, 10, 4, 4, 4, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Electrode (Dex 101) — thư mục nguồn thư viện: sprite/0101

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 10, 18, 10, 18 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | — | — | — | — | CopyOf → Twirl | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 23 | 32×48 | 8 | 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 6, 1, 1, 3, 1, 1, 1, 1 | Twirl-Anim.png | — |
| Walk | 7 | 32×40 | 8 | 4, 4, 6, 8, 6, 4, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Exeggcute (Dex 102) — thư mục nguồn thư viện: sprite/0102

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×40 | 8 | 30, 2, 4, 4, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×56 | 8 | 2, 2, 1, 1, 2, 6, 1, 2, 6, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | 18 | 32×48 | 8 | 6, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2 | Twirl-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Exeggutor (Dex 103) — thư mục nguồn thư viện: sprite/0103

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 88×80 | 8 | 2, 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | 10 | 40×56 | 8 | 4, 2, 4, 2, 4, 2, 4, 2, 4, 2 | Dance-Anim.png | — |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×56 | 8 | 40, 12, 8, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | — | — | — | — | CopyOf → Dance | — |
| Shoot | 12 | 64×56 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Cubone (Dex 104) — thư mục nguồn thư viện: sprite/0104

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×40 | 8 | 40, 1, 2, 3, 2, 1 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 5 | 24×32 | 8 | 10, 8, 12, 8, 4 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 5 | 40×40 | 8 | 2, 6, 2, 2, 5 | SpAttack-Anim.png | — |
| Strike | 10 | 64×80 | 8 | 4, 2, 6, 2, 2, 2, 2, 2, 2, 4 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 6, 10, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Marowak (Dex 105) — thư mục nguồn thư viện: sprite/0105

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 9 | 72×88 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 6, 16, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Punch | — | — | — | — | CopyOf → Strike | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 6 | 48×56 | 8 | 2, 6, 2, 2, 3, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 9 | 72×80 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Hitmonlee (Dex 106) — thư mục nguồn thư viện: sprite/0106

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 40×48 | 8 | 40, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Kick | 14 | 80×88 | 8 | 2, 8, 1, 1, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2 | Kick-Anim.png | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 10, 12, 10, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 12 | 40×64 | 8 | 1, 2, 4, 2, 1, 6, 2, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Hitmonchan (Dex 107) — thư mục nguồn thư viện: sprite/0107

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 32×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 48×56 | 8 | 30, 6, 8, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Punch | 12 | 64×72 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Punch-Anim.png | — |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Uppercut | 16 | 80×144 | 8 | 1, 2, 4, 3, 1, 1, 2, 2, 2, 2, 2, 2, 2, 4, 1, 1 | Uppercut-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Lickitung (Dex 108) — thư mục nguồn thư viện: sprite/0108

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 48×48 | 8 | 36, 12, 10, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Lick | 14 | 96×88 | 8 | 2, 6, 2, 1, 1, 1, 2, 6, 2, 1, 1, 1, 2, 2 | Lick-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 56×64 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 10, 14, 10, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Koffing (Dex 109) — thư mục nguồn thư viện: sprite/0109

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 72×80 | 8 | 2, 2, 2, 2, 2, 4, 2, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Gas | 15 | 80×104 | 8 | 2, 2, 2, 2, 2, 4, 2, 1, 1, 1, 2, 2, 2, 2, 2 | Gas-Anim.png | — |
| Hop | 10 | 32×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×56 | 8 | 10, 10, 8, 10, 10, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 16 | 40×56 | 8 | 1, 1, 1, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×40 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 10 | 32×56 | 8 | 6, 6, 6, 6, 8, 6, 6, 6, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Weezing (Dex 110) — thư mục nguồn thư viện: sprite/0110

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 72×80 | 8 | 2, 6, 1, 1, 1, 2, 1, 1, 1, 1, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Gas | 14 | 72×80 | 8 | 2, 2, 2, 2, 2, 6, 4, 2, 2, 2, 2, 2, 2, 2 | Gas-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 11 | 32×64 | 8 | 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×64 | 8 | 2, 2, 2, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 32×48 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swell | — | — | — | — | CopyOf → Gas | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 32×56 | 8 | 8, 8, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Rhyhorn (Dex 111) — thư mục nguồn thư viện: sprite/0111

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 3 | 40×32 | 8 | 40, 20, 15 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 40×48 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Stomp | 13 | 72×80 | 8 | 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Stomp-Anim.png | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Rhydon (Dex 112) — thư mục nguồn thư viện: sprite/0112

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 48×48 | 8 | 40, 26 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 48×64 | 8 | 2, 6, 2, 2, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×48 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Stomp | 13 | 72×96 | 8 | 8, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Stomp-Anim.png | — |
| Swing | 9 | 88×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Chansey (Dex 113) — thư mục nguồn thư viện: sprite/0113

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 24×40 | 8 | 40, 2, 3, 4, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 16 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 35, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 13 | 32×48 | 8 | 2, 4, 1, 2, 2, 2, 3, 3, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Tangela (Dex 114) — thư mục nguồn thư viện: sprite/0114

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×72 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 34, 6, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | 7 | 32×40 | 8 | 6, 4, 4, 4, 4, 4, 4 | Shake-Anim.png | — |
| Shoot | 6 | 64×72 | 8 | 2, 8, 1, 2, 4, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 32×48 | 8 | 8, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Kangaskhan (Dex 115) — thư mục nguồn thư viện: sprite/0115

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×96 | 8 | 1, 2, 3, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 40×56 | 8 | 30, 3, 4, 3, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 16 | 48×56 | 8 | 2, 1, 1, 1, 1, 1, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×48 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Rotate | — |
| Strike | 12 | 80×88 | 8 | 2, 4, 1, 2, 1, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×56 | 8 | 16, 10, 16, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Horsea (Dex 116) — thư mục nguồn thư viện: sprite/0116

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×48 | 8 | 8, 16, 8, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 40×48 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×48 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Seadra (Dex 117) — thư mục nguồn thư viện: sprite/0117

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×64 | 8 | 12, 12, 12, 12, 8, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×64 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 32×56 | 1 | 16, 12, 16, 16, 12, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 5 | 40×56 | 8 | 8, 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Goldeen (Dex 118) — thư mục nguồn thư viện: sprite/0118

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 15 | 32×40 | 8 | 16, 10, 16, 10, 16, 10, 16, 2, 4, 4, 4, 12, 10, 16, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 12 | 40×48 | 8 | 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×40 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×32 | 1 | 10, 10, 10, 10, 10, 10 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 32×40 | 8 | 10, 10, 10, 10, 10, 10, 10, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Seaking (Dex 119) — thư mục nguồn thư viện: sprite/0119

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 15 | 32×48 | 8 | 16, 10, 16, 10, 16, 10, 16, 2, 4, 4, 4, 12, 10, 16, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 12 | 40×64 | 8 | 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×56 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 32×48 | 1 | 10, 10, 10, 10, 10, 10 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 10, 8, 10, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Staryu (Dex 120) — thư mục nguồn thư viện: sprite/0120

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×64 | 8 | 2, 2, 4, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 36, 10, 6, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 9 | 40×48 | 8 | 4, 8, 1, 1, 1, 4, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Starmie (Dex 121) — thư mục nguồn thư viện: sprite/0121

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×64 | 8 | 2, 2, 4, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 24×32 | 8 | 60, 4, 4, 4, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×40 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 24×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Mr. Mime (Dex 122) — thư mục nguồn thư viện: sprite/0122

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×88 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×48 | 8 | 20, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 56×56 | 8 | 4, 4, 4, 4, 4, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Scyther (Dex 123) — thư mục nguồn thư viện: sprite/0123

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 10, 14, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 48×64 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 40×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Slice | 13 | 88×80 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Slice-Anim.png | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 40×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Jynx (Dex 124) — thư mục nguồn thư viện: sprite/0124

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 30, 14, 30, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×56 | 8 | 2, 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Slap | 15 | 80×80 | 8 | 2, 2, 6, 1, 1, 2, 1, 1, 1, 1, 2, 2, 2, 2, 2 | Slap-Anim.png | — |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Electabuzz (Dex 125) — thư mục nguồn thư viện: sprite/0125

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×56 | 8 | 28, 18, 28, 18 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Punch | 13 | 80×80 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Punch-Anim.png | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×56 | 8 | 2, 2, 6, 1, 2, 3, 3, 3, 3, 3, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 40×56 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Magmar (Dex 126) — thư mục nguồn thư viện: sprite/0126

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 40, 6, 12, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×56 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 64×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Pinsir (Dex 127) — thư mục nguồn thư viện: sprite/0127

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×48 | 8 | 40, 2, 6, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Slice | 13 | 72×80 | 8 | 2, 2, 4, 1, 1, 4, 2, 2, 2, 2, 2, 2, 2 | Slice-Anim.png | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Tauros (Dex 128) — thư mục nguồn thư viện: sprite/0128

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 72×80 | 8 | 1, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×56 | 8 | 40, 3, 6, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Stomp | 13 | 64×72 | 8 | 2, 3, 3, 3, 4, 1, 1, 2, 2, 2, 2, 2, 2 | Stomp-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 7 | 40×56 | 8 | 8, 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Magikarp (Dex 129) — thư mục nguồn thư viện: sprite/0129

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×32 | 8 | 8, 10, 10, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 15 | 32×40 | 8 | 2, 2, 2, 2, 4, 1, 2, 2, 1, 3, 3, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 7 | 32×40 | 8 | 6, 2, 4, 6, 4, 2, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Lapras (Dex 131) — thư mục nguồn thư viện: sprite/0131

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 88×88 | 8 | 2, 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 72×88 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 56×112 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×96 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 48×56 | 8 | 40, 12, 16, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 11 | 48×72 | 8 | 2, 4, 4, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 64×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 40×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Sound | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 48×56 | 8 | 10, 12, 10, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ditto (Dex 132) — thư mục nguồn thư viện: sprite/0132

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×16 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 24×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 32×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×32 | 8 | 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×64 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×24 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×24 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×24 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×24 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×16 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 24×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 6, 10 | Wake-Anim.png | — |
| Walk | 5 | 32×32 | 8 | 10, 8, 10, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Jolteon (Dex 135) — thư mục nguồn thư viện: sprite/0135

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 40×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 7 | 32×48 | 1 | 4, 4, 4, 4, 4, 6, 8 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×40 | 8 | 60, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×88 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×40 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 32×48 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shock | 13 | 56×64 | 8 | 2, 8, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | Shock-Anim.png | — |
| Shoot | 10 | 48×56 | 8 | 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 9 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×40 | 8 | 6, 8, 14, 8, 4, 4 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Flareon (Dex 136) — thư mục nguồn thư viện: sprite/0136

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → TailWhip | — |
| Attack | 11 | 64×72 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 40×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 12, 16, 12, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 40×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×48 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 8 | 40×40 | 8 | 4, 6, 2, 2, 3, 3, 3, 3 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| TailWhip | 10 | 32×40 | 8 | 4, 4, 4, 4, 4, 4, 4, 4, 4, 4 | TailWhip-Anim.png | ✅ animations/TailWhip-Anim.png |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×48 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 40×40 | 8 | 8, 4, 12, 4, 10, 4 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Porygon (Dex 137) — thư mục nguồn thư viện: sprite/0137

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×64 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 12, 8, 12, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 10 | 40×40 | 8 | 2, 6, 4, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 40×48 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 6 | 24×32 | 1 | 16, 8, 16, 16, 8, 16 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 10, 10, 10, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Omanyte (Dex 138) — thư mục nguồn thư viện: sprite/0138

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×32 | 8 | 30, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 24×40 | 8 | 1, 2, 2, 2, 2, 1, 6, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Swing-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 14 | 24×48 | 8 | 1, 2, 2, 2, 2, 2, 1, 6, 2, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Omastar (Dex 139) — thư mục nguồn thư viện: sprite/0139

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×88 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×40 | 8 | 30, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×48 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×40 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 14 | 32×56 | 8 | 1, 2, 2, 2, 2, 2, 1, 6, 2, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Kabuto (Dex 140) — thư mục nguồn thư viện: sprite/0140

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×64 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×24 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×24 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 9 | 24×32 | 1 | 4, 4, 4, 2, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 32×40 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 3 | 24×24 | 8 | 40, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×64 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×24 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×24 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×32 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×24 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 24×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 32×32 | 8 | 4, 4, 4, 2, 2, 2, 4, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×24 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×24 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×16 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×56 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 24×24 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 24×24 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×24 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Kabutops (Dex 141) — thư mục nguồn thư viện: sprite/0141

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×64 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×48 | 8 | 20, 10, 20, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiStrike | 11 | 72×80 | 8 | 2, 6, 2, 4, 4, 2, 2, 4, 4, 4, 4 | MultiStrike-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 9 | 40×48 | 8 | 4, 6, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 8 | 40×48 | 8 | 6, 4, 8, 4, 6, 4, 8, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Aerodactyl (Dex 142) — thư mục nguồn thư viện: sprite/0142

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 64×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×88 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 14 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 40×64 | 8 | 8, 8, 8, 8, 8, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 56×64 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 12 | 64×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 88×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×64 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Snorlax (Dex 143) — thư mục nguồn thư viện: sprite/0143

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×88 | 8 | 2, 8, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×64 | 8 | 40, 1, 3, 4, 3, 1 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×56 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 40×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Stomp | 14 | 80×104 | 8 | 6, 2, 2, 3, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Stomp-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Articuno (Dex 144) — thư mục nguồn thư viện: sprite/0144

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 88×120 | 8 | 2, 2, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 72×96 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×120 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 88×144 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 64×120 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 88×88 | 8 | 8, 10, 8, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 17 | 80×96 | 8 | 2, 1, 2, 1, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 88×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 19 | 104×104 | 8 | 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 6, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 56×48 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 120×120 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 88×88 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Zapdos (Dex 145) — thư mục nguồn thư viện: sprite/0145

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 80×88 | 8 | 2, 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 56×96 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 80×120 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Emit | 12 | 80×128 | 8 | 2, 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Emit-Anim.png | — |
| Hop | 10 | 56×136 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 80×104 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 56×96 | 8 | 8, 10, 8, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 56×88 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 14 | 72×112 | 8 | 2, 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 56×48 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Emit | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 56×96 | 8 | 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Moltres (Dex 146) — thư mục nguồn thư viện: sprite/0146

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 104×136 | 8 | 2, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 96×104 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×120 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 80×152 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 11 | 80×96 | 8 | 1, 3, 1, 3, 1, 3, 1, 3, 3, 3, 3 | Hover-Anim.png | — |
| Hurt | 2 | 80×120 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 80×96 | 8 | 8, 12, 8, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 80×88 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 16 | 96×96 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 48×64 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 14 | 104×104 | 8 | 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 128×128 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 80×96 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dratini (Dex 147) — thư mục nguồn thư viện: sprite/0147

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| EventSleep | 2 | 24×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 10, 20, 10, 20 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| RearUp | 12 | 40×48 | 8 | 6, 2, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×48 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Tumble | 8 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 5 | 32×40 | 8 | 10, 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dragonair (Dex 148) — thư mục nguồn thư viện: sprite/0148

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 80×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×96 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | — | — | — | — | CopyOf → Walk | — |
| MultiStrike | 12 | 80×88 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | MultiStrike-Anim.png | — |
| Ricochet | 15 | 80×104 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Ricochet-Anim.png | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 64×80 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×48 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 88×96 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 7 | 48×56 | 8 | 8, 6, 6, 8, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Dragonite (Dex 149) — thư mục nguồn thư viện: sprite/0149

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Emit | 10 | 40×72 | 8 | 2, 2, 4, 2, 2, 2, 4, 2, 4, 2 | Emit-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 7 | 40×64 | 8 | 40, 2, 2, 3, 3, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×64 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Special0 | 6 | 48×56 | 8 | 10, 4, 8, 10, 4, 8 | Special0-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×56 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | — | — | — | — | CopyOf → Emit | — |

## Mewtwo (Dex 150) — thư mục nguồn thư viện: sprite/0150

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → Hover | — |
| Attack | 11 | 80×88 | 8 | 2, 3, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×48 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×48 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 40×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×56 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 13 | 48×72 | 8 | 2, 2, 2, 6, 2, 2, 2, 2, 2, 2, 6, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×64 | 8 | 40, 2, 4, 6, 8, 6, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 40×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 32×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 32×48 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×48 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×56 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 24×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Punch | 15 | 80×88 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2 | Punch-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×48 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Hover | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 48×48 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×48 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×48 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 6 | 48×56 | 8 | 12, 6, 6, 12, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Chikorita (Dex 152) — thư mục nguồn thư viện: sprite/0152

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×32 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 9 | 32×40 | 1 | 4, 4, 4, 2, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 24×48 | 8 | 40, 2, 4, 3, 1, 1 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×32 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×32 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×48 | 8 | 2, 2, 5, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Slam | 9 | 64×104 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 4 | Slam-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Shoot | — |
| Strike | — | — | — | — | CopyOf → Slam | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 24×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Bayleef (Dex 153) — thư mục nguồn thư viện: sprite/0153

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 9 | 72×88 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×56 | 8 | 40, 14, 20, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×64 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 40×56 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Meganium (Dex 154) — thư mục nguồn thư viện: sprite/0154

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 13 | 72×96 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×56 | 8 | 40, 14, 20, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shake | 10 | 32×56 | 8 | 4, 2, 4, 2, 4, 2, 4, 2, 4, 2 | Shake-Anim.png | — |
| Shoot | 12 | 48×64 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×56 | 8 | 10, 14, 10, 14 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Quilava (Dex 156) — thư mục nguồn thư viện: sprite/0156

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 16 | 64×80 | 8 | 2, 4, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×16 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×24 | 8 | 30, 8, 4, 8, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×32 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×24 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 24×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 40×48 | 8 | 3, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×24 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 14 | 80×96 | 8 | 2, 2, 3, 3, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×16 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 24×24 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×24 | 8 | 6, 10, 6, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Typhlosion (Dex 157) — thư mục nguồn thư viện: sprite/0157

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×88 | 8 | 2, 2, 6, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×56 | 8 | 30, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×40 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 32×64 | 8 | 3, 6, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 80×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 32×40 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Croconaw (Dex 159) — thư mục nguồn thư viện: sprite/0159

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×48 | 8 | 40, 25 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×56 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 12 | 72×72 | 8 | 2, 4, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 12, 10, 12, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Feraligatr (Dex 160) — thư mục nguồn thư viện: sprite/0160

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 40×56 | 8 | 36, 2, 4, 2, 2, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×64 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 72×88 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Sentret (Dex 161) — thư mục nguồn thư viện: sprite/0161

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → RearUp | — |
| Attack | 11 | 64×72 | 8 | 6, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×32 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 24×72 | 8 | 30, 10, 2, 2, 3, 3, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×32 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×56 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| RearUp | 13 | 32×64 | 8 | 1, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 40×40 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 14 | 64×72 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×40 | 8 | 8, 12, 8, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Furret (Dex 162) — thư mục nguồn thư viện: sprite/0162

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → RearUp | — |
| Attack | 11 | 64×80 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| EventSleep | 2 | 24×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 40×40 | 8 | 40, 12, 4, 12, 4, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| RearUp | 9 | 48×48 | 8 | 2, 8, 6, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×56 | 8 | 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 13 | 72×80 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 88×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Wake | 6 | 40×40 | 8 | 8, 10, 8, 6, 6, 4 | Wake-Anim.png | — |
| Walk | 8 | 56×64 | 8 | 6, 4, 4, 4, 4, 4, 4, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Hoothoot (Dex 163) — thư mục nguồn thư viện: sprite/0163

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 48, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 24×40 | 8 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 64×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 5 | 32×40 | 8 | 10, 6, 6, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Noctowl (Dex 164) — thư mục nguồn thư viện: sprite/0164

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 40×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 16 | 40×64 | 8 | 40, 2, 2, 6, 1, 2, 3, 6, 3, 2, 2, 2, 3, 3, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 16 | 40×48 | 8 | 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 7 | 40×48 | 8 | 6, 8, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ledyba (Dex 165) — thư mục nguồn thư viện: sprite/0165

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×72 | 8 | 2, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 40×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×48 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 13 | 40×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 12 | 40×48 | 8 | 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×32 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 32×88 | 8 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 32×48 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 40×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 40×48 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 32×48 | 8 | 1, 2, 4, 2, 1, 6, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×48 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 14 | 80×88 | 8 | 1, 2, 6, 1, 1, 1, 1, 2, 6, 2, 2, 2, 1, 1 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×48 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 7 | 32×48 | 8 | 8, 4, 4, 4, 4, 8, 8 | Wake-Anim.png | — |
| Walk | 6 | 40×48 | 8 | 4, 4, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ledian (Dex 166) — thư mục nguồn thư viện: sprite/0166

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 64×80 | 8 | 2, 6, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 13 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 12 | 32×56 | 8 | 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 32×56 | 8 | 1, 2, 4, 2, 1, 6, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 14 | 72×96 | 8 | 1, 2, 6, 1, 1, 1, 1, 2, 6, 2, 2, 2, 1, 1 | Strike-Anim.png | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 32×56 | 8 | 4, 4, 4, 4, 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Spinarak (Dex 167) — thư mục nguồn thư viện: sprite/0167

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 64×72 | 8 | 4, 2, 2, 6, 2, 1, 1, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×24 | 8 | 40, 2, 4, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 32×32 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 3 | 32×24 | 8 | 10, 10, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ariados (Dex 168) — thư mục nguồn thư viện: sprite/0168

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×64 | 8 | 1, 6, 1, 1, 2, 2, 2, 2, 2, 3, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 10 | 32×40 | 8 | 40, 12, 2, 2, 2, 2, 2, 2, 2, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×48 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×40 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Crobat (Dex 169) — thư mục nguồn thư viện: sprite/0169

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 1, 2, 1, 2, 1, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×56 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 72×80 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 40×56 | 8 | 12, 12, 12, 12, 12, 12, 12, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 10 | 48×56 | 8 | 2, 2, 8, 1, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 88×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 8 | 40×56 | 8 | 6, 6, 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Chinchou (Dex 170) — thư mục nguồn thư viện: sprite/0170

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 80×88 | 8 | 2, 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 48×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 32×40 | 8 | 14, 10, 12, 12, 14 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 64×64 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 7 | 32×40 | 1 | 16, 8, 8, 16, 8, 8, 8 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 7 | 32×40 | 8 | 10, 4, 6, 8, 8, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Lanturn (Dex 171) — thư mục nguồn thư viện: sprite/0171

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×48 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×48 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 24×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×32 | 8 | 8, 8, 12, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×32 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 9 | 32×56 | 8 | 20, 6, 6, 6, 8, 8, 20, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 32×40 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 32×48 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 24×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×48 | 8 | 2, 2, 4, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 32×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 6 | 32×40 | 1 | 20, 14, 14, 20, 14, 14 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 32×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 32×48 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Wake | 5 | 32×32 | 8 | 8, 6, 8, 8, 12 | Wake-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 8, 8, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Pichu (Dex 172) — thư mục nguồn thư viện: sprite/0172

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | 10 | 24×40 | 8 | 2, 4, 2, 4, 2, 4, 2, 4, 2, 4 | Appeal-Anim.png | — |
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×32 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×48 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 32, 4, 6, 6 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 30 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×48 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| QuickStrike | 10 | 120×128 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shock | 13 | 40×56 | 8 | 8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 | Shock-Anim.png | — |
| Sing | — | — | — | — | CopyOf → Appeal | — |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×40 | 8 | 8, 6, 4, 14, 10 | Wake-Anim.png | — |
| Walk | 8 | 32×48 | 8 | 6, 6, 6, 6, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Cleffa (Dex 173) — thư mục nguồn thư viện: sprite/0173

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | 6 | 32×32 | 8 | 6, 5, 6, 5, 6, 4 | Dance-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×32 | 8 | 36, 18 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 9 | 24×32 | 8 | 2, 4, 4, 4, 4, 4, 4, 4, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sing | — | — | — | — | CopyOf → Shoot | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 8 | 32×32 | 8 | 8, 6, 6, 6, 8, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Igglybuff (Dex 174) — thư mục nguồn thư viện: sprite/0174

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×72 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 24×24 | 8 | 16, 16 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 9 | 24×24 | 8 | 2, 4, 4, 4, 4, 4, 4, 4, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sing | — | — | — | — | CopyOf → Shoot | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 5 | 24×32 | 8 | 8, 4, 4, 4, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |
| Withdraw | 11 | 24×32 | 8 | 1, 2, 4, 2, 1, 4, 2, 2, 2, 2, 2 | Withdraw-Anim.png | — |

## Togepi (Dex 175) — thư mục nguồn thư viện: sprite/0175

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | 9 | 24×32 | 8 | 4, 2, 4, 2, 4, 2, 4, 2, 4 | Appeal-Anim.png | — |
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Dance | 12 | 24×40 | 8 | 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3 | Dance-Anim.png | — |
| Double | 16 | 48×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 24×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 30, 8, 10, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 6 | 24×32 | 8 | 8, 6, 8, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Togetic (Dex 176) — thư mục nguồn thư viện: sprite/0176

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×64 | 1 | 2, 8 | Cringe-Anim.png | — |
| Dance | 7 | 24×40 | 8 | 6, 4, 6, 4, 6, 4, 6 | Dance-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 48×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×16 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 24×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 15 | 24×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 24×48 | 8 | 30, 4, 3, 3, 3, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×16 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×32 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 24×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 24×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Special0 | 6 | 24×48 | 8 | 8, 6, 6, 8, 6, 6 | Special0-Anim.png | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×40 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Natu (Dex 177) — thư mục nguồn thư viện: sprite/0177

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×64 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×48 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×24 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×48 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×24 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 24×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×72 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 11 | 32×40 | 8 | 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2 | Hover-Anim.png | — |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 24×32 | 8 | 8, 4, 8, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Jab | 14 | 64×72 | 8 | 2, 2, 4, 1, 1, 4, 2, 2, 2, 2, 2, 2, 1, 2 | Jab-Anim.png | — |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×72 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×24 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×24 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 24×24 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×32 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 8 | 32×24 | 8 | 12, 2, 1, 2, 1, 2, 1, 2 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×32 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 24×24 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sink | 12 | 24×24 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×16 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 24×24 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 9 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×24 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 24×24 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Xatu (Dex 178) — thư mục nguồn thư viện: sprite/0178

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 32×40 | 8 | 30, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 32×48 | 8 | 2, 3, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Rotate | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Mareep (Dex 179) — thư mục nguồn thư viện: sprite/0179

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 64×80 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×40 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×56 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| Emit | 9 | 32×40 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2 | Emit-Anim.png | — |
| EventSleep | 2 | 32×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×24 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 32×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×32 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×48 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×40 | 8 | 30, 4, 3, 3, 3, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 32×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×32 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×32 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×32 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×48 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| Rotate | 9 | 32×32 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → Emit | — |
| Shoot | 11 | 40×48 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×32 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×32 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×32 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 32×32 | 8 | 8, 4, 12, 4, 10, 4 | Wake-Anim.png | — |
| Walk | 4 | 32×32 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Flaaffy (Dex 180) — thư mục nguồn thư viện: sprite/0180

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | — | — | — | — | CopyOf → RearUp | — |
| Attack | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 24×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 32×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 24×40 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| Emit | — | — | — | — | CopyOf → RearUp | — |
| EventSleep | 2 | 24×32 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 40×40 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 24×32 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×40 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×80 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 56×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×48 | 8 | 30, 4, 3, 3, 3, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 24×32 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×40 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×40 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×40 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×40 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×40 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×40 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| RearUp | 16 | 32×32 | 8 | 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×48 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 24×40 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 10 | 72×80 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 72×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×40 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×32 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 32×40 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Espeon (Dex 196) — thư mục nguồn thư viện: sprite/0196

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 64×80 | 8 | 4, 2, 4, 2, 2, 2, 2, 2, 2, 2, 4 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×48 | 8 | 8, 8, 8, 8 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×48 | 8 | 4, 4, 6, 4, 2, 1, 1, 1, 1, 1, 1, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 32×48 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Scizor (Dex 212) — thư mục nguồn thư viện: sprite/0212

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×88 | 8 | 2, 6, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×64 | 8 | 30, 2, 3, 3, 3, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| MultiScratch | 14 | 72×80 | 8 | 1, 2, 6, 1, 2, 2, 2, 2, 2, 2, 4, 2, 2, 2 | MultiScratch-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 48×56 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 40×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Charge | — |
| Swing | 9 | 72×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Tyranitar (Dex 248) — thư mục nguồn thư viện: sprite/0248

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 11 | 80×80 | 8 | 2, 2, 2, 6, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×64 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 40×48 | 8 | 14, 24, 14, 24 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 13 | 48×56 | 8 | 2, 3, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | 11 | 72×88 | 8 | 2, 2, 4, 1, 2, 2, 2, 2, 2, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 88×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Twirl | — | — | — | — | CopyOf → Rotate | — |
| Walk | 4 | 40×48 | 8 | 10, 16, 10, 16 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Lugia (Dex 249) — thư mục nguồn thư viện: sprite/0249

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 104×112 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 72×96 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×112 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 80×136 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 12 | 80×96 | 8 | 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3 | Hover-Anim.png | — |
| Hurt | 2 | 88×112 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 72×96 | 8 | 30, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 72×96 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 88×128 | 8 | 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 56×80 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 120×104 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 2 | 80×96 | 8 | 4, 4 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Ho-Oh (Dex 250) — thư mục nguồn thư viện: sprite/0250

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 88×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 72×112 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×136 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 72×152 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hover | 20 | 72×112 | 8 | 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2 | Hover-Anim.png | — |
| Hurt | 2 | 96×128 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 5 | 72×112 | 8 | 12, 10, 12, 10, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Jab | 15 | 88×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 2 | Jab-Anim.png | — |
| Rotate | 9 | 64×112 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 18 | 80×120 | 8 | 4, 2, 4, 2, 1, 1, 1, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 4 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 56×56 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 96×120 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 5 | 72×112 | 8 | 8, 6, 8, 6, 8 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Gardevoir (Dex 282) — thư mục nguồn thư viện: sprite/0282

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Appeal | 8 | 32×40 | 8 | 1, 6, 1, 4, 5, 4, 5, 4 | Appeal-Anim.png | — |
| Attack | 10 | 72×72 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 32×40 | 8 | 6, 12, 6, 12 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Rotate | 9 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | — | — | — | — | CopyOf → Charge | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Appeal | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 72×72 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×40 | 8 | 8, 12, 8, 12 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Absol (Dex 359) — thư mục nguồn thư viện: sprite/0359

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 72×88 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×48 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 24×40 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 48×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 40×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×48 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 40×56 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 40×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 2 | 40×48 | 8 | 30, 30 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 40×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×96 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 3 | 24×48 | 1 | 6, 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 32×56 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 40×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 40×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 5 | 24×56 | 8 | 8, 1, 3, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 32×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| QuickStrike | 11 | 120×136 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 1 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 11 | 48×56 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sink | 12 | 32×56 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×48 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 40×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | 13 | 56×64 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | SpAttack-Anim.png | — |
| Swing | 9 | 72×96 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 40×48 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×48 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×48 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 6 | 48×48 | 8 | 8, 14, 4, 4, 8, 4 | Wake-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Rayquaza (Dex 384) — thư mục nguồn thư viện: sprite/0384

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 10 | 176×144 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 80×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 96×144 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 88×184 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 80×136 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 4 | 80×120 | 8 | 14, 10, 14, 10 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| QuickStrike | 11 | 152×168 | 8 | 2, 4, 1, 1, 1, 2, 2, 2, 2, 2, 1 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| RearUp | 13 | 80×144 | 8 | 2, 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 80×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → RearUp | — |
| Shoot | 11 | 112×120 | 8 | 2, 6, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 8 | 72×96 | 1 | 10, 10, 10, 30, 10, 10, 10, 30 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Swing | 9 | 112×144 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 12 | 80×128 | 8 | 8, 8, 6, 4, 4, 4, 8, 8, 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Garchomp (Dex 445) — thư mục nguồn thư viện: sprite/0445

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×80 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 48×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×88 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 40×104 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 48×72 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 48×56 | 8 | 40, 2, 12, 10, 12, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| RearUp | 16 | 40×64 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 17 | 56×64 | 8 | 1, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | — | — | — | — | CopyOf → Attack | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 40×48 | 8 | 10, 10, 10, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Lucario (Dex 448) — thư mục nguồn thư viện: sprite/0448

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 15 | 64×72 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×40 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Cringe | 2 | 24×56 | 1 | 2, 8 | Cringe-Anim.png | — |
| DeepBreath | 9 | 32×48 | 1 | 12, 6, 6, 6, 6, 6, 6, 10, 4 | DeepBreath-Anim.png | — |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Eat | 4 | 32×48 | 1 | 6, 8, 6, 8 | Eat-Anim.png | — |
| EventSleep | 2 | 40×24 | 8 | 30, 35 | EventSleep-Anim.png | — |
| Faint | 4 | 32×48 | 8 | 8, 12, 4, 10 | Faint-Anim.png | ✅ animations/Faint-Anim.png |
| Float | 4 | 40×24 | 8 | 9, 18, 9, 14 | Float-Anim.png | — |
| Head | 1 | 24×40 | 8 | 4 | Head-Anim.png | — |
| HitGround | 8 | 32×48 | 1 | 4, 4, 4, 4, 4, 6, 4, 4 | HitGround-Anim.png | — |
| Hop | 10 | 32×88 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×56 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 6 | 32×56 | 8 | 40, 2, 2, 4, 2, 2 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| Laying | 1 | 40×24 | 8 | 12 | Laying-Anim.png | — |
| LeapForth | 6 | 24×80 | 1 | 6, 1, 1, 2, 2, 2 | LeapForth-Anim.png | — |
| LookUp | 2 | 24×40 | 1 | 6, 6 | LookUp-Anim.png | — |
| LostBalance | 2 | 24×48 | 1 | 8, 8 | LostBalance-Anim.png | — |
| Nod | 3 | 32×48 | 8 | 6, 8, 6 | Nod-Anim.png | — |
| Pain | 12 | 32×48 | 8 | 4, 1, 1, 1, 2, 1, 4, 2, 2, 2, 2, 2 | Pain-Anim.png | — |
| Pose | 3 | 24×48 | 8 | 12, 2, 8 | Pose-Anim.png | ✅ animations/Pose-Anim.png |
| Pull | 7 | 40×48 | 1 | 10, 12, 10, 12, 10, 12, 10 | Pull-Anim.png | — |
| QuickStrike | 15 | 112×120 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| RearUp | 12 | 32×56 | 8 | 4, 1, 2, 4, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Sink | 12 | 24×48 | 1 | 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6 | Sink-Anim.png | — |
| Sit | 3 | 24×40 | 1 | 8, 8, 8 | Sit-Anim.png | — |
| Sleep | 2 | 24×32 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → RearUp | — |
| Strike | 9 | 64×72 | 8 | 2, 6, 1, 2, 2, 6, 1, 2, 2 | Strike-Anim.png | — |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Trip | 5 | 32×48 | 8 | 4, 6, 4, 4, 4 | Trip-Anim.png | — |
| Tumble | 8 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3 | Tumble-Anim.png | — |
| TumbleBack | 10 | 24×40 | 1 | 3, 3, 3, 3, 3, 3, 3, 3, 3, 3 | TumbleBack-Anim.png | — |
| Wake | 5 | 40×48 | 8 | 8, 6, 14, 4, 10 | Wake-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 6, 6, 6, 6 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Greninja (Dex 658) — thư mục nguồn thư viện: sprite/0658

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 12 | 64×72 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 1, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 7 | 32×56 | 8 | 40, 12, 2, 3, 6, 2, 4 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| QuickStrike | 14 | 112×120 | 8 | 2, 2, 6, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| RearUp | 16 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | RearUp-Anim.png | — |
| Rotate | 9 | 24×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Rumble | — | — | — | — | CopyOf → RearUp | — |
| Shoot | 12 | 40×56 | 8 | 2, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 24×40 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| Swing | 9 | 80×80 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 8, 10, 8, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

## Sylveon (Dex 700) — thư mục nguồn thư viện: sprite/0700

| Hoạt ảnh | Frame | Kích thước frame | Hàng hướng | Durations (ticks) | Sheet | Đã copy |
|---|---:|---|---:|---|---|---|
| Attack | 14 | 72×88 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Attack-Anim.png | ✅ animations/Attack-Anim.png |
| Charge | 10 | 40×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 | Charge-Anim.png | ✅ animations/Charge-Anim.png |
| Double | 16 | 56×72 | 8 | 2, 2, 2, 2, 2, 2, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2 | Double-Anim.png | — |
| Hop | 10 | 32×96 | 8 | 2, 1, 2, 3, 4, 4, 3, 2, 1, 2 | Hop-Anim.png | ✅ animations/Hop-Anim.png |
| Hurt | 2 | 40×64 | 8 | 2, 8 | Hurt-Anim.png | ✅ animations/Hurt-Anim.png |
| Idle | 8 | 32×48 | 8 | 7, 7, 7, 7, 7, 7, 7, 7 | Idle-Anim.png | ✅ animations/Idle-Anim.png |
| QuickStrike | 14 | 120×136 | 8 | 2, 2, 6, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2 | QuickStrike-Anim.png | ✅ animations/QuickStrike-Anim.png |
| Rotate | 9 | 32×48 | 8 | 2, 2, 2, 2, 2, 2, 2, 2, 2 | Rotate-Anim.png | — |
| Shoot | 12 | 40×56 | 8 | 1, 2, 6, 1, 2, 2, 2, 2, 2, 2, 2, 2 | Shoot-Anim.png | ✅ animations/Shoot-Anim.png |
| Sleep | 2 | 32×24 | 1 | 30, 35 | Sleep-Anim.png | ✅ animations/Sleep-Anim.png |
| SpAttack | — | — | — | — | CopyOf → Charge | — |
| Swing | 9 | 80×88 | 8 | 2, 1, 2, 2, 3, 2, 2, 1, 1 | Swing-Anim.png | — |
| Walk | 4 | 32×48 | 8 | 10, 10, 10, 10 | Walk-Anim.png | ✅ animations/Walk-Anim.png |

