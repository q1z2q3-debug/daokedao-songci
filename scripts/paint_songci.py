# -*- coding: utf-8 -*-
"""宋词卷主图 · 样张三幅（1328×1776）。

跑法：python3 paint_songci.py 001 002 003
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from PIL import ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "图")


def lotus(d, cx, cy, s, col, seed=1):
    """一片荷叶：椭圆压扁 + 一道缺口。"""
    d.ellipse([cx - s, cy - s * 0.55, cx + s, cy + s * 0.55], fill=col)
    d.line([cx, cy, cx + s * 0.9, cy - s * 0.1], fill=(col[0] - 18, col[1] - 18, col[2] - 18, 255), width=3)


def lotus_flower(d, cx, cy, s, petal=(206, 138, 158, 255)):
    for k in range(7):
        import math
        a = -1.5708 + k * 0.45 - 1.35
        px = cx + math.cos(a) * s * 1.15
        py = cy + math.sin(a) * s * 1.15
        d.ellipse([px - s * 0.2, py - s * 0.5, px + s * 0.2, py + s * 0.5], fill=petal)
    d.ellipse([cx - s * 0.16, cy - s * 0.16, cx + s * 0.16, cy + s * 0.16], fill=(246, 226, 160, 255))


def egret(d, cx, cy, s, col=(246, 244, 236, 235)):
    """一只飞起的白鹭：两笔翅，一线颈。"""
    d.polygon([(cx - s, cy), (cx, cy - s * 0.42), (cx + s * 0.2, cy - s * 0.1),
               (cx - s * 0.1, cy + s * 0.12)], fill=col)
    d.polygon([(cx, cy - s * 0.42), (cx + s, cy - s * 0.55), (cx + s * 0.86, cy - s * 0.1),
               (cx + s * 0.2, cy - s * 0.1)], fill=col)
    d.line([(cx - s * 0.06, cy + s * 0.1), (cx - s * 0.34, cy + s * 0.46)], fill=col, width=max(2, int(s * 0.08)))
    d.line([(cx - s * 0.34, cy + s * 0.46), (cx - s * 0.06, cy + s * 0.66)], fill=col, width=max(2, int(s * 0.07)))


def figure(d, cx, cy, h, robe=(38, 34, 40, 255), back=False):
    """侧身或背影的人形：头、身、两臂；不画面孔。"""
    r = h * 0.14
    d.ellipse([cx - r, cy - h, cx + r, cy - h + 2 * r], fill=(30, 26, 24, 255))
    d.polygon([(cx - h * 0.16, cy - h + 2.4 * r), (cx + h * 0.16, cy - h + 2.4 * r),
               (cx + h * 0.26, cy), (cx - h * 0.26, cy)], fill=robe)
    d.line([(cx - h * 0.14, cy - h * 0.72), (cx - h * 0.34, cy - h * 0.34)], fill=robe, width=max(3, int(h * 0.07)))
    d.line([(cx + h * 0.14, cy - h * 0.72), (cx + h * 0.34, cy - h * 0.34)], fill=robe, width=max(3, int(h * 0.07)))



def hut2(d, cx, base, w=300, h=150, roof=(122, 96, 60), wall=(78, 66, 52), door=True):
    """茅屋：先墙后顶，顶出檐。base 为地面线。"""
    d.rectangle([cx - w / 2, base - h, cx + w / 2, base], fill=wall + (255,))
    d.polygon([(cx - w / 2 - 44, base - h + 22), (cx, base - h - 92), (cx + w / 2 + 44, base - h + 22)],
              fill=roof + (255,))
    for k in range(11):
        x0 = cx - w / 2 - 40 + k * (w + 80) / 10
        d.line([(x0, base - h + 22), (x0 + (0 - (x0 - cx)) * 0.42, base - h - 88)],
               fill=(96, 74, 44, 255), width=2)
    d.rectangle([cx - w / 2, base - h, cx + w / 2, base - h + 12], fill=(58, 48, 38, 255))
    if door:
        d.rectangle([cx - 34, base - 92, cx + 34, base], fill=(40, 34, 28, 255))
        d.line([(cx, base - 92), (cx, base)], fill=(66, 54, 42, 255), width=2)
    # 窗
    d.rectangle([cx + w / 2 - 78, base - 122, cx + w / 2 - 30, base - 78], fill=(52, 44, 36, 255))


def tree2(d, bx, by, h=560, trunk=(52, 42, 34), leaf=(96, 132, 68), seed=2):
    """一棵树：主干带分叉，冠为叠圆。"""
    import random, math
    random.seed(seed)
    d.polygon([(bx - 22, by), (bx + 22, by), (bx + 15, by - h * 0.62), (bx - 15, by - h * 0.62)],
              fill=trunk + (255,))
    for ang, ln in [(-0.6, 0.42), (0.5, 0.36), (-0.15, 0.3)]:
        x1 = bx + math.sin(ang) * h * ln
        y1 = by - h * 0.6 - math.cos(ang) * h * ln
        d.line([(bx, by - h * 0.6), (x1, y1)], fill=trunk + (255,), width=12)
        d.line([(x1, y1), (x1 + math.sin(ang + 0.5) * 90, y1 - math.cos(ang + 0.5) * 90)],
               fill=trunk + (255,), width=7)
    for k in range(26):
        cx = bx + random.randint(-170, 170)
        cy = by - h * 0.86 + random.randint(-120, 90)
        r = random.randint(52, 96)
        g = leaf[1] + random.randint(-14, 12)
        d.ellipse([cx - r, cy - r * 0.72, cx + r, cy + r * 0.72],
                  fill=(leaf[0] + random.randint(-8, 18), g, leaf[2] + random.randint(-10, 10), 225))


def s1(path):
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (86, 74, 96)), (0.34, (168, 116, 108)), (0.52, (206, 148, 116)),
                      (0.56, (150, 128, 118)), (1.0, (30, 40, 44))])
    sp.glow(d, 300, 700, 58, layers=4, color=(255, 196, 120), a0=9, a_step=4, grow=22)
    d.ellipse([286, 686, 314, 714], fill=(250, 224, 168, 255))

    horizon = 980
    sp.ridges(d, horizon, [(900, (78, 62, 74), 40), (950, (56, 44, 56), 26)])
    sp.water(d, horizon, deep=(44, 48, 52), band=(190, 156, 128, 14), seed=1)
    sp.light_path(d, 300, horizon, color=(246, 198, 138), n=70, alpha0=44)

    # 远岸荷叶带（左）
    for k in range(26):
        x = 40 + k * 34 + (k % 3) * 12
        y = 1050 + (k % 5) * 26
        lotus(d, x, y, 46 + (k % 4) * 8, (48, 92, 70, 255), seed=k)
    # 近处荷叶与荷花（右，藕花深处）
    for k in range(12):
        x = 830 + k * 38
        y = 1180 + (k % 4) * 44
        lotus(d, x, y, 62 + (k % 3) * 10, (40, 84, 62, 255), seed=k)
    for x, y, s in [(880, 1150, 34), (1010, 1130, 30), (1140, 1180, 26)]:
        d.line([(x, y + 40), (x - 4, y + 300)], fill=(52, 92, 66, 255), width=5)
        lotus_flower(d, x, y, s)

    # 小船与人（背影）
    d.polygon([(330, 1300), (640, 1300), (610, 1354), (356, 1354)], fill=(18, 24, 30, 90))
    sp.boat(d, 470, 1284, hull=(58, 44, 36), canopy=(72, 58, 48), person=(548, 1284), pole=True, shadow=False)

    # 惊起的白鹭：自右下向左侧飞
    for x, y, s in [(700, 940, 34), (790, 870, 30), (860, 960, 26), (930, 890, 22), (620, 1000, 20)]:
        egret(d, x, y, s)

    # 近岸
    d.polygon([(0, 1300), (300, 1336), (420, 1470), (0, 1560)], fill=(38, 46, 40, 255))
    for k in range(14):
        x = 30 + k * 28
        d.line([(x, 1330 + k % 4 * 8), (x - 5, 1266 + k % 5 * 10)], fill=(74, 86, 62, 220), width=2)
    sp.caption(d, "如梦令 · 常记溪亭日暮", "〔宋〕李清照",
               ["常记溪亭日暮，沉醉不知归路。", "兴尽晚回舟，误入藕花深处。", "争渡，争渡，惊起一滩鸥鹭。"],
               note="日暮 · 藕花深处 · 一舟惊鹭")
    sp.save(img, path)


def s2(path):
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (176, 200, 206)), (0.34, (164, 186, 172)), (0.55, (126, 152, 110)),
                      (1.0, (62, 78, 52))])
    horizon = 700
    sp.ridges(d, horizon, [(660, (132, 156, 136), 34), (720, (104, 130, 104), 20)])

    # 田与草地：中景一整块
    d.rectangle([0, 760, 1328, 1300], fill=(126, 152, 104, 255))
    d.polygon([(0, 760), (1328, 736), (1328, 790), (0, 820)], fill=(110, 138, 92, 255))
    # 溪：一条横过下方
    d.polygon([(0, 1300), (1328, 1272), (1328, 1560), (0, 1600)], fill=(112, 140, 130, 255))
    for k in range(9):
        d.line([(50 + k * 140, 1360 + (k % 3) * 34), (150 + k * 140, 1370 + (k % 3) * 34)],
               fill=(190, 202, 192, 120), width=3)
    # 近岸
    d.polygon([(0, 1560), (1328, 1536), (1328, 1776), (0, 1776)], fill=(72, 92, 60, 255))

    # 茅檐低小（田上）
    hut2(d, 690, 1022, w=320, h=164)
    # 老两口：檐下相对而立
    figure(d, 616, 1030, 100, (62, 54, 58, 255))
    figure(d, 742, 1032, 96, (76, 62, 58, 255))
    # 篱：屋前一段，不横过人物
    sp.fence(d, 820, 1180, 1010, 1064, rails=(1012, 1034))
    # 树
    tree2(d, 214, 1130, h=470, seed=2)

    # 大儿锄豆（左田）、中儿正织鸡笼（右田，坐姿）
    figure(d, 470, 1210, 118, (56, 52, 48, 255))
    d.line([(508, 1150), (566, 1010)], fill=(96, 74, 44, 255), width=4)
    d.ellipse([434, 1168, 490, 1200], fill=(88, 68, 42, 255))
    figure(d, 980, 1206, 92, (58, 54, 50, 255))
    d.rectangle([950, 1150, 1018, 1196], fill=(150, 128, 86, 255))
    for k in range(4):
        d.line([(954, 1160 + k * 9), (1014, 1160 + k * 9)], fill=(110, 90, 60, 255), width=2)

    # 小儿卧剥莲蓬：趴溪岸
    d.ellipse([790, 1244, 892, 1300], fill=(64, 58, 50, 255))
    d.ellipse([770, 1228, 802, 1260], fill=(30, 26, 24, 255))
    d.line([(872, 1268), (920, 1244)], fill=(64, 58, 50, 255), width=9)
    d.ellipse([916, 1236, 948, 1252], fill=(100, 132, 68, 255))
    for k in range(4):
        d.ellipse([920 + k * 7, 1238, 926 + k * 7, 1244], fill=(58, 94, 52, 255))

    sp.caption(d, "清平乐 · 村居", "〔宋〕辛弃疾",
               ["茅檐低小，溪上青青草。", "醉里吴音相媚好，白发谁家翁媪？",
                "大儿锄豆溪东，中儿正织鸡笼。", "最喜小儿亡赖，溪头卧剥莲蓬。"],
               note="村居 · 一家五口 · 溪头剥莲",
               ink=(48, 44, 38), sub=(92, 86, 74), rule=(150, 112, 40))
    sp.save(img, path)


def s3(path):
    img, d = sp.canvas()
    sp.vgrad(img, d, [(0.0, (10, 18, 40)), (0.42, (26, 34, 58)), (0.58, (44, 44, 62)), (1.0, (12, 20, 34))])
    sp.stars(d, ymax=700, n=80, seed=3, avoid=(620, 330, 210))
    sp.moon(d, 1010, 300, 104, halo=6)
    sp.clouds(d, 1010, [(470, 250), (520, 400), (560, 320)])

    horizon = 1120
    sp.ridges(d, horizon, [(980, (22, 28, 44), 52), (1060, (16, 22, 34), 26)])
    sp.water(d, horizon, deep=(12, 24, 40), band=(150, 170, 190, 12), seed=3)
    sp.light_path(d, 1010, horizon, color=(240, 236, 210), n=130, alpha0=64)

    # 高处：楼阁剪影（琼楼玉宇），在左高处
    bx, by = 250, 980
    for k, w in enumerate([120, 96, 72]):
        y = by - k * 96
        d.rectangle([bx - w / 2, y - 60, bx + w / 2, y], fill=(20, 26, 40, 255))
        d.polygon([(bx - w / 2 - 16, y - 60), (bx + w / 2 + 16, y - 60), (bx, y - 100)],
                  fill=(26, 32, 48, 255))
    d.line([(bx, by - 320), (bx, by - 380)], fill=(30, 36, 52, 255), width=4)

    # 石台（人间）
    d.polygon([(620, 1400), (920, 1386), (988, 1470), (600, 1500)], fill=(34, 36, 48, 255))
    d.polygon([(600, 1500), (988, 1470), (988, 1520), (600, 1552)], fill=(24, 26, 36, 255))
    # 一人举杯向月（背影）
    figure(d, 780, 1400, 290, (24, 28, 40, 255), back=True)
    d.line([(812, 1232), (884, 1152)], fill=(28, 32, 44, 255), width=13)
    d.ellipse([878, 1138, 906, 1166], fill=(150, 130, 80, 255))   # 杯
    # 栏干
    for k in range(6):
        x = 640 + k * 56
        d.line([(x, 1392), (x, 1352)], fill=(40, 42, 54, 255), width=4)
    d.line([(634, 1352), (930, 1342)], fill=(46, 48, 60, 255), width=4)

    sp.caption(d, "水调歌头 · 明月几时有", "〔宋〕苏轼",
               ["明月几时有？把酒问青天。", "不知天上宫阙，今夕是何年。",
                "起舞弄清影，何似在人间。", "但愿人长久，千里共婵娟。"],
               note="中秋 · 把酒问天 · 千里共月")
    sp.save(img, path)


if __name__ == "__main__":
    which = sys.argv[1:] or ["001", "002", "003"]
    fns = {"001": s1, "002": s2, "003": s3}
    for w in which:
        p = os.path.join(OUT, f"第{w}课.png")
        fns[w](p)
        print("ok", p)
