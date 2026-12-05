# VISUAL EFFECTS PACK — Pokémon Real Time Arena style (Muse 2)

Pixel-art 2D effect strips recreating the visual style of the fan game
"Pokémon Real Time Arena" as seen in TikTok gameplay (Scyther vs Venusaur).
Style rules followed: chunky pixel shapes, flat 2–3 tone shading, dark 1–2px
outlines, tiny white highlights, minimal gradients — NOT smooth/realistic.

All strips are horizontal frame strips with alpha background, drawn
programmatically with Python PIL by `build_effects.py` (same folder —
rerunning it reproduces every file). Reference sprite size: ~64px Pokémon.
Timing below is in frames at 60 fps (1 frame ≈ 16.7 ms).

See everything at once: `preview-contact-sheet.png`.

---

## HIT REACTION — faithful spec (read this first)

In the source game the hit reaction is VERY light. Faithful version:

1. `impact-star.png` at the impact point (white-yellow 4-point star,
   ~1.5× sprite size at peak).
2. `impact-particles.png` — square pixel particles in white + the move's
   element color, scattering and fading in ~0.5 s (8 frames).
3. Damage number: yellow pixel font, pops at the target and floats up
   (~0.8 s). **Engine-rendered text — not a sprite asset.**
4. HP bar drops and shifts color green → yellow → red.
5. The sprite itself does **NOT** flash white, does **NOT** get knocked
   back, does **NOT** change pose. It is back to idle in ~1 s.

⚠️ OPTIONAL VARIANT (Muse 1 decision, NOT in the source): adding a brief
2–3 frame white flash on the hit sprite makes hits feel stronger. The pack
ships the faithful version only; the flash is a one-line tint in the engine
if Muse 1 wants it. Do not assume it is part of the style.

## UI TEXT OVERLAYS (engine-rendered, spec only — no assets)

- **Move-name banner:** huge white pixel font, black outline, ~1/3 of
  screen width, shown at cast (e.g. "POWER WHIP"). Left/center placement.
- **Damage numbers:** yellow pixel font at target, float upward, fade.
- **Combo counter:** large orange text ("3 COMBO"), increments per hit.

---

## EFFECTS — per-file documentation

### 1. grass-razor-leaf.png
- Element: Grass. Recreates: **Razor Leaf** (Venusaur, main video).
- Palette: leaf green `#7ED957`, dark outline `#1B5E20`, deep green `#2E8B3A`.
- 10 frames × 96×64 (strip 960×64).
- Phases: leaves in flight the whole strip; slight sine curve + small leaf
  trail baked in. Loop frames 2–8 for longer distances.
- Playback: projectile — move the strip with the game object at ~260 px/s
  toward the target. No homing. One-shot per throw. Layer: above sprites.

### 2. grass-magical-leaf.png
- Element: Grass. Recreates: **Magical Leaf** (Venusaur, main video) —
  glowing multicolor leaves that home in.
- Palette: cyan `#00E5FF`, pink `#FF69B4`, purple `#BA68C8`, green `#7ED957`,
  white sparkle cores.
- 10 frames × 96×64 (strip 960×64).
- Phases: spawn scattered at caster f0–2 (~33 ms), converge/homing f3–9.
- Playback: homing YES — the convergence is baked in; anchor the strip's
  right-center on the target for the last frames. ~220 px/s feel. One-shot.

### 3. grass-vine-grow.png
- Element: Grass. Recreates: **Power Whip wind-up** (vine grows straight
  up from Venusaur's flower, ~2× sprite height, segmented + thorny,
  glowing white tip) — also usable as Vine Whip growth.
- Palette: `#2E8B3A`, `#56AB54`, outline `#1B5E20`, white tip glow.
- 8 frames × 64×128 (strip 512×128).
- Phases: grow f0–6 (~117 ms), full height hold f7.
- Playback: anchor bottom-center on the caster. Play immediately before
  `grass-vine-sweep.png` for Power Whip. One-shot.

