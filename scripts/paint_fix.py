# -*- coding: utf-8 -*-
"""宋词卷 · 弱项主图重绘（061/062/063/068/070/071/075/079）。

paint_songci.py 末尾会把这批函数覆盖进去。跑法：
    python3 scripts/paint_songci.py 061 062 063 068 070 071 075 079
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
import shapes as shv

W, H = sp.W, sp.H


# ---------- 基本料 ----------
def _grad(d, top, bot):
    for i in range(76):
        t = i / 75
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3)) + (255,))


def _a(c, a):
    return tuple(c[:3]) + (a,)


def _linspace(x0, x1, n):
    return [x0 + (x1 - x0) * (i / max(1, n - 1)) for i in range(n)]


def _jitter(x, seed, amp):
    """确定性微扰，避免线条过于机械。"""
    return x + amp * math.sin(seed * 1.7 + 0.3) * 0.6 + amp * math.cos(seed * 0.9) * 0.4


def rock(d, pts, tone, light, dark, seams=(), seed=0):
    """一块岩体：主面 + 受光面 + 阴影面 + 层理缝。"""
    d.polygon(pts, fill=_a(tone, 255))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    # 受光面：朝左上的一块
    lit = [(x, y) for x, y in pts if x < cx and y < cy + (max(ys) - min(ys)) * 0.15]
    if len(lit) >= 3:
        lx = sum(p[0] for p in lit) / len(lit)
        ly = sum(p[1] for p in lit) / len(lit)
        d.polygon([(lx, ly), (cx - 20, cy), (cx - 40, cy + 90), (lx - 26, ly + 60)], fill=_a(light, 235))
    # 阴影面：右下
    d.polygon([(cx + 18, cy - 20), (max(xs), max(ys) - 10), (max(xs) - 30, max(ys)),
               (cx + 20, cy + 96)], fill=_a(dark, 210))
    for i, (y0, y1, tilt) in enumerate(seams):
        d.line([(min(xs) + 8, y0 + tilt), (max(xs) - 8, y1 + tilt)], fill=_a(dark, 180), width=4)
    # 碎面：几道短斜线破平涂
    for i in range(7):
        px = min(xs) + (max(xs) - min(xs)) * ((i * 3 + seed) % 7) / 7
        py = min(ys) + (max(ys) - min(ys)) * ((i * 5 + seed) % 6) / 6
        d.line([(px, py), (px + 34, py + 22)], fill=_a(dark, 120), width=3)


def foam(d, x0, x1, y, n, col=(244, 242, 232), seed=1, rise=0):
    """浪脚泡沫：几层半弧 + 点上碎沫。"""
    import random
    r = random.Random(seed)
    for k in range(n):
        cx = _linspace(x0, x1, n)[k] + r.randint(-10, 10)
        w = r.randint(26, 58)
        h = r.randint(10, 20)
        yy = y + r.randint(-6, 6) - rise
        d.arc([cx - w, yy - h, cx + w, yy + h], 200, 340, fill=_a(col, 190), width=5)
        for j in range(3):
            dx = int(cx - 20 + j * 13 + r.randint(-4, 4))
            dy = int(yy - 2 + r.randint(-4, 4))
            d.ellipse([dx - 4, dy - 3, dx + 4, dy + 3], fill=_a(col, 150))


def ripple(d, y0, y1, n, col, seed=2):
    import random
    r = random.Random(seed)
    for k in range(n):
        yy = y0 + (y1 - y0) * k / max(1, n - 1)
        x0 = r.randint(-40, 60)
        x1 = W - r.randint(-40, 60)
        d.line([(x0, yy + r.randint(-4, 4)), (x1, yy + r.randint(-6, 6))], fill=_a(col, 70), width=r.randint(2, 4))


def leafclump(d, cx, cy, s, tone, seed=0, rot=0, n=5):
    """一簇叶：几片压扁的椭圆叠成，边缘再加一小撮，破「点」感。"""
    import random
    r = random.Random(seed)
    for k in range(n):
        ang = rot + k * (math.tau / n)
        px = cx + math.cos(ang) * s * 0.55
        py = cy + math.sin(ang) * s * 0.42
        w = s * r.uniform(0.42, 0.62)
        h = s * r.uniform(0.20, 0.30)
        d.ellipse([px - w, py - h, px + w, py + h], fill=_a(tone, r.randint(215, 250)))
    d.ellipse([cx - s * 0.30, cy - s * 0.16, cx + s * 0.30, cy + s * 0.16],
              fill=_a([int(c * 0.88) for c in tone], 245))


def horse(d, x, y, h, tone=(70, 58, 46), face=1, gallop=False):
    """侧身马剪影。h＝肩高（地到鬐甲），身体长半幅 0.48h、半高 0.23h。"""
    k = face
    dk = tuple(int(c * 0.84) for c in tone[:3]) + (255,)
    by = y - h * 0.56
    # 躯干
    d.ellipse([x - h * 0.48, by - h * 0.23, x + h * 0.48, by + h * 0.23], fill=_a(tone, 255))
    # 颈：自胸前斜上至枕
    d.polygon([(x + k * h * 0.30, by - h * 0.12), (x + k * h * 0.44, by - h * 0.02),
               (x + k * h * 0.74, by - h * 0.34), (x + k * h * 0.62, by - h * 0.42),
               (x + k * h * 0.40, by - h * 0.10)], fill=_a(tone, 255))
    # 头：枕到口鼻，微垂
    hx, hy = x + k * h * 0.70, by - h * 0.38
    d.polygon([(hx - k * h * 0.04, hy - h * 0.02), (hx + k * h * 0.16, hy + h * 0.06),
               (hx + k * h * 0.14, hy + h * 0.12), (hx - k * h * 0.02, hy + h * 0.05)],
              fill=_a(tone, 255))
    # 耳
    d.polygon([(hx + k * h * 0.00, hy - h * 0.02), (hx + k * h * 0.04, hy - h * 0.10),
               (hx + k * h * 0.06, hy + h * 0.00)], fill=_a(tone, 255))
    # 鬃：一道粗线顺颈
    d.line([(x + k * h * 0.62, by - h * 0.40), (x + k * h * 0.42, by - h * 0.08)],
           fill=_a(dk, 235), width=max(3, int(h * 0.028)))
    # 四腿
    for (bx, lean, thick) in [(-0.34, -0.12, 0.055), (-0.22, 0.05, 0.048),
                              (0.18, -0.05, 0.050), (0.32, 0.11, 0.056)]:
        lx = x + k * h * bx
        ty = by + h * 0.14
        fx = lx + k * h * lean
        w = h * thick
        d.polygon([(lx - w, ty), (lx + w, ty), (fx + w * 0.55, y - h * 0.03), (fx - w * 0.55, y - h * 0.03)],
                  fill=_a(tone, 255))
        d.rectangle([fx - w * 0.85, y - h * 0.045, fx + w * 0.85, y], fill=_a(dk, 245))
    # 尾：自臀后垂
    for j in range(2):
        d.line([(x - k * h * 0.46, by - h * 0.16), (x - k * h * (0.58 + j * 0.05), by + h * 0.12),
                (x - k * h * (0.62 + j * 0.06), by + h * 0.36)],
               fill=_a(dk, 235 - j * 40), width=max(2, int(h * 0.030)))


def rider(d, x, y, h, tone=(64, 54, 44), face=1, bow=False, hat=False, gallop=False):
    """骑者：马 + 侧坐人形（前倾、披风、帽）。"""
    horse(d, x, y, h, tone=tone, face=face, gallop=gallop)
    k = face
    dk = tuple(int(c * 0.86) for c in tone[:3]) + (255,)
    by = y - h * 0.56
    seat = by - h * 0.20
    d.polygon([(x - k * h * 0.02, seat), (x + k * h * 0.12, seat + h * 0.04),
               (x + k * h * 0.10, by + h * 0.12), (x - k * h * 0.02, by + h * 0.08)],
              fill=_a(dk, 240))
    d.polygon([(x - k * h * 0.01, seat - h * 0.30), (x + k * h * 0.11, seat - h * 0.30),
               (x + k * h * 0.09, seat), (x - k * h * 0.04, seat + h * 0.02)], fill=_a(tone, 255))
    hxx, hyy = x + k * h * 0.06, seat - h * 0.36
    d.ellipse([hxx - h * 0.038, hyy - h * 0.038, hxx + h * 0.038, hyy + h * 0.038], fill=_a(tone, 255))
    if hat:
        d.polygon([(hxx - k * h * 0.075, hyy - h * 0.03), (hxx + k * h * 0.085, hyy - h * 0.03),
                   (hxx + k * h * 0.01, hyy - h * 0.115)], fill=_a(dk, 250))
    d.line([(x + k * h * 0.04, seat - h * 0.24), (x + k * h * 0.16, seat - h * 0.16)],
           fill=_a(tone, 250), width=max(2, int(h * 0.028)))
    if bow:
        bx, byy = x + k * h * 0.22, seat - h * 0.20
        d.arc([bx - h * 0.22, byy - h * 0.26, bx + h * 0.22, byy + h * 0.26], 112, 248,
              fill=_a((112, 90, 66), 250), width=max(3, int(h * 0.028)))
        d.line([(bx - h * 0.06, byy - h * 0.25), (bx - h * 0.06, byy + h * 0.25)],
               fill=_a((206, 194, 170), 210), width=2)


def camel(d, x, y, h, tone=(120, 104, 78)):
    d.ellipse([x - h * 0.30, y - h * 0.50, x + h * 0.30, y - h * 0.36], fill=_a(tone, 240))
    for dx in (-0.12, 0.12):
        d.ellipse([x + h * dx - h * 0.13, y - h * 0.66, x + h * dx + h * 0.13, y - h * 0.46],
                  fill=_a(tone, 240))
    d.polygon([(x + h * 0.26, y - h * 0.46), (x + h * 0.34, y - h * 0.66),
               (x + h * 0.40, y - h * 0.64), (x + h * 0.34, y - h * 0.42)], fill=_a(tone, 240))
    for dx in (-0.22, -0.10, 0.10, 0.22):
        d.line([(x + h * dx, y - h * 0.38), (x + h * dx, y)], fill=_a(tone, 235), width=max(2, int(h * 0.05)))
    d.line([(x - h * 0.30, y - h * 0.50), (x - h * 0.34, y - h * 0.34)], fill=_a(tone, 235), width=3)


def tent(d, cx, base, w, tone=(122, 106, 82), rib=(96, 82, 62)):
    h = w * 0.62
    d.polygon([(cx - w * 0.5, base), (cx - w * 0.18, base - h * 0.88), (cx + w * 0.18, base - h * 0.88),
               (cx + w * 0.5, base)], fill=_a(tone, 250))
    d.polygon([(cx - w * 0.14, base), (cx - w * 0.10, base - h * 0.86), (cx + w * 0.10, base - h * 0.86),
               (cx + w * 0.14, base)], fill=_a([int(c * 1.12) if c < 230 else 255 for c in tone], 220))
    # 顶杆与肋
    d.line([(cx, base - h * 0.88), (cx, base - h * 1.14)], fill=_a(rib, 240), width=3)
    for k in (-0.30, -0.16, 0.16, 0.30):
        d.line([(cx + w * k, base), (cx + w * k * 0.36, base - h * 0.86)], fill=_a(rib, 170), width=2)
    # 三根压绳
    for k in (-0.34, 0.0, 0.34):
        d.line([(cx + w * k, base), (cx + w * (k * 1.2), base - h * 0.10)], fill=_a(rib, 120), width=2)
    # 小旗
    d.polygon([(cx, base - h * 1.14), (cx + w * 0.22, base - h * 1.10),
               (cx, base - h * 1.04)], fill=_a((150, 78, 62), 230))


def torch(d, cx, cy, r=8):
    sp.glow(d, cx, cy, r, layers=5, color=(255, 176, 92), a0=14)
    d.ellipse([cx - r, cy - r * 1.3, cx + r, cy + r], fill=(250, 196, 110, 235))


def stair(d, x0, x1, ytop, ybot, n, tone, ink):
    for k in range(n):
        y = ytop + (ybot - ytop) * k / n
        d.rectangle([x0 + k * 3, y, x1 - k * 3, y + (ybot - ytop) / n + 1], fill=_a(tone, 250))
        d.line([(x0 + k * 3, y + (ybot - ytop) / n), (x1 - k * 3, y + (ybot - ytop) / n)],
               fill=_a(ink, 150), width=2)


def brick(d, x0, x1, y0, y1, row, tone, ink):
    h = (y1 - y0) / row
    for k in range(row):
        y = y0 + k * h
        d.line([(x0, y), (x1, y)], fill=_a(ink, 110), width=2)
        off = 0 if k % 2 == 0 else 26
        x = x0 + off
        while x < x1:
            d.line([(x, y), (x, y + h)], fill=_a(ink, 90), width=2)
            x += 52


def wall_crenel(d, x0, x1, ybase, h, tone, ink):
    d.rectangle([x0, ybase - h, x1, ybase], fill=_a(tone, 252))
    n = max(3, int((x1 - x0) / 46))
    for k in range(n):
        bx = x0 + (x1 - x0) * k / n
        d.rectangle([bx, ybase - h - 16, bx + (x1 - x0) / n * 0.55, ybase - h], fill=_a(tone, 252))


def sailsmall(d, bx, by, s, hull=(150, 132, 108), sail=(228, 220, 200), mast=(120, 104, 82)):
    """远处小船：一弧船身、一桅一帆，帆带横肋。"""
    d.arc([bx - s, by - s * 0.34, bx + s, by + s * 0.34], 12, 168, fill=_a(hull, 245), width=max(3, int(s * 0.10)))
    d.line([(bx, by - s * 0.28), (bx, by - s * 1.16)], fill=_a(mast, 235), width=max(2, int(s * 0.05)))
    d.polygon([(bx + 3, by - s * 1.12), (bx + s * 0.62, by - s * 0.10), (bx + 3, by - s * 0.16)],
              fill=_a(sail, 230))
    for k in range(3):
        d.line([(bx + 6, by - s * (0.88 - k * 0.24)), (bx + s * (0.50 - k * 0.14), by - s * (0.30 - k * 0.08))],
               fill=_a(hull, 90), width=2)
    d.polygon([(bx - s * 0.98, by + s * 0.06), (bx + s * 0.98, by + s * 0.02),
               (bx + s * 0.8, by + s * 0.22), (bx - s * 0.8, by + s * 0.24)], fill=_a(hull, 60))


# ---------- 061 ----------
def s61(path):
    """念奴娇·赤壁怀古：赤崖临江、乱石、惊涛、扁舟酹月。"""
    import random
    r = random.Random(9)
    img, d = sp.canvas((230, 222, 202))
    _grad(d, (238, 228, 206), (198, 192, 178))
    # 云气两带
    for k in range(5):
        d.ellipse([80 + k * 210, 636 + (k % 3) * 16, 400 + k * 210, 690 + (k % 3) * 16],
                  fill=(240, 232, 210, 40))
    # 远山
    d.polygon([(0, 728), (270, 686), (560, 728), (880, 680), (W, 716), (W, 790), (0, 806)],
              fill=(192, 192, 174, 232))
    d.polygon([(0, 776), (320, 742), (700, 780), (W, 740), (W, 820), (0, 836)],
              fill=(182, 184, 168, 234))
    # 江
    d.polygon([(0, 800), (W, 780), (W, H), (0, H)], fill=(174, 188, 188, 248))
    for k in range(44):
        y = 820 + k * 22
        d.line([(0, y), (W, y - 10)], fill=(202, 212, 210, 50), width=2)
    for k in range(20):
        y = 1440 + k * 18
        d.line([(120 + (k % 3) * 40, y), (W - 60 - (k % 4) * 50, y - 6)],
               fill=(214, 224, 220, 60), width=3)
    # 水波：近崖处短笔横擦
    for k in range(46):
        y = 880 + k * 10
        x0 = 60 + r.randint(0, 420)
        d.line([(x0, y), (x0 + r.randint(30, 90), y - 4)], fill=(226, 232, 228, r.randint(60, 120)), width=3)
    # 赤壁：一整块崖体，三面
    d.polygon([(0, 560), (120, 548), (250, 596), (322, 700), (338, 900), (376, 1080),
               (440, 1240), (470, 1400), (0, 1400)], fill=(168, 96, 74, 252))
    d.polygon([(0, 560), (120, 548), (250, 596), (300, 700), (250, 900), (170, 1060), (0, 1050)],
              fill=(196, 128, 96, 250))
    d.polygon([(250, 596), (322, 700), (338, 900), (376, 1080), (440, 1240), (470, 1400),
               (330, 1400), (316, 1100), (300, 860)], fill=(130, 72, 54, 250))
    # 崖顶脊线
    d.line([(0, 560), (120, 548), (250, 596), (322, 700)], fill=(212, 154, 120, 230), width=5)
    # 裂隙：只落在崖体内，短而随势
    for k in range(12):
        x0 = 16 + k * 32 + r.randint(-6, 6)
        y0 = 600 + (k % 5) * 30
        if x0 > 300:
            continue
        pts = [(x0, y0)]
        for j in range(1, 5):
            nx = x0 + j * 5 + r.randint(-7, 7)
            ny = y0 + j * 76
            pts.append((nx, ny))
        d.line(pts, fill=(120, 66, 50, 110), width=r.randint(2, 4), joint="curve")
    # 崖面横层：两三道暗痕
    for y0 in (742, 918, 1104):
        d.line([(0, y0), (240, y0 + 18)], fill=(148, 86, 66, 70), width=8)
    # 乱石：崖脚小石骨，矮
    for gx, gh, gw, sl in [(510, 34, 22, -0.34), (548, 26, 18, 0.30), (586, 40, 24, -0.18)]:
        tip = (gx + gh * sl, 1316 - gh)
        d.polygon([(gx - gw, 1316), (gx - gw * 0.3, 1316 - gh * 0.52), tip,
                   (gx + gw * 0.7, 1316 - gh * 0.34), (gx + gw, 1316)], fill=(146, 134, 114, 250))
        d.polygon([tip, (gx + gw * 0.7, 1316 - gh * 0.34), (gx + gw, 1316), (gx + gw * 0.2, 1316)],
                  fill=(120, 108, 92, 246))
        d.line([(gx - gw * 1.7, 1318), (gx + gw * 1.7, 1318)], fill=(226, 232, 228, 120), width=3)
    # 惊涛：崖脚一线白沫与溅点
    for k in range(70):
        x = 20 + r.randint(0, 460)
        y = 1330 - r.randint(0, 40)
        d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(246, 244, 236, r.randint(120, 210)))
    for k in range(9):
        x = 60 + k * 38
        d.line([(x, 1340), (x - 6, 1298 - r.randint(0, 14))], fill=(244, 242, 232, 150), width=3)
    # 远帆两点
    sailsmall(d, 1010, 908, 52)
    sailsmall(d, 1176, 872, 34, hull=(162, 144, 120), sail=(234, 228, 210))
    # 扁舟：一人举杯酹月
    bx, byy = 700, 1180
    d.polygon([(bx - 62, byy), (bx + 62, byy), (bx + 46, byy + 26), (bx - 48, byy + 26)],
              fill=(120, 104, 82, 250))
    d.line([(bx - 60, byy), (bx + 60, byy)], fill=(92, 80, 62, 240), width=4)
    d.line([(bx + 20, byy - 6), (bx + 24, byy - 120)], fill=(110, 96, 74, 230), width=3)
    shv.figure(d, bx - 8, byy + 2, 96, tone=(56, 50, 42))
    # 举杯的手
    d.line([(bx + 2, byy - 58), (bx + 22, byy - 76)], fill=(56, 50, 42, 230), width=4)
    d.ellipse([bx + 18, byy - 84, bx + 30, byy - 72], fill=(206, 194, 172, 240))
    # 江月：水面一轮
    sp.glow(d, 900, 1176, 26, layers=3, color=(246, 232, 196), a0=5)
    d.ellipse([884, 1160, 916, 1192], fill=(246, 236, 208, 70))
    sp.caption(d, "念奴娇 · 赤壁怀古", "〔宋〕苏轼",
               ["大江东去，浪淘尽，千古风流人物。", "乱石穿空，惊涛拍岸，卷起千堆雪。",
                "人生如梦，一尊还酹江月。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="大江东去 浪淘尽")
    sp.save(img, path)


# ============ 矢量人马：骨架式笔法（horse_vec / rider_vec） ============
def _quad(p0, p1, p2, n=10):
    out = []
    for i in range(n + 1):
        t = i / n
        out.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                    (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
    return out


def _band(pts, w0, w1):
    """沿折线生成带锥度的封闭多边形（左右各取法向偏移）。"""
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        if i == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == n - 1:
            dx, dy = x - pts[-2][0], y - pts[-2][1]
        else:
            dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = w0 + (w1 - w0) * i / max(1, n - 1)
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]


def _limb(d, joints, w_top, w_bot, tone, joint_r=0.0):
    """三节腿：joints 自根到蹄（y 向上坐标已转屏幕），带关节圆。"""
    pts = []
    for k in range(len(joints) - 1):
        pts += _quad(joints[k], ((joints[k][0] + joints[k + 1][0]) / 2,
                                 (joints[k][1] + joints[k + 1][1]) / 2 - 0.02 * abs(joints[k][1] - joints[k + 1][1])),
                     joints[k + 1], n=max(4, int(_dist(joints[k], joints[k + 1]) / 3)))
    d.polygon(_band(pts, w_top, w_bot), fill=_a(tone, 255))
    if joint_r:
        for j in joints[1:-1]:
            d.ellipse([j[0] - joint_r, j[1] - joint_r, j[0] + joint_r, j[1] + joint_r], fill=_a(tone, 255))


def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _spine(k, x, y, h):
    """以肩高 h 定骨架，返回 (sx, sy) -> 屏坐标函数，x 为肩部地面点。"""
    def P(u, v):
        return (x + k * u * h, y - v * h)
    return P


def _eb(cx, cy, rx, ry):
    return [cx - rx, cy - ry, cx + rx, cy + ry]


def horse_vec(d, x, y, h, tone=(72, 62, 50), face=1, gallop=False, tack=True):
    """矢量马：骨架＋锥度肢体＋鬃尾分缕。h 为肩高（地至鬐甲）。"""
    k = face
    P = _spine(k, x, y, h)
    dk = tuple(int(c * 0.78) for c in tone[:3]) + (255,)
    lt = tuple(min(255, int(c * 1.22)) for c in tone[:3]) + (255,)
    # 尾：三缕，自臀后垂扬
    for j, (al, dx) in enumerate([(215, 0.0), (165, 0.03), (115, 0.06)]):
        p0 = P(-0.40, 0.80)
        p1 = P(-0.56 - dx, 0.62)
        p2 = P(-0.62 - dx * 1.4, 0.24 - j * 0.06)
        pts = _quad(p0, p1, p2, 12)
        d.polygon(_band(pts, h * 0.030, h * 0.010), fill=_a(dk if j == 0 else tone, al))
    # 后腿：髋—膝—飞节—球节—蹄
    for (hx, lean, w0) in [(-0.30, -0.20, 0.095), (-0.22, 0.08, 0.085)]:
        if gallop:
            hx, lean = hx - 0.05, lean - 0.16
        _limb(d, [P(hx, 0.74), P(hx + 0.10, 0.52), P(hx - 0.01 + lean * 0.35, 0.24),
                  P(hx + lean * 0.75, 0.07), P(hx + lean, 0.0)],
              h * w0, h * 0.030, tone, joint_r=h * 0.022)
        d.polygon([P(hx + lean - 0.024, 0.030), P(hx + lean + 0.026, 0.030),
                   P(hx + lean + 0.028, 0.0), P(hx + lean - 0.026, 0.0)], fill=_a(dk, 246))
    # 躯干：桶（略斜），胸、臀各一团与之接住
    cx, cy = P(0.0, 0.62)
    d.ellipse(_eb(cx, cy, 0.45 * h, 0.225 * h), fill=_a(tone, 255))
    d.ellipse(_eb(P(0.36, 0.64)[0], P(0, 0.64)[1], 0.15 * h, 0.17 * h), fill=_a(tone, 255))
    d.ellipse(_eb(P(-0.36, 0.64)[0], P(0, 0.64)[1], 0.17 * h, 0.18 * h), fill=_a(tone, 255))
    # 前腿：肩—肘—腕—球节—蹄
    for (sx0, lean, w0) in [(0.30, 0.10, 0.090), (0.24, -0.05, 0.080)]:
        if gallop:
            sx0, lean = sx0 + 0.04, lean + 0.18
        _limb(d, [P(sx0, 0.66), P(sx0 - 0.01, 0.42), P(sx0 + lean * 0.3, 0.20),
                  P(sx0 + lean * 0.8, 0.06), P(sx0 + lean, 0.0)],
              h * w0, h * 0.028, tone, joint_r=h * 0.020)
        d.polygon([P(sx0 + lean - 0.022, 0.028), P(sx0 + lean + 0.024, 0.028),
                   P(sx0 + lean + 0.026, 0.0), P(sx0 + lean - 0.024, 0.0)], fill=_a(dk, 246))
    # 颈：厚颈带自胸前斜上至枕
    neck = [P(0.27, 0.80), P(0.36, 0.93), P(0.48, 1.07), P(0.585, 1.185)]
    d.polygon(_band(neck, h * 0.128, h * 0.070), fill=_a(tone, 255))
    # 颈下缘一道暗：喉线
    d.line([P(0.34, 0.80), P(0.48, 0.96), P(0.60, 1.08)], fill=_a(dk, 90), width=max(2, int(h * 0.012)))
    d.line([P(0.32, 0.96), P(0.54, 1.16)], fill=_a(lt, 70), width=max(2, int(h * 0.012)))
    # 头：枕—额—鼻梁—鼻端—颌—颊
    head = [P(0.575, 1.196), P(0.660, 1.176), P(0.775, 1.104), P(0.842, 1.056),
            P(0.842, 1.014), P(0.800, 0.998), P(0.716, 1.028), P(0.628, 1.074),
            P(0.578, 1.126)]
    d.polygon(head, fill=_a(tone, 255))
    # 耳：自头顶起
    d.polygon([P(0.590, 1.196), P(0.600, 1.300), P(0.638, 1.180)], fill=_a(tone, 255))
    # 眼一点
    d.ellipse(_eb(P(0.665, 1.120)[0], P(0, 1.120)[1], h * 0.010, h * 0.010), fill=_a(lt, 205))
    # 鬃：三缕自耳根垂向鬐甲
    for j in range(3):
        pts = _quad(P(0.60 - j * 0.03, 1.15 - j * 0.02), P(0.44 - j * 0.02, 1.08 - j * 0.03),
                    P(0.26 + j * 0.01, 0.84 - j * 0.02), 10)
        d.line([(q[0], q[1]) for q in pts], fill=_a(dk, 200 - j * 45), width=max(2, int(h * 0.022)))
    if tack:
        d.polygon([P(-0.08, 0.92), P(0.16, 0.92), P(0.15, 0.84), P(-0.07, 0.84)], fill=_a(dk, 240))
        d.line([P(0.06, 0.84), P(0.02, 0.50)], fill=_a(dk, 185), width=max(2, int(h * 0.014)))


def rider_vec(d, x, y, h, tone=(64, 54, 44), face=1, bow=False, hat=True, gallop=False, cloak=False):
    """矢量骑者：马＋侧坐人（前倾、屈膝、执辔）。"""
    horse_vec(d, x, y, h, tone=tone, face=face, gallop=gallop)
    k = face
    P = _spine(k, x, y, h)
    dk = tuple(int(c * 0.84) for c in tone[:3]) + (255,)
    # 屈膝：大腿贴腹，胫垂
    d.polygon([P(0.00, 0.98), P(0.12, 0.96), P(0.15, 0.84), P(0.09, 0.80)], fill=_a(tone, 255))
    _limb(d, [P(0.115, 0.86), P(0.085, 0.74), P(0.075, 0.60)], h * 0.045, h * 0.024, tone)
    d.polygon([P(0.078, 0.60), P(0.115, 0.60), P(0.125, 0.565), P(0.070, 0.565)], fill=_a(dk, 250))
    # 躯干前倾
    d.polygon([P(-0.02, 0.94), P(0.13, 0.94), P(0.175, 1.22), P(0.045, 1.24)], fill=_a(tone, 255))
    # 披风（可选）：一片自肩后扬
    if cloak:
        d.polygon([P(0.02, 1.24), P(0.12, 1.23), P(-0.02, 0.86), P(-0.16, 0.82)],
                  fill=_a(dk, 175))
    # 头与巾帽
    hx, hy = P(0.115, 1.30)
    r = h * 0.050
    d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=_a(tone, 255))
    if hat:
        d.polygon([P(0.045, 1.295), P(0.195, 1.295), P(0.118, 1.385)], fill=_a(dk, 250))
        d.line([P(0.045, 1.295), P(0.195, 1.295)], fill=_a(dk, 250), width=max(2, int(h * 0.016)))
    # 臂与辔
    d.line([P(0.10, 1.22), P(0.175, 1.14), P(0.23, 1.06)], fill=_a(tone, 250), width=max(2, int(h * 0.026)))
    d.line([P(0.23, 1.06), P(0.40, 1.10)], fill=_a((120, 104, 84), 190), width=max(1, int(h * 0.010)))
    if bow:
        bx, byy = P(0.26, 1.14)
        rr = h * 0.20
        d.arc([bx - rr, byy - rr * 1.15, bx + rr, byy + rr * 1.15], 100, 240,
              fill=_a((112, 90, 66), 250), width=max(2, int(h * 0.024)))
        d.line([(bx - h * 0.02, byy - rr * 1.08), (bx - h * 0.02, byy + rr * 1.08)],
               fill=_a((214, 202, 178), 200), width=2)


def _stroke(d, p0, p1, p2, w0, w1, tone, n=14, cap=True):
    pts = _quad(p0, p1, p2, n)
    d.polygon(_band(pts, w0, w1), fill=_a(tone, 255))
    if cap:
        dense = pts[:3] + pts[-3:]
        for q in (pts[0], pts[-1]):
            r = w0 if q is pts[0] else w1
            d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=_a(tone, 255))


def horse_brush(d, x, y, h, tone=(72, 62, 50), face=1, gallop=False, tack=True):
    """简笔马：以数笔写出，锥度收锋。h 为肩高。"""
    k = face
    P = _spine(k, x, y, h)
    dk = tuple(int(c * 0.76) for c in tone[:3]) + (255,)
    # 背与腹两笔合成躯干
    back = _quad(P(0.30, 0.74), P(-0.02, 0.90), P(-0.38, 0.74), 16)
    belly = _quad(P(0.28, 0.58), P(0.00, 0.44), P(-0.36, 0.58), 16)
    outline = _band(back, h * 0.02, h * 0.02)  # 占位，实际用整块
    poly = [(q[0], q[1]) for q in back] + [(q[0], q[1]) for q in belly[::-1]]
    d.polygon(poly, fill=_a(tone, 255))
    # 胸一笔
    _stroke(d, P(0.30, 0.74), P(0.38, 0.66), P(0.28, 0.56), h * 0.10, h * 0.06, tone)
    # 臀一笔
    _stroke(d, P(-0.38, 0.74), P(-0.50, 0.66), P(-0.36, 0.56), h * 0.11, h * 0.07, tone)
    # 尾两笔
    _stroke(d, P(-0.44, 0.78), P(-0.58, 0.60), P(-0.60, 0.26), h * 0.035, h * 0.006, dk, cap=False)
    _stroke(d, P(-0.46, 0.76), P(-0.62, 0.56), P(-0.66, 0.34), h * 0.022, h * 0.004, tone, cap=False)
    # 四腿：折笔
    for (jx, lean, w) in [(-0.30, -0.18, 0.062), (-0.24, 0.04, 0.056),
                          (0.24, -0.04, 0.058), (0.30, 0.10, 0.064)]:
        if gallop:
            jx += -0.03 if jx < 0 else 0.03
            lean += -0.14 if jx < 0 else 0.16
        top = (jx, 0.62)
        knee = (jx + (0.06 if jx < 0 else -0.01), 0.34)
        foot = (jx + lean, 0.0)
        _stroke(d, P(*top), P(jx + (0.02 if jx < 0 else 0.0), 0.18), P(*foot),
                h * w, h * 0.028, tone, cap=False)
        d.ellipse(_eb(P(*foot)[0], P(0, 0)[1] - h * 0.02, h * 0.030, h * 0.020), fill=_a(dk, 240))
    # 颈一笔（自鬐甲至枕，略 S）
    _stroke(d, P(0.26, 0.84), P(0.42, 1.03), P(0.575, 1.19), h * 0.104, h * 0.052, tone)
    # 头一笔（枕至鼻端）＋下颌
    _stroke(d, P(0.575, 1.19), P(0.685, 1.125), P(0.80, 1.055), h * 0.048, h * 0.020, tone, cap=False)
    _stroke(d, P(0.598, 1.105), P(0.705, 1.058), P(0.785, 1.038), h * 0.016, h * 0.006, dk, cap=False)
    # 耳
    _stroke(d, P(0.588, 1.19), P(0.60, 1.26), P(0.625, 1.19), h * 0.014, h * 0.004, tone, n=6)
    # 鬃三缕
    for j in range(3):
        _stroke(d, P(0.58 - j * 0.03, 1.18 - j * 0.02), P(0.44 - j * 0.03, 1.06 - j * 0.03),
                P(0.28 + j * 0.01, 0.86 - j * 0.03), h * 0.016, h * 0.005,
                dk if j == 0 else tone, n=10, cap=False)
    if tack:
        _stroke(d, P(-0.06, 0.90), P(0.06, 0.905), P(0.16, 0.88), h * 0.030, h * 0.020, dk, n=8)


def rider_brush(d, x, y, h, tone=(64, 54, 44), face=1, bow=False, hat=True, gallop=False, cloak=False):
    """简笔骑者：马一笔笔立形，人亦以数笔。"""
    horse_brush(d, x, y, h, tone=tone, face=face, gallop=gallop)
    k = face
    P = _spine(k, x, y, h)
    dk = tuple(int(c * 0.82) for c in tone[:3]) + (255,)
    # 躯干：坐骨至肩，前倾
    _stroke(d, P(0.02, 0.90), P(0.09, 1.07), P(0.13, 1.24), h * 0.052, h * 0.038, tone)
    # 大腿贴腹、胫垂
    _stroke(d, P(0.05, 0.90), P(0.13, 0.90), P(0.15, 0.82), h * 0.040, h * 0.026, tone)
    _stroke(d, P(0.13, 0.84), P(0.10, 0.72), P(0.09, 0.60), h * 0.026, h * 0.018, tone)
    # 靴
    _stroke(d, P(0.075, 0.60), P(0.10, 0.585), P(0.125, 0.575), h * 0.018, h * 0.010, dk, n=6)
    # 臂与手（执辔）
    _stroke(d, P(0.115, 1.21), P(0.16, 1.10), P(0.225, 1.045), h * 0.028, h * 0.016, tone)
    _stroke(d, P(0.225, 1.045), P(0.33, 1.07), P(0.44, 1.10), h * 0.010, h * 0.004,
            (122, 106, 86), n=10, cap=False)
    # 头
    c = P(0.115, 1.285)
    d.ellipse(_eb(c[0], c[1], h * 0.042, h * 0.042), fill=_a(tone, 255))
    if hat:
        _stroke(d, P(0.045, 1.30), P(0.115, 1.40), P(0.19, 1.295), h * 0.016, h * 0.016, dk, n=8)
        _stroke(d, P(0.035, 1.298), P(0.115, 1.288), P(0.20, 1.298), h * 0.010, h * 0.010, dk, n=8)
    if cloak:
        _stroke(d, P(0.05, 1.22), P(-0.06, 1.02), P(-0.16, 0.84), h * 0.030, h * 0.012, dk, cap=False)


# ---------- 062 ----------
def s62(path):
    """江城子·密州出猎：平冈千骑、左牵黄右擎苍、挽弓西北望。"""
    img, d = sp.canvas((236, 226, 204))
    _grad(d, (242, 230, 206), (208, 196, 174))
    # 平冈三重
    d.polygon([(0, 906), (330, 862), (700, 898), (W, 856), (W, 1000), (0, 1032)],
              fill=(202, 196, 168, 246))
    d.polygon([(0, 986), (380, 940), (760, 978), (W, 934), (W, 1112), (0, 1140)],
              fill=(191, 184, 154, 250))
    d.polygon([(0, 1116), (400, 1070), (W, 1100), (W, H), (0, H)], fill=(180, 171, 141, 255))
    for band in (906, 986, 1116):
        d.line([(0, band), (330, band - 42), (700, band - 6), (W, band - 48)],
               fill=(212, 206, 178, 120), width=3)
    # 尘带
    for k in range(10):
        d.ellipse([460 + k * 86, 1024 + (k % 3) * 6, 640 + k * 86, 1064 + (k % 3) * 6],
                  fill=(210, 200, 176, 55))
    # 千骑：冈脊上一排小骑影，越远越小
    for k in range(9):
        x = 476 + k * 94 + (k % 2) * 12
        y = 1056 + (k % 3) * 4
        rider_brush(d, x, y, 74 - (k % 3) * 7, tone=(112, 100, 84), face=1, hat=True,
                    gallop=(k % 3 == 1))
    for k in range(4):
        x = 560 + k * 132
        rider_brush(d, x, y - 58, 52, tone=(138, 126, 108), face=1, hat=True, gallop=(k % 2 == 0))
    # 旗与矛：十几根细杆立起
    for k in range(9):
        x = 480 + k * 82
        d.line([(x, 1004), (x - 2, 918 - (k % 3) * 10)], fill=(120, 106, 84, 200), width=3)
        if k % 3 == 1:
            d.polygon([(x, 926), (x + 22, 934), (x, 950)], fill=(152, 82, 66, 190))
    # 前景：太守立于坡上，挽弓
    px, py, ph = 320, 1306, 268
    shv.figure(d, px, py, ph, tone=(60, 52, 42), staff=False, hat=True)
    # 披风：一片斜披
    d.polygon([(px - ph * 0.10, py - ph * 0.82), (px + ph * 0.10, py - ph * 0.82),
               (px - ph * 0.04, py - ph * 0.30), (px - ph * 0.20, py - ph * 0.34)],
              fill=(74, 64, 52, 214))
    # 弓：举在身前，弓弦张满
    bx, byy = px + ph * 0.30, py - ph * 0.86
    d.arc([bx - ph * 0.22, byy - ph * 0.30, bx + ph * 0.22, byy + ph * 0.30], 96, 236,
          fill=(116, 92, 66, 250), width=max(4, int(ph * 0.034)))
    d.line([(bx - ph * 0.055, byy - ph * 0.285), (bx - ph * 0.055, byy + ph * 0.285)],
           fill=(212, 200, 176, 220), width=2)
    # 天狼：西北天上一星，箭指处
    sx, sy = 1058, 556
    for rr, aa in ((20, 16), (12, 26), (6, 40)):
        d.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(250, 232, 190, aa))
    d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(252, 242, 212, 245))
    for k in range(4):
        a = -1.9 + k * 0.36
        d.line([(sx + math.cos(a) * 8, sy + math.sin(a) * 8),
                (sx + math.cos(a) * 24, sy + math.sin(a) * 24)], fill=(248, 228, 184, 120), width=2)
    # 箭：搭在弦上，短短一截，指向西北
    a0 = math.atan2(sy - byy, sx - bx)
    ln = ph * 0.34
    d.line([(bx - ph * 0.03, byy), (bx + math.cos(a0) * ln, byy + math.sin(a0) * ln)],
           fill=(96, 84, 68, 225), width=3)
    d.polygon([(bx + math.cos(a0) * ln, byy + math.sin(a0) * ln),
               (bx + math.cos(a0) * ln - 14, byy + math.sin(a0) * ln + 12),
               (bx + math.cos(a0) * ln - 2, byy + math.sin(a0) * ln - 12)],
              fill=(96, 84, 68, 225))
    # 左牵黄：一头细犬
    dx, dy, dh = 170, 1318, 62
    d.ellipse([dx - 34, dy - dh * 0.76, dx + 30, dy - dh * 0.34], fill=(182, 144, 90, 250))
    d.polygon([(dx - 34, dy - dh * 0.70), (dx - 54, dy - dh * 0.86), (dx - 52, dy - dh * 0.50)],
              fill=(176, 138, 86, 250))
    d.polygon([(dx + 24, dy - dh * 0.72), (dx + 46, dy - dh * 0.92), (dx + 48, dy - dh * 0.60)],
              fill=(176, 138, 86, 250))
    d.line([(dx - 34, dy - dh * 0.56), (dx - 56, dy - dh * 0.72)], fill=(176, 138, 86, 240), width=4)
    for lx0, lean in [(dx - 22, -5), (dx - 6, 4), (dx + 14, -4), (dx + 28, 5)]:
        d.line([(lx0, dy - dh * 0.36), (lx0 + lean, dy)], fill=(156, 122, 76, 245), width=5)
    d.line([(px - ph * 0.08, py - ph * 0.56), (dx + 36, dy - dh * 0.66)], fill=(142, 120, 92, 170), width=2)
    # 右擎苍：肩上一只鹰
    ex, ey = px + ph * 0.16, py - ph * 0.66
    d.ellipse([ex - 8, ey - 10, ex + 16, ey + 8], fill=(66, 60, 52, 250))
    d.polygon([(ex, ey - 6), (ex - 26, ey - 26), (ex - 20, ey + 2)], fill=(78, 72, 64, 245))
    d.polygon([(ex + 10, ey + 0), (ex + 34, ey + 16), (ex + 10, ey + 12)], fill=(58, 52, 46, 245))
    sp.caption(d, "江城子 · 密州出猎", "〔宋〕苏轼",
               ["老夫聊发少年狂，左牵黄，右擎苍。", "千骑卷平冈。", "会挽雕弓如满月，西北望，射天狼。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="千骑卷平冈")
    sp.save(img, path)


# ---------- 063 ----------
def s63(path):
    """定风波：穿林打叶、竹杖芒鞋、蓑衣、山头斜照。"""
    img, d = sp.canvas((226, 230, 220))
    _grad(d, (232, 232, 218), (198, 204, 190))
    # 远山两重
    d.polygon([(0, 820), (300, 742), (700, 800), (W, 710), (W, 1040), (0, 1060)],
              fill=(172, 180, 162, 238))
    d.polygon([(0, 900), (360, 838), (760, 890), (W, 818), (W, 1080), (0, 1100)],
              fill=(158, 168, 150, 240))
    # 斜照：顺山脊的一层暖光，用细横笔叠出来，不切硬边
    import random
    r = random.Random(5)
    d.polygon([(690, 800), (W, 690), (W, 1052), (660, 1076)], fill=(230, 216, 168, 46))
    for k in range(7):
        y = 828 + k * 30
        x0 = 720 + int(30 * math.sin(k * 0.7))
        d.line([(x0, y), (W - 30, y - 12)], fill=(238, 226, 184, 54), width=7)
    # 雨
    for k in range(130):
        x = r.randint(-40, W)
        y = r.randint(600, 1520)
        ln = r.randint(40, 96)
        d.line([(x, y), (x - 13, y + ln)], fill=(150, 162, 152, r.randint(60, 120)), width=2)
    # 竹：三竿，节点与竹叶
    for k, bx in enumerate([196, 336, 424]):
        shv.bamboo(d, bx, 1396 - k * 20, 470 - k * 26, n=3, tone=(96, 116, 82), seed=k * 7 + 3)
    # 湿路
    d.polygon([(0, 1480), (420, 1330), (760, 1400), (W, 1300), (W, H), (0, H)],
              fill=(180, 176, 154, 255))
    d.polygon([(60, 1520), (420, 1374), (720, 1432), (W, 1350), (W, 1380), (300, 1520)],
              fill=(150, 146, 128, 110))
    # 水洼两处
    for (dx, dy, dw) in [(516, 1444, 110), (872, 1404, 84)]:
        d.ellipse([dx - dw, dy - 9, dx + dw, dy + 13], fill=(198, 206, 198, 170))
        d.arc([dx - dw, dy - 9, dx + dw, dy + 13], 12, 168, fill=(228, 234, 224, 150), width=3)
        d.line([(dx - dw * 0.5, dy + 2), (dx + dw * 0.5, dy + 2)], fill=(230, 236, 226, 120), width=2)
    # 人：竹杖、芒鞋、短蓑
    fx, fy, fh = 690, 1424, 320
    shv.figure(d, fx, fy, fh, tone=(60, 56, 48), staff=True)
    # 蓑：到腰下，草缕垂边
    sy = fy - fh * 0.82
    d.polygon([(fx - fh * 0.095, sy), (fx + fh * 0.095, sy),
               (fx + fh * 0.15, fy - fh * 0.44), (fx - fh * 0.15, fy - fh * 0.44)],
              fill=(154, 144, 108, 220))
    for k in range(11):
        x = fx - fh * 0.145 + k * fh * 0.029
        d.line([(x, fy - fh * 0.44), (x + 2, fy - fh * 0.38)], fill=(128, 118, 86, 150), width=2)
    for k in range(7):
        x = fx - fh * 0.085 + k * fh * 0.028
        d.line([(x, sy + 4), (x - 2 + k, fy - fh * 0.45)], fill=(122, 112, 82, 90), width=2)
    # 斗笠
    hy = fy - fh * 0.86
    d.polygon([(fx - fh * 0.13, hy), (fx + fh * 0.13, hy), (fx, hy - fh * 0.10)],
              fill=(158, 138, 96, 240))
    # 芒鞋
    d.ellipse([fx - 24, fy - 13, fx - 2, fy], fill=(120, 108, 84, 250))
    d.ellipse([fx + 2, fy - 13, fx + 24, fy], fill=(120, 108, 84, 250))
    sp.caption(d, "定风波 · 莫听穿林打叶声", "〔宋〕苏轼",
               ["莫听穿林打叶声，何妨吟啸且徐行。", "竹杖芒鞋轻胜马，谁怕？", "回首向来萧瑟处，归去，也无风雨也无晴。"],
               ink=(40, 38, 32), sub=(88, 86, 76), rule=(146, 104, 52), note="一蓑烟雨任平生")
    sp.save(img, path)


# ---------- 068 ----------
def s68(path):
    """永遇乐·京口北固亭怀古：江山、斜阳草树、寻常巷陌、台上亭。"""
    img, d = sp.canvas((232, 224, 204))
    _grad(d, (238, 228, 206), (206, 199, 184))
    # 斜阳
    d.ellipse([624, 806, 688, 870], fill=(240, 208, 156, 190))
    sp.glow(d, 656, 838, 40, layers=5, color=(248, 216, 162), a0=7)
    # 三重山
    d.polygon([(0, 720), (260, 660), (540, 716), (860, 650), (W, 700), (W, 780), (0, 800)],
              fill=(192, 192, 172, 235))
    d.polygon([(0, 792), (320, 726), (640, 786), (980, 716), (W, 764), (W, 850), (0, 870)],
              fill=(176, 180, 160, 240))
    d.polygon([(0, 866), (360, 820), (700, 872), (W, 812), (W, 930), (0, 950)],
              fill=(160, 166, 146, 242))
    # 长江
    d.polygon([(0, 928), (W, 906), (W, 1120), (0, 1150)], fill=(178, 190, 188, 245))
    ripple(d, 946, 1104, 9, (206, 214, 210), seed=5)
    # 北固山崖与亭（右）
    cliff = [(790, 930), (860, 806), (1010, 768), (1120, 792), (1150, 900), (1140, 1010), (760, 1030)]
    rock(d, cliff, (168, 158, 136), (200, 190, 164), (128, 118, 98),
         seams=[(840, 844, 8), (900, 906, -6)], seed=4)
    # 崖上台基：石阶、栏杆、断柱
    ty, tx0, tx1 = 792, 900, 1112
    d.rectangle([tx0, ty - 26, tx1, ty + 8], fill=(206, 198, 178, 252))
    brick(d, tx0, tx1, ty - 26, ty + 8, 2, (206, 198, 178), (150, 142, 122))
    for k in range(9):
        px = tx0 + 16 + k * 22
        d.line([(px, ty - 30), (px, ty - 58)], fill=(160, 150, 128, 230), width=3)
    d.line([(tx0 + 10, ty - 40), (tx1 - 6, ty - 40)], fill=(160, 150, 128, 230), width=3)
    d.line([(tx0 + 10, ty - 56), (tx1 - 6, ty - 56)], fill=(160, 150, 128, 230), width=3)
    stair(d, tx0 + 4, tx0 + 104, ty + 8, ty + 96, 7, (198, 190, 168), (144, 136, 116))
    shv.pavilion(d, 1004, ty - 40, 132, 96, tone=(140, 132, 116), roof_tone=(84, 78, 68))
    # 崖边矮石一段
    for k in range(3):
        d.rectangle([1132 + k * 16, ty - 34 - k * 6, 1146 + k * 16, ty + 4], fill=(190, 182, 158, 248))
    # 寻常巷陌：左前景矮墙、屋、草树
    d.polygon([(0, 1180), (520, 1146), (W, 1176), (W, H), (0, H)], fill=(190, 180, 150, 255))
    wall_crenel(d, 0, 470, 1216, 54, (176, 168, 144), (134, 126, 104))
    brick(d, 0, 470, 1162, 1216, 2, (176, 168, 144), (134, 126, 104))
    shv.house(d, 250, 1178, 150, 74, tone=(190, 178, 152), roof_tone=(96, 88, 74))
    shv.house(d, 380, 1176, 110, 58, tone=(184, 172, 146), roof_tone=(92, 84, 70))
    # 草树：三株，冠用叶簇
    for (tx, ty0, th) in [(60, 1300, 210), (520, 1290, 180), (742, 1300, 240)]:
        d.line([(tx, ty0), (tx + 6, ty0 - th * 0.55)], fill=(104, 92, 70, 240), width=9)
        for k in range(3):
            leafclump(d, tx + 8 + (k - 1) * 26, ty0 - th * (0.62 + k * 0.10), 44, (120, 128, 92),
                      seed=tx + k, rot=0.4 + k)
    # 地平草
    for k in range(20):
        x = _jitter(k * 66, k, 10)
        d.line([(x, 1246), (x + 4, 1230)], fill=(150, 142, 112, 130), width=2)
    # 燕
    for (bx, by) in [(1210, 880), (1236, 906)]:
        d.arc([bx - 14, by - 8, bx, by + 6], 300, 360, fill=(88, 80, 66, 220), width=3)
        d.arc([bx, by - 8, bx + 14, by + 6], 180, 240, fill=(88, 80, 66, 220), width=3)
    sp.caption(d, "永遇乐 · 京口北固亭怀古", "〔宋〕辛弃疾",
               ["千古江山，英雄无觅，孙仲谋处。", "斜阳草树，寻常巷陌，人道寄奴曾住。",
                "凭谁问：廉颇老矣，尚能饭否？"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="气吞万里如虎")
    sp.save(img, path)


# ---------- 070 ----------
def s70(path):
    """满江红：凭栏处、潇潇雨歇、抬望眼、八千里路云和月。"""
    import random
    r = random.Random(11)
    img, d = sp.canvas((232, 222, 200))
    _grad(d, (238, 226, 202), (206, 194, 168))
    # 云隙：一道平展的亮带
    d.polygon([(0, 620), (W, 596), (W, 676), (0, 700)], fill=(244, 232, 208, 150))
    for k in range(9):
        d.ellipse([120 + k * 130, 560 + (k % 3) * 14, 420 + k * 130, 622 + (k % 3) * 14],
                  fill=(242, 230, 206, 46))
    # 雨：歇而未歇，疏斜
    for k in range(150):
        x = r.randint(-30, W)
        y = r.randint(520, 1300)
        ln = r.randint(46, 110)
        d.line([(x, y), (x - 12, y + ln)], fill=(164, 166, 158, r.randint(38, 92)), width=2)
    # 山三重
    d.polygon([(0, 812), (280, 756), (620, 802), (W, 738), (W, 1000), (0, 1014)],
              fill=(178, 176, 156, 232))
    d.polygon([(0, 872), (340, 826), (700, 866), (W, 812), (W, 1040), (0, 1050)],
              fill=(166, 166, 148, 238))
    d.polygon([(0, 962), (300, 930), (660, 962), (W, 918), (W, 1070), (0, 1078)],
              fill=(154, 156, 140, 240))
    # 江
    d.rectangle([0, 1050, W, 1276], fill=(176, 188, 182, 240))
    for k in range(20):
        y = 1064 + k * 10
        d.line([(r.randint(0, 90), y), (W - r.randint(0, 90), y)], fill=(198, 208, 200, 110), width=2)
    # 城楼：墙、垛口、栏杆
    shv.citywall(d, 0, W, 1500, 270, tone=(166, 158, 138), ink=(120, 112, 96))
    for k in range(44):
        x = 18 + k * 30
        d.line([(x, 1232), (x, 1224)], fill=(120, 112, 96, 220), width=3)
    for k in range(26):
        x = 8 + k * 52
        d.line([(x, 1234), (x, 1160)], fill=(128, 118, 100, 210), width=4)
    d.line([(0, 1164), (W, 1164)], fill=(128, 118, 100, 220), width=5)
    d.line([(0, 1210), (W, 1210)], fill=(128, 118, 100, 180), width=3)
    # 城楼：右段楼身与檐
    d.rectangle([806, 1152, 1294, 1234], fill=(188, 178, 156, 250))
    for k in range(3):
        wx = 866 + k * 150
        d.rectangle([wx - 34, 1170, wx + 34, 1214], fill=(126, 116, 98, 220))
        d.line([(wx, 1170), (wx, 1214)], fill=(96, 88, 74, 200), width=2)
    d.rectangle([806, 1226, 1294, 1240], fill=(150, 140, 120, 255))
    shv.roof(d, 1050, 1152, 540, 118, tone=(96, 86, 70), ink=(72, 64, 54))
    # 人：凭栏，仰面向天
    fx, fy, fh = 520, 1214, 268
    shv.figure(d, fx, fy, fh, tone=(52, 48, 42), back=True, hat=True)
    # 凭栏的手臂
    d.line([(fx + fh * 0.04, fy - fh * 0.66), (fx + fh * 0.16, fy - fh * 0.26)],
           fill=(52, 48, 42, 230), width=6)
    # 披风一角被风掀
    d.polygon([(fx - fh * 0.10, fy - fh * 0.72), (fx - fh * 0.02, fy - fh * 0.72),
               (fx - fh * 0.26, fy - fh * 0.28), (fx - fh * 0.20, fy - fh * 0.30)],
              fill=(64, 58, 50, 205))
    # 云和月：水上一轮淡月
    sp.glow(d, 258, 1128, 30, layers=4, color=(248, 232, 196), a0=5)
    d.ellipse([240, 1110, 276, 1146], fill=(248, 236, 206, 60))
    sp.caption(d, "满江红 · 怒发冲冠", "〔旧题宋〕岳飞",
               ["怒发冲冠，凭栏处、潇潇雨歇。", "抬望眼、仰天长啸，壮怀激烈。", "三十功名尘与土，八千里路云和月。", "待从头、收拾旧山河，朝天阙。"],
               ink=(40, 38, 32), sub=(88, 84, 72), rule=(146, 104, 52), note="八千里路云和月")
    sp.save(img, path)


# ---------- 071 ----------
def s71(path):
    """六州歌头·长淮望断：关塞莽然、隔水毡乡、落日牛羊、名王宵猎骑火。"""
    img, d = sp.canvas((230, 228, 212))
    _grad(d, (238, 234, 214), (200, 202, 188))
    # 落日
    d.ellipse([1020, 706, 1064, 750], fill=(236, 198, 142, 170))
    sp.glow(d, 1042, 728, 30, layers=3, color=(244, 214, 168), a0=5)
    # 远山
    d.polygon([(0, 700), (250, 652), (560, 700), (880, 646), (W, 688), (W, 790), (0, 806)],
              fill=(184, 188, 168, 232))
    d.polygon([(0, 772), (320, 730), (680, 776), (W, 726), (W, 826), (0, 838)],
              fill=(170, 176, 156, 236))
    # 淮水：中段一条宽水
    d.polygon([(0, 836), (W, 822), (W, 1030), (0, 1046)], fill=(178, 190, 188, 246))
    for k in range(14):
        y = 852 + k * 12
        d.line([(40 + (k % 3) * 30, y), (W - 60 - (k % 4) * 30, y - 4)],
               fill=(202, 212, 208, 105), width=2)
    # 对岸荒滩与苇
    d.polygon([(0, 830), (W, 818), (W, 872), (0, 884)], fill=(184, 180, 156, 250))
    for k in range(36):
        x = _jitter(k * 38, k, 8)
        d.line([(x, 878), (x + 4, 832 - (k % 4) * 7)], fill=(152, 148, 120, 140), width=2)
    # 关塞：对岸一段残墙，垛口缺落，脚下自然堆坡
    d.polygon([(78, 866), (120, 798), (250, 792), (330, 800), (396, 870)], fill=(174, 166, 142, 250))
    wall_crenel(d, 96, 372, 856, 66, (158, 152, 132), (126, 120, 102))
    d.polygon([(96, 790), (168, 788), (178, 804), (108, 808)], fill=(168, 160, 138, 250))
    # 区脱：两座小哨帐
    tent(d, 500, 866, 54, tone=(118, 104, 82), rib=(88, 76, 58))
    tent(d, 566, 864, 46, tone=(112, 98, 78), rib=(84, 72, 54))
    # 毡帐一排
    for tx, tw in [(660, 88), (762, 74), (852, 92), (946, 70)]:
        tent(d, tx, 872, tw, tone=(126, 110, 86), rib=(94, 80, 60))
    # 牛羊：散落小点
    for k, (ax, ah) in enumerate([(432, 22), (462, 18), (492, 20), (604, 19), (634, 17)]):
        d.ellipse([ax - 14, 874 - ah, ax + 14, 878], fill=(210, 204, 182, 242))
        d.ellipse([ax + 10, 872 - ah * 0.94, ax + 20, 868 - ah * 0.2], fill=(210, 204, 182, 242))
        for dx in (-9, -2, 7, 13):
            d.line([(ax + dx, 878), (ax + dx, 882)], fill=(176, 170, 148, 235), width=2)
    # 名王宵猎：一川骑火，沿岸连缀，水中有倒影
    for gx, gy, gr in [(880, 858, 7), (960, 862, 8), (1036, 860, 7), (1112, 864, 8), (1186, 860, 6)]:
        sp.glow(d, gx, gy, gr, layers=3, color=(248, 176, 94), a0=10)
        d.ellipse([gx - 5, gy - gr, gx + 5, gy + 2], fill=(250, 200, 122, 240))
        d.line([(gx - 3, gy + 6), (gx + 1, gy + 40)], fill=(240, 170, 92, 90), width=5)
    # 征尘
    for k in range(5):
        d.ellipse([700 + k * 100, 800 + (k % 2) * 10, 860 + k * 100, 836 + (k % 2) * 10],
                  fill=(204, 198, 176, 48))
    # 近景：莽然平
    d.polygon([(0, 1030), (460, 1006), (W, 1024), (W, H), (0, H)], fill=(190, 184, 158, 255))
    d.polygon([(0, 1030), (460, 1006), (W, 1024), (W, 1060), (0, 1074)], fill=(172, 166, 140, 255))
    for k in range(26):
        x = _jitter(k * 52, k, 14)
        d.line([(x, 1070), (x + 4, 1040 - (k % 3) * 10)], fill=(150, 144, 116, 130), width=3)
    # 车辙与芦草：把近岸的空处收一收
    import random
    r2 = random.Random(21)
    for k in range(2):
        d.line([(120 + k * 22, 1120), (420 + k * 30, H - 40)],
               fill=(162, 154, 126, 90), width=6)
    for k in range(26):
        x = r2.randint(20, W - 20)
        y = r2.randint(1180, H - 60)
        for j in range(3):
            d.line([(x + j * 7, y), (x + j * 7 - 4 + j * 2, y - 22 - (k % 4) * 9)],
                   fill=(150, 144, 114, 42), width=2)

    sp.caption(d, "六州歌头 · 长淮望断", "〔宋〕张孝祥",
               ["长淮望断，关塞莽然平。", "隔水毡乡，落日牛羊下，区脱纵横。",
                "看名王宵猎，骑火一川明。", "闻道中原遗老，常南望、翠葆霓旌。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="长淮望断")
    sp.save(img, path)


# ---------- 075 ----------
def s75(path):
    """桂枝香·金陵怀古：澄江似练、翠峰如簇、归帆、寒烟衰草、登临送目。"""
    img, d = sp.canvas((230, 224, 206))
    _grad(d, (238, 228, 206), (206, 200, 184))
    # 山体底：先压一层实底，免得峰间漏白
    d.polygon([(0, 742), (W, 742), (W, 1000), (0, 1000)], fill=(178, 190, 166, 246))
    d.polygon([(0, 806), (W, 806), (W, 1000), (0, 1000)], fill=(162, 176, 152, 246))
    d.polygon([(0, 878), (W, 878), (W, 1000), (0, 1000)], fill=(146, 164, 140, 246))
    # 翠峰如簇：三重尖峰，各带受光面与暗面
    layers = [(742, 618, (170, 182, 158), 8), (826, 690, (152, 168, 144), 14),
              (906, 768, (136, 156, 132), 20)]
    for li, (base, top, tone, amp) in enumerate(layers):
        n = 7 - li
        for k in range(n):
            x = -60 + (W + 120) * k / (n - 1) + 30 * math.sin(k * 2 + li)
            pk = top + amp * math.sin(k * 1.7 + li * 2)
            hw = (W + 120) / (n - 1) * 0.72
            d.polygon([(x - hw, base), (x - hw * 0.28, pk + amp * 0.6), (x, pk),
                       (x + hw * 0.34, pk + amp * 0.5), (x + hw, base)], fill=tone + (242,))
            d.polygon([(x, pk), (x + hw * 0.34, pk + amp * 0.5), (x + hw, base),
                       (x + hw * 0.10, base)], fill=tuple(int(c * 0.90) for c in tone) + (238,))
            d.line([(x, pk), (x - hw * 0.20, pk + amp * 1.4), (x - hw * 0.44, pk + amp * 2.6)],
                   fill=(214, 220, 196, 120), width=3)
    # 澄江似练：一条横练，带两岸微曲
    d.polygon([(0, 946), (W, 920), (W, 1076), (0, 1102)], fill=(192, 204, 202, 246))
    for k in range(10):
        y = 962 + k * 12
        d.line([(30 + (k % 3) * 30, y), (W - 40 - (k % 4) * 40, y - 8)],
               fill=(212, 222, 216, 110), width=2)
    # 归帆
    for (bx, by, bs) in [(300, 1000, 40), (500, 1016, 30), (1108, 986, 36)]:
        d.polygon([(bx, by), (bx + 3, by - bs), (bx + bs * 0.42, by)], fill=(228, 220, 200, 240))
        d.polygon([(bx - bs * 0.55, by), (bx + bs * 0.5, by), (bx + bs * 0.36, by + bs * 0.20),
                   (bx - bs * 0.40, by + bs * 0.20)], fill=(152, 134, 110, 240))
    # 寒烟：江上一道薄带
    for k in range(3):
        d.rectangle([0, 1014 + k * 22, W, 1032 + k * 22], fill=(212, 208, 192, 34))
    # 江岸、城郭远影
    d.polygon([(0, 1064), (430, 1040), (W, 1060), (W, 1176), (0, 1192)], fill=(196, 186, 158, 252))
    for k in range(5):
        shv.house(d, 268 + k * 150, 1054, 58, 26, tone=(192, 182, 158), roof_tone=(106, 98, 82))
    # 近岸高台：登临处
    d.polygon([(0, 1180), (W, 1160), (W, H), (0, H)], fill=(186, 176, 148, 255))
    d.polygon([(0, 1180), (W, 1160), (W, 1204), (0, 1226)], fill=(164, 156, 132, 255))
    # 台边石栏一截
    for k in range(20):
        x = 20 + k * 66
        d.line([(x, 1226), (x, 1208)], fill=(146, 138, 116, 210), width=4)
    d.line([(0, 1208), (W, 1188)], fill=(146, 138, 116, 220), width=4)
    # 衰草
    for k in range(58):
        x = _jitter(k * 24, k, 14)
        base = 1428 - (k % 5) * 16
        for j in range(3):
            d.line([(x + j * 4, base), (x + j * 4 + 3 - j, base - 34 - (k % 4) * 8)],
                   fill=(148, 140, 108, 92), width=2)
    for k in range(5):
        d.ellipse([120 + k * 240, 1330 + (k % 2) * 40, 240 + k * 240, 1342 + (k % 2) * 40],
                  fill=(166, 158, 130, 60))
    # 酒旗：远处一面，斜挑
    d.line([(1012, 1058), (1016, 986)], fill=(112, 96, 74, 235), width=4)
    d.polygon([(1016, 988), (1058, 998), (1016, 1024)], fill=(166, 96, 78, 205))
    # 登临人：背影，负手
    fx, fy, fh = 560, 1210, 250
    shv.figure(d, fx, fy, fh, tone=(54, 50, 42), back=True, hat=True)
    d.polygon([(fx - fh * 0.11, fy - fh * 0.74), (fx + fh * 0.11, fy - fh * 0.74),
               (fx + fh * 0.15, fy - fh * 0.30), (fx - fh * 0.15, fy - fh * 0.30)],
              fill=(76, 70, 60, 200))
    sp.caption(d, "桂枝香 · 金陵怀古", "〔宋〕王安石",
               ["登临送目，正故国晚秋，天气初肃。", "千里澄江似练，翠峰如簇。",
                "六朝旧事随流水，但寒烟衰草凝绿。", "至今商女，时时犹唱，后庭遗曲。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="澄江似练 翠峰如簇")
    sp.save(img, path)


# ---------- 079 ----------
def s79(path):
    """千秋岁引·秋景：别馆寒砧、孤城画角、楚台风庾楼月。"""
    img, d = sp.canvas((228, 226, 210))
    _grad(d, (236, 230, 210), (200, 200, 188))
    # 月（庾楼月）
    sp.moon(d, 1060, 560, 52, halo=8, warm=(244, 238, 214))
    # 远山
    d.polygon([(0, 760), (280, 700), (620, 756), (960, 696), (W, 742), (W, 820), (0, 830)],
              fill=(178, 182, 166, 236))
    # 孤城：城墙、角楼、城门
    wall_crenel(d, 120, 900, 1000, 86, (164, 156, 136), (126, 118, 98))
    brick(d, 120, 900, 914, 1000, 5, (164, 156, 136), (126, 118, 98))
    # 角楼：左右各一座，两层
    for cx in (120, 900):
        shv.tower(d, cx, 916, 96, 128, floors=2, tone=(158, 150, 130), roof_tone=(86, 80, 70))
    # 城门
    d.rectangle([470, 936, 560, 1002], fill=(104, 96, 80, 250))
    d.arc([470, 958, 560, 1046], 180, 360, fill=(104, 96, 80, 250))
    # 城中屋脊：只露三处，错落
    for k, hx in enumerate([300, 520, 700]):
        shv.house(d, hx, 914, 88, 36, tone=(182, 174, 150), roof_tone=(96, 88, 74))
    # 地
    d.polygon([(0, 1000), (520, 986), (W, 1006), (W, H), (0, H)], fill=(190, 182, 156, 255))
    # 别馆：左前景小院、窗、灯
    shv.house(d, 300, 1216, 220, 118, tone=(184, 174, 150), roof_tone=(92, 84, 70))
    d.rectangle([252, 1160, 300, 1210], fill=(226, 210, 172, 208))
    d.rectangle([252, 1160, 300, 1210], outline=(124, 112, 92, 170), width=2)
    d.line([(276, 1160), (276, 1210)], fill=(124, 112, 92, 150), width=2)
    # 寒砧：捣衣石与举杵的人
    d.polygon([(756, 1240), (874, 1240), (860, 1198), (770, 1198)], fill=(152, 144, 124, 250))
    d.line([(756, 1198), (874, 1198)], fill=(124, 116, 96, 200), width=3)
    shv.figure(d, 690, 1236, 172, tone=(70, 62, 50), staff=False)
    # 举杵：杵在砧上方，手臂上抬
    d.line([(700, 1160), (772, 1150)], fill=(74, 66, 54, 220), width=6)
    d.line([(792, 1128), (768, 1188)], fill=(130, 112, 86, 235), width=9)
    d.ellipse([784, 1118, 806, 1138], fill=(142, 124, 96, 235))
    # 秋声：几道斜线从右上斜下
    import random
    r = random.Random(11)
    for k in range(26):
        x = r.randint(200, W)
        y = r.randint(620, 1000)
        d.line([(x, y), (x - 44, y + 22)], fill=(204, 196, 172, r.randint(40, 80)), width=2)
    # 燕、雁
    for (bx, by) in [(180, 820), (560, 770), (620, 794)]:
        d.arc([bx - 16, by - 8, bx, by + 8], 300, 360, fill=(96, 88, 72, 220), width=3)
        d.arc([bx, by - 8, bx + 16, by + 8], 180, 240, fill=(96, 88, 72, 220), width=3)
    sp.caption(d, "千秋岁引 · 秋景", "〔宋〕王安石",
               ["别馆寒砧，孤城画角，一派秋声入寥廓。", "楚台风，庾楼月，宛如昨。",
                "当初谩留华表语，而今误我秦楼约。", "梦阑时，酒醒后，思量著。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="一派秋声入寥廓")
    sp.save(img, path)
