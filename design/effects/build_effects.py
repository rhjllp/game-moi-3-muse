#!/usr/bin/env python3
"""Muse 2 - visual effects pack builder (Pokemon Real Time Arena style).
Original procedural pixel-art assets drawn with PIL. No game assets copied.
Run: python3 build_effects.py  -> writes PNG strips + preview-contact-sheet.png
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
REGISTRY = []  # dicts: file, frames(list of PIL images), fw, fh, kind('strip'|'rows'), rows

# ---------- helpers ----------
def fr(w, h):
    return Image.new('RGBA', (w, h), (0, 0, 0, 0))

def fade(img, factor):
    if factor >= 0.999:
        return img
    a = img.split()[3].point(lambda v: int(v * max(0.0, factor)))
    img.putalpha(a)
    return img

def circ(d, cx, cy, r, fill, outline=None, width=1):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)

def diamond(d, cx, cy, w, h, fill, outline=None):
    d.polygon([(cx, cy - h), (cx + w, cy), (cx, cy + h), (cx - w, cy)], fill=fill, outline=outline)

def star4(d, cx, cy, R, r, fill, outline=None):
    pts = []
    for i in range(8):
        ang = math.radians(i * 45 - 90)
        rad = R if i % 2 == 0 else r
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill, outline=outline)

def plus(d, cx, cy, s, color, wdt=2):
    d.rectangle([cx - s, cy - wdt // 2, cx + s, cy + wdt // 2], fill=color)
    d.rectangle([cx - wdt // 2, cy - s, cx + wdt // 2, cy + s], fill=color)

def bolt_pts(x0, y0, x1, y1, jag, rng):
    """jagged polyline points between two points"""
    n = 4
    pts = [(x0, y0)]
    for i in range(1, n):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t
        dx, dy = x1 - x0, y1 - y0
        L = max(1.0, math.hypot(dx, dy))
        off = rng.uniform(-jag, jag)
        pts.append((x + (-dy / L) * off, y + (dx / L) * off))
    pts.append((x1, y1))
    return pts

def leaf(d, cx, cy, w, h, fill, outline, vein=True):
    diamond(d, cx, cy, w + 1, h + 1, outline)
    diamond(d, cx, cy, w, h, fill)
    if vein:
        d.line([(cx - w + 2, cy), (cx + w - 2, cy)], fill=outline, width=1)

def save_strip(name, frames, kind='strip', rows=1):
    fw, fh = frames[0].size
    if kind == 'rows':
        strip = Image.new('RGBA', (fw * (len(frames) // rows), fh * rows), (0, 0, 0, 0))
        per = len(frames) // rows
        for i, f in enumerate(frames):
            strip.alpha_composite(f, ((i % per) * fw, (i // per) * fh))
    else:
        strip = Image.new('RGBA', (fw * len(frames), fh), (0, 0, 0, 0))
        for i, f in enumerate(frames):
            strip.alpha_composite(f, (i * fw, 0))
    strip.save(os.path.join(OUT, name))
    REGISTRY.append(dict(file=name, frames=frames, fw=fw, fh=fh, kind=kind, rows=rows))
    print('built', name, strip.size)

DARK = (20, 40, 24, 255)  # dark outline green-black

# ---------- 1. grass-razor-leaf : 96x64 x10 ----------
def fx_razor_leaf():
    rng = random.Random(11)
    W, H, N = 96, 64, 10
    leaves = [  # (phase offset, y base, size)
        (0.0, 26, 9), (0.35, 38, 7), (0.7, 18, 6)]
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        for off, yb, s in leaves:
            p = (t / (N - 1) + off) % 1.15
            x = -10 + p * 110
            y = yb + math.sin(p * 5.0) * 5
            rot = (t + int(off * 10)) % 4  # fake rotation via aspect swap
            w, h = (s, s // 2 + 2) if rot % 2 == 0 else (s // 2 + 2, s)
            if -8 < x < W + 8:
                leaf(d, x, y, w, h, (126, 217, 87, 255), (27, 94, 32, 255))
            # trail mini-leaves
            for k in range(1, 4):
                tx, ty = x - k * 9, y + math.sin((p - k * 0.03) * 5.0) * 5 + k * 2
                if 0 < tx < W:
                    diamond(d, tx, ty, 3, 2, (126, 217, 87, 180))
        frames.append(img)
    save_strip('grass-razor-leaf.png', frames)

# ---------- 2. grass-magical-leaf : 96x64 x10 ----------
def fx_magical_leaf():
    rng = random.Random(22)
    W, H, N = 96, 64, 10
    cols = [(0, 229, 255), (255, 105, 180), (186, 104, 200), (126, 217, 87)]
    motes = []
    for i in range(9):
        motes.append(dict(x0=rng.uniform(4, 40), y0=rng.uniform(8, 56),
                          x1=rng.uniform(66, 92), y1=rng.uniform(24, 42),
                          c=cols[i % 4], s=rng.choice([4, 5, 6]), ph=rng.uniform(0, 6)))
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        p = t / (N - 1)
        for m in motes:
            x = m['x0'] + (m['x1'] - m['x0']) * p
            y = m['y0'] + (m['y1'] - m['y0']) * p + math.sin(p * 6 + m['ph']) * 6 * (1 - p)
            glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            gd = ImageDraw.Draw(glow)
            circ(gd, x, y, m['s'] + 4, m['c'] + (60,))
            img.alpha_composite(glow)
            d = ImageDraw.Draw(img)
            leaf(d, x, y, m['s'], max(2, m['s'] // 2), m['c'] + (255,), (255, 255, 255, 255), vein=False)
            circ(d, x, y, 1, (255, 255, 255, 255))
        for i in range(4):  # twinkles
            sx = (i * 23 + t * 7) % W; sy = (i * 17 + 9) % H
            if (t + i) % 3 == 0:
                plus(d, sx, sy, 3, (255, 255, 255, 220))
        frames.append(img)
    save_strip('grass-magical-leaf.png', frames)

# ---------- 3a. grass-vine-grow : 64x128 x8 ----------
def vine_path(cx, base_y, height, sway, n=16):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((cx + math.sin(t * 3.2) * sway * t, base_y - height * t))
    return pts

def draw_vine(d, pts, upto, tip_glow=True):
    dark = (27, 94, 32, 255); mid = (46, 139, 58, 255); lite = (86, 171, 84, 255)
    n = min(upto, len(pts))
    for i in range(n):
        x, y = pts[i]
        r = 6 - (i // 6)
        circ(d, x, y, r + 1, dark)
        circ(d, x, y, r, mid if i % 2 == 0 else lite)
        if i % 3 == 2 and i > 0:  # thorn
            side = 1 if (i // 3) % 2 == 0 else -1
            d.polygon([(x + side * r, y - 2), (x + side * (r + 6), y + 1), (x + side * r, y + 3)], fill=dark)
    if tip_glow and n > 1:
        x, y = pts[n - 1]
        circ(d, x, y, 5, (255, 255, 255, 110))
        circ(d, x, y, 2, (255, 255, 255, 255))

def fx_vine_grow():
    W, H, N = 64, 128, 8
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        hgt = 18 + (104 - 18) * (t / (N - 1)) ** 0.8
        pts = vine_path(32, 126, hgt, 5)
        draw_vine(d, pts, len(pts))
        # base leaves
        leaf(d, 22, 122, 7, 3, (126, 217, 87, 255), (27, 94, 32, 255))
        leaf(d, 43, 124, 6, 3, (126, 217, 87, 255), (27, 94, 32, 255))
        frames.append(img)
    save_strip('grass-vine-grow.png', frames)

# ---------- 3b. grass-vine-sweep : 128x64 x8 ----------
def fx_vine_sweep():
    W, H, N = 128, 64, 8
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        if t < 5:
            p = (t + 1) / 5.0
            ctrl_y, end_y = 8, 30
        else:
            p = 1.0
            k = (t - 4) / 3.0
            ctrl_y, end_y = 8 + 20 * k, 30 + 20 * k  # whip cracks downward
        pts = []
        steps = 22
        for i in range(steps + 1):
            u = i / steps * p
            x = (1 - u) ** 2 * 4 + 2 * (1 - u) * u * 62 + u ** 2 * 122
            y = (1 - u) ** 2 * 46 + 2 * (1 - u) * u * ctrl_y + u ** 2 * end_y
            pts.append((x, y))
        draw_vine(d, pts, len(pts), tip_glow=(t >= 4))
        frames.append(img)
    save_strip('grass-vine-sweep.png', frames)

# ---------- 4. grass-drain-orbs : 96x64 x8 ----------
def fx_drain_orbs():
    rng = random.Random(44)
    W, H, N = 96, 64, 8
    orbs = [dict(x=rng.uniform(58, 92), y=rng.uniform(14, 50), r=rng.choice([4, 5, 6]),
                 drift=rng.uniform(38, 62), ph=rng.uniform(0, 6)) for _ in range(6)]
    frames = []
    for t in range(N):
        img = fr(W, H)
        p = t / (N - 1)
        for o in orbs:
            x = o['x'] - o['drift'] * p           # flows back toward caster (left)
            y = o['y'] + math.sin(p * 5 + o['ph']) * 4
            r = o['r'] * (1 + 0.18 * math.sin(t * 1.7 + o['ph']))
            glow = fr(W, H); gd = ImageDraw.Draw(glow)
            circ(gd, x, y, r + 6, (126, 217, 87, 60))
            circ(gd, x, y, r + 3, (126, 217, 87, 110))
            img.alpha_composite(glow)
            d = ImageDraw.Draw(img)
            circ(d, x, y, r, (105, 200, 90, 255), outline=(27, 94, 32, 255))
            circ(d, x - r * 0.3, y - r * 0.3, max(1, r * 0.4), (235, 255, 230, 255))
            plus(d, x + r + 6, y + 3, 2, (180, 255, 170, 200))
        frames.append(img)
    save_strip('grass-drain-orbs.png', frames)

# ---------- 5. water-hydro-pump : 96x64 x10 ----------
def fx_hydro_pump():
    rng = random.Random(55)
    W, H, N = 96, 64, 10
    drops = []
    for i in range(26):
        drops.append(dict(ang=rng.uniform(-0.38, 0.38), spd=rng.uniform(30, 88),
                          s=rng.uniform(2.5, 5.5), foam=rng.random() < 0.35,
                          delay=rng.uniform(0, 0.25)))
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        p = t / (N - 1)
        for dr in drops:
            q = max(0.0, p - dr['delay']) / max(0.01, (1 - dr['delay']))
            if q <= 0:
                continue
            dist = dr['spd'] * q
            x = 6 + math.cos(dr['ang']) * dist
            y = 32 + math.sin(dr['ang']) * dist + dist * dist * 0.0016
            a = 255 if t < 7 else int(255 * (1 - (t - 6) / 3.0))
            col = (255, 255, 255, a) if dr['foam'] else (126, 200, 227, a)
            s = dr['s'] * (1 - 0.3 * q)
            d.ellipse([x - s * 1.4, y - s, x + s * 1.4, y + s], fill=col)
            if not dr['foam']:
                circ(d, x - s * 0.4, y - s * 0.35, max(1, s * 0.35), (255, 255, 255, a))
        # muzzle splash at origin
        circ(d, 6, 32, 5 - min(4, t // 3), (255, 255, 255, 230))
        frames.append(fade(img, 1.0))
    save_strip('water-hydro-pump.png', frames)

# ---------- 6. water-surf-puddle : 128x48 x12 (floor layer) ----------
def fx_surf_puddle():
    W, H, N = 128, 48, 12
    rng = random.Random(66)
    foam_seeds = [(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(14)]
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        if t < 5:
            grow = (t + 1) / 5.0
        elif t < 9:
            grow = 1.0
        else:
            grow = 1.0 - (t - 8) / 3.0 * 0.55
        w = 118 * grow; h = 30 * grow
        cx, cy = 64, 27
        alpha_f = 1.0 if t < 9 else 1.0 - (t - 8) / 3.0 * 0.7
        layer = fr(W, H); ld = ImageDraw.Draw(layer)
        ld.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(126, 200, 227, 105))
        ld.ellipse([cx - w / 3, cy - h / 3.2, cx + w / 3, cy + h / 3.2], fill=(178, 226, 244, 120))
        for fx_, fy_ in foam_seeds:  # foam scallops on rim
            ang = math.atan2(fy_, fx_)
            ex = cx + math.cos(ang) * (w / 2 - 3); ey = cy + math.sin(ang) * (h / 2 - 2)
            circ(ld, ex, ey, 2.4, (255, 255, 255, 235))
        circ(ld, cx - w * 0.2, cy - 2, 3, (255, 255, 255, 200))
        circ(ld, cx + w * 0.25, cy + 3, 2.4, (255, 255, 255, 200))
        frames.append(fade(layer, alpha_f))
    save_strip('water-surf-puddle.png', frames)

# ---------- 7. electric-charge : 64x64 x10 ----------
def fx_electric_charge():
    W, H, N = 64, 64, 10
    frames = []
    for t in range(N):
        rng = random.Random(700 + t)
        img = fr(W, H); d = ImageDraw.Draw(img)
        cx = cy = 32
        n_bolts = 3 + (t * 5) // N + 1
        for i in range(n_bolts):
            ang = rng.uniform(0, math.pi * 2)
            r0 = rng.uniform(4, 8); r1 = r0 + rng.uniform(9, 15 + t)
            pts = bolt_pts(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang),
                           cx + r1 * math.cos(ang), cy + r1 * math.sin(ang), 3.5, rng)
            col = (255, 212, 0, 255) if i % 2 == 0 else (0, 229, 255, 255)
            d.line(pts, fill=col, width=2)
        for i in range(2 + t):  # square sparks
            sx = cx + rng.uniform(-20, 20); sy = cy + rng.uniform(-20, 20)
            s = rng.choice([2, 3])
            d.rectangle([sx, sy, sx + s, sy + s], fill=(255, 240, 150, 255))
        if t >= 6:
            circ(d, cx, cy, 3 + (t - 6), (255, 255, 255, 200))
        frames.append(img)
    save_strip('electric-charge.png', frames)

# ---------- 8. electric-volt-ball : 64x64 x8 ----------
def fx_volt_ball():
    W, H, N = 64, 64, 8
    frames = []
    for t in range(N):
        rng = random.Random(800 + t)
        img = fr(W, H)
        cx = cy = 32
        glow = fr(W, H); gd = ImageDraw.Draw(glow)
        circ(gd, cx, cy, 24, (0, 229, 255, 55))
        circ(gd, cx, cy, 18, (0, 229, 255, 70))
        img.alpha_composite(glow)
        d = ImageDraw.Draw(img)
        for i in range(5):  # radiating jagged bolts, rotating
            ang = i * (math.pi * 2 / 5) + t * 0.45
            pts = bolt_pts(cx + 9 * math.cos(ang), cy + 9 * math.sin(ang),
                           cx + rng.uniform(22, 29) * math.cos(ang),
                           cy + rng.uniform(22, 29) * math.sin(ang), 4, rng)
            d.line(pts, fill=(0, 229, 255, 255), width=3)
            d.line(pts, fill=(255, 255, 255, 255), width=1)
        circ(d, cx, cy, 13, (41, 182, 246, 255), outline=(0, 150, 200, 255))
        circ(d, cx, cy, 8, (225, 250, 255, 255))
        circ(d, cx - 3, cy - 3, 3, (255, 255, 255, 255))
        for i in range(3):
            sx = cx + rng.uniform(-24, 24); sy = cy + rng.uniform(-24, 24)
            d.rectangle([sx, sy, sx + 2, sy + 2], fill=(255, 212, 0, 255))
        frames.append(img)
    save_strip('electric-volt-ball.png', frames)

# ---------- 9. ice-beam : 128x48 x10 ----------
def fx_ice_beam():
    rng = random.Random(99)
    W, H, N = 128, 48, 10
    shards = [dict(x=rng.uniform(96, 120), sp=rng.uniform(14, 30), s=rng.uniform(3, 6),
                   ph=rng.uniform(0, 4)) for _ in range(7)]
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        cy = 24
        blen = [36, 76, 104][t] if t < 3 else 104
        flick = [0, 1, -1, 1, 0, -1, 1, 0, 0, 0][t]
        a = 255 if t < 9 else 140
        d.rectangle([0, cy - 7 + flick, blen, cy + 7 - flick], fill=(168, 216, 234, a - 40))
        d.rectangle([0, cy - 4, blen, cy + 4], fill=(214, 240, 250, a))
        d.rectangle([0, cy - 1, blen, cy + 2], fill=(255, 255, 255, a))
        for i in range(5):  # icy teeth along beam
            tx = 12 + i * 20 + (t % 2) * 3
            if tx < blen - 4:
                d.polygon([(tx, cy - 7), (tx + 5, cy - 11), (tx + 9, cy - 7)], fill=(168, 216, 234, a - 40))
        if t >= 2:  # impact burst + falling shards
            star4(d, 110, cy, 13, 5, (255, 255, 255, 255))
            star4(d, 110, cy, 8, 3, (168, 216, 234, 255))
            for s in shards:
                sy = cy + ((t - 2) * s['sp'] * 0.14 + s['ph']) % 20
                diamond(d, s['x'], sy, s['s'], s['s'] * 0.7, (200, 235, 248, 230), (120, 180, 210, 255))
        frames.append(fade(img, 1.0 if t < 9 else 0.6))
    save_strip('ice-beam.png', frames)

# ---------- 10. ice-floor-patch : 96x48 x12 (floor layer, lingers) ----------
def fx_ice_patch():
    rng = random.Random(1010)
    W, H, N = 96, 48, 12
    shards = []
    for i in range(12):
        shards.append(dict(x=48 + rng.uniform(-36, 36), y=30 + rng.uniform(-8, 9),
                           w=rng.uniform(6, 15), h=rng.uniform(2.5, 4.5)))
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        appear = 1.0 if t >= 1 else 0.55
        a = appear if t < 8 else 1.0 - (t - 7) / 4.0 * 0.85
        layer = fr(W, H); ld = ImageDraw.Draw(layer)
        ld.ellipse([10, 18, 86, 42], fill=(168, 216, 234, 60))
        for s in shards:
            diamond(ld, s['x'], s['y'], s['w'], s['h'], (190, 230, 245, 235), (120, 180, 210, 255))
            ld.line([(s['x'] - s['w'] * 0.6, s['y']), (s['x'] + s['w'] * 0.6, s['y'])],
                    fill=(255, 255, 255, 200), width=1)
        frames.append(fade(layer, max(0.08, a)))
    save_strip('ice-floor-patch.png', frames)

# ---------- 11. rock-throw : 96x64 x10 ----------
def boulder(d, cx, cy, r, squash=1.0):
    pts = []
    for i in range(8):
        ang = i * math.pi / 4 + 0.3
        rr = r * (0.85 + 0.2 * ((i * 7) % 3) / 2)
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * squash))
    d.polygon(pts, fill=(138, 138, 138, 255), outline=(62, 58, 54, 255))
    d.polygon([(cx - r * 0.5, cy - r * 0.4), (cx + r * 0.1, cy - r * 0.6), (cx + r * 0.2, cy - r * 0.05),
               (cx - r * 0.35, cy + r * 0.1)], fill=(194, 168, 120, 255))
    d.polygon([(cx - r * 0.55, cy + r * 0.25), (cx - r * 0.1, cy + r * 0.05), (cx + r * 0.05, cy + r * 0.5),
               (cx - r * 0.4, cy + r * 0.55)], fill=(169, 169, 169, 255))

def fx_rock_throw():
    W, H, N = 96, 64, 10
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        if t < 8:
            x = 10 + t * 10.5
            y = 46 - math.sin(math.pi * t / 8.0) * 27
            boulder(d, x, y, 11)
            for k in range(1, 3):  # motion dust
                circ(d, x - k * 10, y + k * 4, 2.5, (220, 210, 195, 140))
        else:
            k = t - 7  # landed: dust puff grows
            boulder(d, 86, 49, 11, squash=0.8)
            for i, (dx, rr) in enumerate([(-13, 6), (-5, 8), (4, 9), (12, 6), (0, 6)]):
                circ(d, 86 + dx, 50 - k * 2 - (i % 2) * 2, rr * k, (232, 226, 214, 200))
                circ(d, 86 + dx, 50 - k * 2 - (i % 2) * 2, rr * k * 0.6, (255, 255, 255, 190))
        frames.append(img)
    save_strip('rock-throw.png', frames)

# ---------- 12. ground-dust : 96x48 x8 ----------
def fx_ground_dust():
    rng = random.Random(1212)
    W, H, N = 96, 48, 8
    puffs = [dict(x=48 + rng.uniform(-30, 30), r=rng.uniform(6, 13), rise=rng.uniform(2, 7),
                  tone=rng.choice([(194, 168, 120), (215, 196, 154), (178, 152, 108)]))
             for _ in range(9)]
    frames = []
    for t in range(N):
        img = fr(W, H)
        grow = (t + 1) / N
        a = 1.0 if t < 4 else 1.0 - (t - 3) / 4.0 * 0.8
        layer = fr(W, H); ld = ImageDraw.Draw(layer)
        for p in puffs:
            r = p['r'] * (0.4 + grow * 0.9)
            y = 40 - p['rise'] * grow
            circ(ld, p['x'], y, r, p['tone'] + (200,))
        circ(ld, 48, 38 - 3 * grow, 15 * (0.4 + grow * 0.8), (222, 205, 168, 170))
        frames.append(fade(layer, a))
    save_strip('ground-dust.png', frames)

# ---------- 13. slash-air : 96x96 x7 ----------
def fx_slash_air():
    W, H, N = 96, 96, 7
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        sweep = t / (N - 1)
        a0 = -130 + sweep * 60
        a1 = -30 + sweep * 95
        box = [14, 14, 82, 82]
        d.arc(box, a0, a1, fill=(255, 170, 170, 190), width=9)
        d.arc(box, a0 + 4, a1, fill=(255, 255, 255, 255), width=5)
        d.arc([24, 24, 72, 72], a0 + 8, a1, fill=(255, 255, 255, 235), width=3)
        # tip spark squares
        ang = math.radians(a1)
        tx, ty = 48 + 34 * math.cos(ang), 48 + 34 * math.sin(ang)
        for dx, dy, s in [(0, 0, 4), (7, -4, 3), (-5, 6, 2)]:
            d.rectangle([tx + dx, ty + dy, tx + dx + s, ty + dy + s], fill=(255, 255, 255, 255))
        frames.append(fade(img, 1.0 if t < N - 1 else 0.55))
    save_strip('slash-air.png', frames)

# ---------- 14. speed-lines : 128x96 x5 ----------
def fx_speed_lines():
    rng = random.Random(1414)
    W, H, N = 128, 96, 5
    lines = [dict(y=rng.uniform(2, 92), x=rng.uniform(30, 150), ln=rng.uniform(22, 62),
                  w=rng.choice([2, 2, 3]), sp=rng.uniform(16, 30)) for _ in range(13)]
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        a = 235 if t < 4 else 130
        for L in lines:
            x = L['x'] - L['sp'] * t
            y = L['y'] + L['sp'] * t * 0.35  # diagonal drift (down-left)
            d.line([(x, y), (x - L['ln'], y + L['ln'] * 0.35)], fill=(255, 255, 255, a), width=L['w'])
        frames.append(img)
    save_strip('speed-lines.png', frames)

# ---------- 15. impact-star : 96x96 x7  (core hit effect, ~1.5x a 64px sprite) ----------
def fx_impact_star():
    W, H, N = 96, 96, 7
    scales = [0.30, 0.72, 1.0, 1.0, 0.82, 0.55, 0.30]
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        s = scales[t]
        a = 1.0 if t < 5 else (0.65 if t == 5 else 0.35)
        layer = fr(W, H); ld = ImageDraw.Draw(layer)
        star4(ld, 48, 48, 45 * s, 13 * s, (255, 212, 0, 255))
        star4(ld, 48, 48, 33 * s, 9 * s, (255, 255, 255, 255))
        circ(ld, 48, 48, 6 * s, (255, 255, 255, 255))
        if t >= 2:
            for i, (dx, dy) in enumerate([(1, -1), (-1, -1), (1, 1), (-1, 1)]):
                dist = (t - 1) * 9
                d2 = ImageDraw.Draw(img)
                d2.rectangle([48 + dx * dist - 2, 48 + dy * dist - 2,
                              48 + dx * dist + 2, 48 + dy * dist + 2], fill=(255, 230, 120, 255))
        frames.append(fade(layer, a) if False else _comp(img, fade(layer, a)))
    save_strip('impact-star.png', frames)

def _comp(base, top):
    base.alpha_composite(top, (0, 0))
    return base

# ---------- 16. impact-particles : sheet, 6 rows x 8 frames of 64x64 ----------
def fx_impact_particles():
    W, H, N = 64, 64, 8
    variants = [('grass', (126, 217, 87)), ('fire', (255, 107, 0)), ('water', (126, 200, 227)),
                ('electric', (255, 212, 0)), ('ice', (168, 216, 234)), ('rock', (194, 168, 120))]
    all_frames = []
    for vi, (vname, vcol) in enumerate(variants):
        rng = random.Random(1600 + vi)
        parts = []
        for i in range(15):
            ang = rng.uniform(0, math.pi * 2)
            parts.append(dict(ang=ang, sp=rng.uniform(9, 26), s=rng.choice([3, 4, 5, 6]),
                              white=rng.random() < 0.45, grav=rng.uniform(0.2, 1.0)))
        for t in range(N):
            img = fr(W, H); d = ImageDraw.Draw(img)
            q = (t + 1) / N
            for p in parts:
                dist = p['sp'] * (1 - (1 - q) ** 2) * 1.15
                x = 32 + math.cos(p['ang']) * dist
                y = 32 + math.sin(p['ang']) * dist + p['grav'] * q * q * 10
                s = p['s'] * (1.0 if t < 5 else 1 - (t - 4) / 3.0 * 0.6)
                a = 255 if t < 6 else int(255 * (1 - (t - 5) / 2.0))
                col = (255, 255, 255, a) if p['white'] else vcol + (a,)
                d.rectangle([x - s / 2, y - s / 2, x + s / 2, y + s / 2], fill=col)
            all_frames.append(img)
    save_strip('impact-particles.png', all_frames, kind='rows', rows=6)

# ---------- 17. fire-flame-burst : 96x96 x12 (pixel-style recreation) ----------
def fx_fire():
    rng = random.Random(1717)
    W, H, N = 96, 96, 12
    tongues = [dict(x=48 + dx, w=w, h=h, ph=rng.uniform(0, 6))
               for dx, w, h in [(-26, 15, 44), (-13, 18, 60), (0, 22, 74), (13, 18, 58), (26, 15, 42)]]
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        if t < 4:
            grow = (t + 1) / 4.0; smoke = 0.0
        elif t < 9:
            grow = 1.0; smoke = 0.0
        else:
            grow = 1.0 - (t - 8) / 3.0 * 0.75; smoke = (t - 8) / 3.0
        def flame(cx, w, h, col):
            steps = 7
            for i in range(steps):
                ww = w * (1 - i / steps * 0.85) * (1 + 0.08 * math.sin(t * 2.1 + i))
                yy0 = 92 - h * (i + 1) / steps; yy1 = 92 - h * i / steps
                d.rectangle([cx - ww / 2, yy0, cx + ww / 2, yy1], fill=col)
            d.rectangle([cx - 1.5, 92 - h - 3, cx + 1.5, 92 - h], fill=col)  # tip
        for tg in tongues:
            h = tg['h'] * grow * (1 + 0.07 * math.sin(t * 2.4 + tg['ph']))
            flame(tg['x'], tg['w'], h, (255, 107, 0, 255))
        for tg in tongues:
            h = tg['h'] * grow * 0.62 * (1 + 0.07 * math.cos(t * 2.7 + tg['ph']))
            flame(tg['x'], tg['w'] * 0.62, h, (255, 212, 0, 255))
        for tg in tongues:
            h = tg['h'] * grow * 0.32
            flame(tg['x'], tg['w'] * 0.34, h, (255, 243, 176, 255))
        if smoke > 0:  # grey smoke takes over at the end
            for i in range(6):
                sx = 26 + i * 9 + rng.uniform(-2, 2)
                sy = 34 - smoke * 14 - (i % 3) * 5
                r = 5 + smoke * 6
                circ(d, sx, sy, r, (158, 158, 158, int(190 * smoke)))
                circ(d, sx + 3, sy - 2, r * 0.6, (189, 189, 189, int(170 * smoke)))
        frames.append(img)
    save_strip('fire-flame-burst.png', frames)

# ---------- 18. spawn-pokeball : 96x96 x10 ----------
def fx_spawn():
    W, H, N = 96, 96, 10
    frames = []
    for t in range(N):
        img = fr(W, H); d = ImageDraw.Draw(img)
        # --- silhouette layer (generic blob creature, solid red) ---
        sil = fr(W, H); sd = ImageDraw.Draw(sil)
        circ(sd, 48, 34, 30, (229, 57, 53, 70))            # aura glow
        sd.polygon([(36, 22), (31, 4), (45, 14)], fill=(211, 47, 47, 255))   # ear L
        sd.polygon([(60, 22), (65, 4), (51, 14)], fill=(211, 47, 47, 255))   # ear R
        sd.ellipse([29, 16, 67, 56], fill=(211, 47, 47, 255))                # body
        sd.ellipse([38, 48, 58, 62], fill=(211, 47, 47, 255))                # base
        if t == 0:
            pass  # ball only
        elif t == 1:
            small = sil.resize((48, 48), Image.NEAREST)
            img.alpha_composite(small, (24, 14))
        elif t < 8:
            s = 0.55 + 0.45 * (t - 1) / 6.0
            sz = int(96 * s)
            big = sil.resize((sz, sz), Image.NEAREST)
            img.alpha_composite(big, (48 - sz // 2, 62 - sz))
        else:
            fade_sil = fade(sil.copy(), 0.75 if t == 8 else 0.45)
            img.alpha_composite(fade_sil, (0, 0))
        d = ImageDraw.Draw(img)
        if t >= 1:  # red beam ball -> silhouette
            d.rectangle([46, 58, 50, 76], fill=(244, 67, 54, 210))
            d.rectangle([47, 58, 49, 76], fill=(255, 138, 128, 230))
        # --- pokeball ---
        circ(d, 48, 84, 10, (255, 255, 255, 255), outline=(33, 33, 33, 255), width=2)
        d.pieslice([38, 74, 58, 94], 180, 360, fill=(229, 57, 53, 255), outline=(33, 33, 33, 255), width=2)
        d.rectangle([38, 82, 58, 85], fill=(33, 33, 33, 255))
        circ(d, 48, 84, 3, (255, 255, 255, 255), outline=(33, 33, 33, 255))
        if t >= 5:  # white sparkles around silhouette
            for i, (sx, sy) in enumerate([(18, 20), (78, 16), (70, 44), (24, 46)]):
                if (t + i) % 2 == 0:
                    plus(d, sx, sy, 4, (255, 255, 255, 230))
        frames.append(img)
    save_strip('spawn-pokeball.png', frames)

# ---------- preview contact sheet ----------
def contact_sheet():
    cols, cell_w, cell_h = 5, 176, 158
    rows = math.ceil(len(REGISTRY) / cols)
    W, H = cols * cell_w, rows * cell_h
    img = Image.new('RGBA', (W, H), (30, 42, 34, 255))
    d = ImageDraw.Draw(img)
    for gy in range(rows):  # arena floor grid dots
        for gx in range(cols):
            d.rectangle([gx * cell_w + 3, gy * cell_h + 3, (gx + 1) * cell_w - 3, (gy + 1) * cell_h - 3],
                        outline=(52, 71, 58, 255))
    try:
        font = ImageFont.load_default(size=13)
        font_s = ImageFont.load_default(size=11)
    except TypeError:
        font = ImageFont.load_default(); font_s = font
    for i, e in enumerate(REGISTRY):
        cx, cy = (i % cols) * cell_w, (i // cols) * cell_h
        frames = e['frames']
        if e['kind'] == 'rows':
            per = len(frames) // e['rows']
            mid = frames[3 * per + per // 2]  # electric row, mid frame
        else:
            mid = frames[len(frames) // 2]
        scale = min(120 / e['fw'], 104 / e['fh'])
        scale = max(1, int(scale)) if scale >= 1 else 1
        prev = mid.resize((e['fw'] * scale, e['fh'] * scale), Image.NEAREST) if scale > 1 else mid
        img.alpha_composite(prev, (cx + (cell_w - prev.width) // 2, cy + 6 + (108 - prev.height) // 2))
        label = e['file'].replace('.png', '')
        d.text((cx + 8, cy + 118), label, fill=(255, 255, 255, 255), font=font)
        n = len(frames) // e['rows'] if e['kind'] == 'rows' else len(frames)
        info = f"{n} frames x {e['fw']}x{e['fh']}" + (f" x {e['rows']} rows" if e['kind'] == 'rows' else '')
        d.text((cx + 8, cy + 136), info, fill=(170, 200, 175, 255), font=font_s)
    img.convert('RGB').save(os.path.join(OUT, 'preview-contact-sheet.png'))
    print('built preview-contact-sheet.png', img.size)

# ---------- verification ----------
def verify():
    print('\n--- VERIFY ---')
    ok = True
    for e in REGISTRY:
        p = os.path.join(OUT, e['file'])
        im = Image.open(p); im.load()
        bands = im.getbands()
        if e['kind'] == 'rows':
            exp = (e['fw'] * (len(e['frames']) // e['rows']), e['fh'] * e['rows'])
        else:
            exp = (e['fw'] * len(e['frames']), e['fh'])
        good = (im.size == exp) and ('A' in bands)
        ok = ok and good
        print(f"{e['file']}: size={im.size} expected={exp} mode={im.mode} alpha={'A' in bands} -> {'OK' if good else 'FAIL'}")
    print('ALL OK' if ok else 'FAILURES PRESENT')
    return ok

if __name__ == '__main__':
    fx_razor_leaf(); fx_magical_leaf(); fx_vine_grow(); fx_vine_sweep()
    fx_drain_orbs(); fx_hydro_pump(); fx_surf_puddle()
    fx_electric_charge(); fx_volt_ball(); fx_ice_beam(); fx_ice_patch()
    fx_rock_throw(); fx_ground_dust(); fx_slash_air(); fx_speed_lines()
    fx_impact_star(); fx_impact_particles(); fx_fire(); fx_spawn()
    contact_sheet()
    verify()