### 4. grass-vine-sweep.png
- Element: Grass. Recreates: **Power Whip / Vine Whip horizontal crack**.
- Palette: same as vine-grow.
- 8 frames × 128×64 (strip 1024×64).
- Phases: extend f0–4, whip-crack downward f5–7; impact moment ≈ f6.
- Playback: anchor left edge at the caster, facing right (flip the strip
  horizontally for left-facing). For plain Vine Whip, play this strip alone
  at 1.5× speed. One-shot.

### 5. grass-drain-orbs.png
- Element: Grass. Recreates: **Mega Drain** (Bulbasaur vs Onix video) —
  glowing green orbs flying BACK from target to caster.
- Palette: glow `#7ED957`, core `#69C85A`, outline `#1B5E20`, white highlight.
- 8 frames × 96×64 (strip 768×64).
- Phases: continuous flow right → left (toward caster) for the whole strip.
- Playback: spawn at the target, end at the caster (flip horizontally if
  the caster is on the right). Loop for the drain duration. Above sprites.

### 6. water-hydro-pump.png
- Element: Water. Recreates: **Hydro Pump** droplet burst (Arena 2D
  trailer frame, Squirtle).
- Palette: water blue `#7EC8E3`, white foam.
- 10 frames × 96×64 (strip 960×64).
- Phases: muzzle burst f0–2, droplet cone in flight f3–6, fade f7–9.
- Playback: projectile cone, ~300 px/s, slight gravity drop baked in.
  No homing. One-shot. Droplet spread is a compact cone (approximation —
  the trailer was only seen as a single frame).

### 7. water-surf-puddle.png — FLOOR LAYER
- Element: Water. Recreates: **Surf** (Goldeen vs Groudon) — translucent
  light-blue puddle with white foam edge spreading across the floor.
- Palette: `#7EC8E3` translucent, inner `#B2E2F4`, white foam.
- 12 frames × 128×48 (strip 1536×48).
- Phases: spread f0–4, hold f5–8, recede + fade f9–11 (total 200 ms).
- Playback: FLOOR layer — draw UNDER sprites at the target's feet. To
  match the video's longer soak, hold frames 6–8 for extra time before
  playing the recede frames.

### 8. electric-charge.png
- Element: Electric. Recreates: **charge-up crackle** before Volt Tackle
  (Luxray video — sparks around mane/tail while crouching).
- Palette: yellow `#FFD400`, cyan `#00E5FF`, pale spark `#FFF096`.
- 10 frames × 64×64 (strip 640×64).
- Phases: spark density builds f0–9; white core flash starts f6.
- Playback: center on the caster during wind-up. One-shot 167 ms, or loop
  2× for a longer charge. Above sprite.

### 9. electric-volt-ball.png
- Element: Electric. Recreates: **Volt Tackle** (Luxray video) — body
  becomes a blue-white lightning ball with jagged cyan bolts.
- Palette: bolt cyan `#00E5FF`, ball `#29B6F6`, white core, `#FFD400` sparks.
- 8 frames × 64×64 (strip 512×64).
- Phases: continuous — bolts rotate/crackle every frame.
- Playback: LOOP centered on the caster for the whole dash. In the video
  the screen also darkens during the dash — that darkening is an
  engine-side overlay, not part of this strip.

### 10. ice-beam.png
- Element: Ice. Recreates: **Ice Beam** (Goldeen vs Groudon) — straight
  beam, impact burst, falling ice shards.
- Palette: beam `#A8D8EA`, inner `#D6F0FA`, white core, shard `#C8EBF8`.
- 10 frames × 128×48 (strip 1280×48).
- Phases: beam extends f0–2, full beam + impact star + falling shards
  f3–8, fade f9.
- Playback: anchor left edge at the caster, rotate the strip to aim.
  One-shot. Pair with `ice-floor-patch.png` at the target's feet.

### 11. ice-floor-patch.png — FLOOR LAYER
- Element: Ice. Recreates: **Ice Beam residue** — flat pale shards left on
  the floor, fading over ~2–3 s in the video.
- Palette: `#BEE6F5`, mid `#A8D8EA`, edge `#78B4D2`, white glints.
- 12 frames × 96×48 (strip 1152×48).
- Phases: appear f0–1, linger f2–7, fade f8–11.
- Playback: FLOOR layer under sprites at the hit position. Hold frames
  3–6 to stretch the total linger to ~2–3 s like the video.

### 12. rock-throw.png
- Element: Rock. Recreates: **Rock Throw** (Onix, Bulbasaur vs Onix) —
  boulder on a curved arc, white-grey dust puff on landing.
- Palette: rock `#8A8A8A`, tan patch `#C2A878`, outline `#3E3A36`,
  dust `#E8E2D6`.
- 10 frames × 96×64 (strip 960×64).
- Phases: parabolic flight f0–7 (arc baked in), landing + dust f8–9.
- Playback: projectile — the arc inside the strip spans ~80 px; for
  longer throws, move the strip and/or time-stretch the flight frames.
  No homing. One-shot.

### 13. ground-dust.png
- Element: Ground. Recreates: beige dust clouds (Groudon entrance /
  heavy landings).
- Palette: `#C2A878`, `#D7C49A`, `#B2986C`.
- 8 frames × 96×48 (strip 768×48).
- Phases: expand f0–3, dissipate f4–7 (133 ms total).
- Playback: at feet / behind sprite layer. One-shot. Also reusable as a
  landing puff under jumps and spawns.

### 14. slash-air.png
- Element: Flying / Normal. Recreates: **Air Slash** (Scyther, main
  video) — white slash arc with a faint red under-arc.
- Palette: white, under-arc `#FFAAAA`.
- 7 frames × 96×96 (strip 672×96).
- Phases: sweep f0–5, fade f6 (~117 ms).
- Playback: center on the slash point in front of the caster; rotate to
  the slash direction. Pair with `speed-lines.png` overlay. One-shot.

### 15. speed-lines.png — OVERLAY
- Element: — (motion overlay). Recreates: diagonal white speed lines
  filling the screen during Air Slash in the main video.
- Palette: white.
- 5 frames × 128×96 (strip 640×96).
- Phases: one pass = 83 ms.
- Playback: FULL-SCREEN overlay (tile/stretch the frame), play 1 pass or
  loop 2–3× during fast slashes/dashes. Lines drift down-left.

### 16. impact-star.png — CORE HIT EFFECT
- Element: generic (all hits). Recreates: the white-yellow 4-point star
  burst at every impact in the source game.
- Palette: outer `#FFD400`, core white.
- 7 frames × 96×96 (strip 672×96). Peak size ≈ 90 px ≈ 1.5× a 64 px sprite.
- Phases: pop f0–1, full f2–3, shrink + fade f4–6 (~117 ms total).
- Playback: center exactly on the impact point, one-shot, always paired
  with `impact-particles.png` in the move's element color + damage number.

### 17. impact-particles.png — 6-ROW SHEET
- Element: all. Square pixel particles (white + element color) that
  scatter and fade in ~0.5 s — the second half of the hit feedback.
- Format: ONE sheet, 6 rows × 8 frames, cell 64×64, sheet 512×384.
  Rows top → bottom: **1 grass `#7ED957` · 2 fire `#FF6B00` ·
  3 water `#7EC8E3` · 4 electric `#FFD400` · 5 ice `#A8D8EA` ·
  6 rock `#C2A878`** (each mixed ~45% white squares).
- Phases per row: burst f0–4, shrink + fade f5–7 (133 ms).
- Playback: center on the impact point, same timing as `impact-star.png`.

### 18. fire-flame-burst.png
- Element: Fire. Recreates: layered flame burst.
- Palette: outer `#FF6B00`, mid `#FFD400`, core `#FFF3B0`, smoke
  `#9E9E9E` / `#BDBDBD`.
- 12 frames × 96×96 (strip 1152×96).
- Phases: ignite/grow f0–3, full burn with flicker f4–8, flames shrink
  and grey smoke takes over f9–11 (200 ms total).
- Playback: anchor bottom-center on the target (or at the caster's mouth
  for a breath-style cast — flip/rotate as needed). One-shot.
- ⚠️ Style note: the fire reference video (Charizard "sakuga") was
  hand-drawn ANIME, not game sprite work. This asset deliberately
  recreates the layered-flame idea in THIS game's pixel style (stepped,
  flat-tone tongues) instead of copying the anime look.

### 19. spawn-pokeball.png
- Element: — (spawn-in). Recreates: the source game's spawn — Pokémon
  appears as a solid RED silhouette connected to its Poké Ball by a red
  beam with a red aura, then color "fills in".
- Palette: reds `#E53935` / `#D32F2F`, beam `#F44336` / `#FF8A80`,
  ball red/white with black band.
- 10 frames × 96×96 (strip 960×96).
- Phases: ball + beam ignite f0–1, silhouette grows f2–7 (~117 ms),
  sparkles f5–9, silhouette turns semi-transparent f8–9.
- Playback: at the spawn point, one-shot (~167 ms). The silhouette in
  this strip is a GENERIC blob shape. Two integration options for
  Muse 1: (a) play this strip as-is for a generic spawn flash; or
  (b) for the exact species shape, render the real sprite with a solid
  red tint using this strip's timing (beam frames + fade-out), which
  matches the video most closely. The "color fill-in" moment = crossfade
  from red silhouette to the real sprite over f7–9.

---

## NOT BUILT — Dark / Ghost and Psychic

**Status: chưa đủ bằng chứng — chờ xem thêm video.**
No Dark/Ghost or Psychic move was watched in full during research (only
search thumbnails: dark purple-black Grimmsnarl/Dusclops, pink-purple
Mega Gardevoir). Per the honesty rule, NO assets were invented for these
types. Tentative palette hints below are **UNVERIFIED** and must not be
treated as style reference until a full video is watched:

- Dark/Ghost (unverified hint): purple-black palette, smoke-like
  particles, glowing eyes/motes, dissolve-style fade.
- Psychic (unverified hint): pink-purple palette, star motes and
  concentric rings, floating/slow motion.

## Faithful vs approximation

- Faithful to video: hit reaction (star + square particles + damage
  number, no flash/knockback), spawn sequence structure, vine grow→sweep
  structure, drain orbs direction (target → caster), surf puddle as a
  floor layer, ice residue lingering on the floor, speed-lines overlay,
  volt-ball look.
- Approximations by Muse 2: exact frame counts/timings (TikTok gives no
  frame data — counts are craft choices at 60 fps), hydro-pump droplet
  cone (single trailer frame seen), magical-leaf convergence path,
  generic spawn silhouette shape, fire burst rebuilt in pixel style
  instead of the anime reference style.

## Credits / license

All PNG assets in this folder are **original creations by Muse 2**,
drawn procedurally with Python PIL for this project. No artwork, sprites
or frames were copied from any game or video. Style references (watched,
public TikTok gameplay):

- Main: @real.time.arena.b — Scyther vs Venusaur,
  https://www.tiktok.com/@real.time.arena.b/video/7715238083280555285
- Goldeen vs Groudon: https://www.tiktok.com/@real.time.arena.b/video/7715107580061715764
- Bulbasaur vs Onix: https://www.tiktok.com/@real.time.arena.b/video/7715567844502621461
- Secondary: Charizard sakuga clip (@ddamsho), Luxray Volt Tackle clip
  (@elainalovepokemon), Pokémon Arena 2D trailer (@big.kid.nation).

Pokémon is a trademark of Nintendo / Creatures Inc. / GAME FREAK inc.;
this is a non-commercial fan project.
