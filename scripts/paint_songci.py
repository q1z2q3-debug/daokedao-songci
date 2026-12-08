# -*- coding: utf-8 -*-
"""宋词卷主图 · 样张三幅（1328×1776）。

跑法：python3 paint_songci.py 001 002 003
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
import shapes as shv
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


def s4(path):
    """昨夜雨疏风骤：雨后清晨，一卷帘、一背影、一树海棠。"""
    import math as _m, random
    from PIL import Image, ImageDraw
    W, H = sp.W, sp.H
    img, d = sp.canvas((34, 31, 28))
    # 室内暖灰，左暗右亮
    for i in range(90):
        d.rectangle([0, i * 20, W, i * 20 + 20], fill=(54, 49, 43, max(0, 24 - i // 5)))

    wx0, wy0, wx1, wy1 = 626, 392, 1258, 1272
    # 窗外雨后青灰
    for i in range(55):
        t = i / 54
        d.rectangle([wx0, wy0 + i * 16, wx1, wy0 + i * 16 + 16],
                    fill=(int(212 - 46 * t), int(214 - 46 * t), int(198 - 42 * t), 255))
    d.rectangle([wx0, wy0 + 620, wx1, wy1], fill=(148, 156, 138, 70))
    for k in range(8):
        x = wx0 + 24 + k * 84
        d.ellipse([x, wy0 + 596 + (k % 3) * 16, x + 96, wy0 + 636 + (k % 3) * 16],
                  fill=(120, 130, 110, 55))

    rnd = random.Random(7)
    for _ in range(220):
        x = rnd.randint(wx0 + 6, wx1 - 6)
        y = rnd.randint(wy0, wy1 - 50)
        ln = rnd.randint(14, 40)
        d.line([(x, y), (x - ln * 0.3, y + ln)], fill=(238, 242, 234, rnd.randint(14, 44)), width=1)

    # 海棠枝：自右探入
    import math
    def limb(pts, w0):
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=(56, 44, 38, 255), width=max(2, w0 - i * 2))
    limb([(1246, 520), (1120, 552), (1000, 610), (912, 700), (872, 800)], 13)
    limb([(1120, 552), (1052, 486), (966, 458)], 8)
    limb([(1000, 610), (946, 586), (880, 600)], 6)
    limb([(960, 660), (906, 700), (886, 742)], 5)

    def leaflet(cx, cy, s, ang):
        # 叶片：拉长的椭圆＋叶脉
        img2 = Image.new("RGBA", (int(s * 2.4), int(s * 1.3)), (0, 0, 0, 0))
        dd = ImageDraw.Draw(img2)
        dd.ellipse([0, 0, img2.width - 1, img2.height - 1], fill=(52, 76, 50, 235))
        dd.line([(4, img2.height // 2), (img2.width - 4, img2.height // 2)], fill=(38, 58, 38, 220), width=2)
        r = img2.rotate(-ang, expand=True, resample=Image.BICUBIC)
        img.paste(r, (int(cx - r.width / 2), int(cy - r.height / 2)), r)

    for x, y, s, ang in [(1054, 512, 34, -22), (996, 556, 30, -40), (950, 662, 27, -52),
                         (896, 746, 24, -64), (1150, 598, 30, 16), (1068, 646, 27, -8),
                         (1176, 544, 25, 28), (928, 608, 22, -74)]:
        leaflet(x, y, s, ang)

    def bloom(cx, cy, s):
        for k in range(5):
            a = -2.6 + k * 1.13
            px, py = cx + math.cos(a) * s * 0.78, cy + math.sin(a) * s * 0.7
            d.ellipse([px - s * 0.5, py - s * 0.44, px + s * 0.5, py + s * 0.44],
                      fill=(186, 96, 100, 236))
        d.ellipse([cx - s * 0.2, cy - s * 0.2, cx + s * 0.2, cy + s * 0.2],
                  fill=(212, 170, 118, 240))
    for x, y, s in [(1216, 496, 20), (1076, 466, 17), (986, 620, 18), (912, 706, 16),
                    (1166, 654, 18), (898, 790, 14), (1030, 690, 16), (1196, 604, 14)]:
        bloom(x, y, s)

    # 窗框
    frame = (46, 40, 34, 255)
    d.rectangle([wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14], outline=frame, width=14)
    for k in range(1, 4):
        x = wx0 + (wx1 - wx0) * k / 4
        d.rectangle([x - 4, wy0, x + 4, wy1], fill=frame)
    for k in range(1, 3):
        y = wy0 + (wy1 - wy0) * k / 3
        d.rectangle([wx0, y - 4, wx1, y + 4], fill=frame)

    # 卷帘：窗上卷起一道竹帘（浅麻色，带篾纹）
    for k in range(9):
        y = 330 + k * 8
        d.line([(wx0 - 30, y), (wx1 + 26, y)], fill=(168, 152, 120, 200), width=3)
    d.rectangle([wx0 - 30, 320, wx1 + 26, 330], fill=(120, 104, 78, 220))

    # 背影：立窗下，抬手向帘
    px = 486
    d.ellipse([px - 46, 792, px + 46, 884], fill=(34, 30, 27, 255))                 # 头
    d.ellipse([px - 30, 764, px + 16, 806], fill=(28, 24, 22, 255))                 # 髻
    d.rectangle([px - 22, 872, px + 22, 902], fill=(40, 35, 31, 255))               # 颈
    d.polygon([(px - 96, 934), (px + 96, 934), (px + 62, 886), (px - 62, 886)],
              fill=(60, 54, 47, 255))                                               # 肩
    d.polygon([(px - 96, 934), (px + 96, 934), (px + 86, 1120), (px - 86, 1120)],
              fill=(56, 50, 44, 255))                                               # 背
    d.polygon([(px - 86, 1116), (px + 86, 1116), (px + 110, 1336), (px - 104, 1336)],
              fill=(50, 44, 39, 255))                                               # 裙摆
    d.line([(px + 84, 966), (px + 128, 906)], fill=(58, 52, 45, 255), width=17)      # 上臂
    d.line([(px + 128, 906), (px + 152, 852)], fill=(58, 52, 45, 255), width=14)     # 前臂
    d.ellipse([px + 142, 838, px + 168, 864], fill=(44, 38, 34, 255))                 # 手
    d.line([(px + 26, 946), (px + 34, 1320)], fill=(74, 66, 57, 120), width=3)
    d.line([(px - 36, 946), (px - 44, 1310)], fill=(38, 33, 29, 170), width=3)
    d.line([(px - 88, 940), (px - 100, 1150)], fill=(200, 204, 190, 55), width=6)     # 窗光

    # 地：湿砖反光
    d.rectangle([0, 1340, W, H], fill=(46, 42, 37, 255))
    d.ellipse([wx0 + 40, 1360, wx1 - 20, 1444], fill=(198, 204, 190, 10))
    d.ellipse([wx0 + 120, 1372, wx1 - 100, 1402], fill=(216, 220, 206, 14))

    sp.caption(d, "如梦令 · 昨夜雨疏风骤", "〔宋〕李清照",
               ["昨夜雨疏风骤，浓睡不消残酒。", "试问卷帘人，却道海棠依旧。",
                "知否，知否，应是绿肥红瘦。"],
               note="雨疏风骤 · 海棠依旧")
    sp.save(img, path)



def s5(path):
    """点绛唇·蹴罢秋千：春庭秋千，女儿侧背立，院门来客，青梅一枝。"""
    import math, random
    W, H = sp.W, sp.H
    img, d = sp.canvas((28, 33, 30))

    # 天光：右暖左沉
    for i in range(80):
        t = i / 79
        d.rectangle([0, i * 22, W, i * 22 + 22],
                    fill=(int(30 + 12 * t), int(36 + 12 * t), int(33 + 8 * t), 255))
    for k in range(7):
        d.ellipse([760 - k * 60, 60 - k * 30, 1400 + k * 60, 620 + k * 50],
                  fill=(206, 184, 132, 7))

    # 院墙（横带到 y=660），墙头一条亮线
    d.rectangle([0, 560, W, 660], fill=(62, 58, 49, 255))
    d.rectangle([0, 656, W, 672], fill=(104, 92, 70, 255))
    for x in range(-40, W, 104):
        d.line([(x, 560), (x, 660)], fill=(52, 48, 40, 255), width=3)
    for x in range(0, W, 208):
        d.line([(x, 556), (x + 40, 672)], fill=(44, 40, 34, 120), width=2)

    # 院门：右上方，门内暖光
    gx0, gx1, gy0, gy1 = 1096, 1304, 236, 860
    d.rectangle([gx0 - 22, gy0 - 34, gx1 + 22, gy1], fill=(38, 35, 30, 255))
    for i in range(26):
        t = i / 25
        d.rectangle([gx0, gy0 + i * 24, gx1, gy0 + i * 24 + 24],
                    fill=(int(228 - 20 * t), int(212 - 20 * t), int(176 - 18 * t), 255))
    # 门内光晕
    for k in range(6):
        d.ellipse([gx0 + 10 - k * 18, gy0 + 40 - k * 22, gx1 - 10 + k * 18, gy1 - 120 + k * 26],
                  fill=(255, 240, 200, 10))
    # 来客：门内小小背影，正进门
    cx, cy = 1176, 806
    d.ellipse([cx - 26, cy - 250, cx + 26, cy - 198], fill=(52, 47, 42, 255))
    d.polygon([(cx - 44, cy - 200), (cx + 44, cy - 200), (cx + 34, cy - 84), (cx - 34, cy - 84)],
              fill=(62, 55, 48, 255))
    d.polygon([(cx - 34, cy - 86), (cx + 34, cy - 86), (cx + 46, cy + 6), (cx - 46, cy + 6)],
              fill=(54, 48, 42, 255))
    # 门框与半扇门
    d.rectangle([gx0, gy0, gx0 + 6, gy1], fill=(66, 55, 44, 250))
    d.rectangle([gx1 - 6, gy0, gx1, gy1], fill=(66, 55, 44, 250))
    d.rectangle([gx0 - 118, gy0 + 10, gx0 - 14, gy1 + 10], fill=(84, 66, 48, 250))
    for k in range(3):
        d.rectangle([gx0 - 106 + k * 30, gy0 + 40, gx0 - 102 + k * 30, gy1 - 40],
                    fill=(60, 47, 35, 220))

    # 地面
    d.rectangle([0, 848, W, H], fill=(42, 46, 37, 255))
    for i in range(26):
        d.ellipse([-60 + i * 58, 850 + (i % 3) * 14, 140 + i * 58, 916 + (i % 3) * 16],
                  fill=(88, 100, 74, 14))
    d.ellipse([160, 1180, 900, 1330], fill=(146, 156, 122, 10))

    # 秋千架：两柱一横，板微荡
    d.line([(566, 676), (600, 1112)], fill=(78, 66, 50, 255), width=13)
    d.line([(946, 672), (916, 1108)], fill=(78, 66, 50, 255), width=13)
    d.line([(556, 664), (952, 660)], fill=(88, 74, 56, 255), width=15)
    d.line([(600, 676), (660, 700)], fill=(70, 60, 46, 220), width=6)
    d.line([(620, 690), (622, 1016)], fill=(198, 180, 138, 150), width=5)
    d.line([(884, 688), (876, 1010)], fill=(198, 180, 138, 150), width=5)
    d.polygon([(604, 1006), (892, 1000), (898, 1036), (598, 1042)], fill=(126, 96, 62, 248))
    d.polygon([(604, 1006), (892, 1000), (892, 1010), (604, 1016)], fill=(170, 136, 94, 240))
    d.line([(598, 1036), (604, 1050)], fill=(96, 72, 48, 200), width=4)
    d.line([(898, 1030), (892, 1046)], fill=(96, 72, 48, 200), width=4)

    # 女儿：侧背立，白轻衣、素裙，抬右手整腕
    px = 790
    d.polygon([(px - 34, 1176), (px + 34, 1176), (px + 30, 1220), (px - 30, 1220)],
              fill=(228, 214, 190, 245))                                       # 颈
    d.ellipse([px - 30, 1112, px + 30, 1184], fill=(46, 40, 34, 255))           # 头
    d.arc([px - 34, 1104, px + 34, 1190], 190, 350, fill=(38, 33, 28, 255), width=8)
    d.ellipse([px - 16, 1074, px + 18, 1110], fill=(44, 39, 33, 255))           # 髻
    d.line([(px - 4, 1078), (px + 10, 1052)], fill=(58, 50, 42, 235), width=4)  # 钗
    d.polygon([(px - 62, 1210), (px + 62, 1206), (px + 58, 1440), (px - 58, 1440)],
              fill=(236, 230, 214, 246))                                        # 轻衣
    d.polygon([(px - 58, 1432), (px + 58, 1428), (px + 74, 1560), (px - 76, 1560)],
              fill=(52, 56, 50, 246))                                            # 裙
    d.line([(px + 58, 1216), (px + 88, 1290)], fill=(236, 230, 214, 244), width=17)
    d.line([(px + 88, 1290), (px + 70, 1352)], fill=(230, 224, 208, 240), width=14)
    d.ellipse([px + 56, 1342, px + 86, 1372], fill=(224, 206, 184, 244))        # 手
    d.line([(px - 58, 1216), (px - 84, 1320)], fill=(232, 226, 210, 240), width=15)
    d.ellipse([px - 100, 1314, px - 70, 1344], fill=(224, 206, 184, 244))
    d.line([(px - 24, 1548), (px - 30, 1596)], fill=(36, 32, 28, 255), width=10)
    d.line([(px + 22, 1548), (px + 30, 1596)], fill=(36, 32, 28, 255), width=10)
    d.line([(px + 6, 1206), (px + 2, 1436)], fill=(198, 190, 172, 90), width=2)  # 衣缝

    # 露浓花瘦：地上落英，疏疏几点
    rnd = random.Random(9)
    for k in range(44):
        x = rnd.randint(220, 1180); y = rnd.randint(880, 1500)
        s2 = rnd.randint(4, 7)
        d.ellipse([x, y, x + s2, y + int(s2 * 0.6)], fill=(216, 178, 168, rnd.randint(50, 120)))

    # 青梅一枝：自右下探入，近景
    def limb(pts, w0, col=(40, 34, 30, 255)):
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=col, width=max(2, w0 - i * 2))
    limb([(1328, 1560), (1230, 1478), (1150, 1416), (1096, 1392)], 8)
    limb([(1230, 1478), (1198, 1524), (1180, 1580)], 4)
    for x, y, s2, ang in [(1272, 1494, 30, -20), (1210, 1442, 27, 8), (1148, 1404, 23, -8),
                          (1298, 1530, 24, 24), (1180, 1436, 20, -34), (1118, 1370, 18, -12)]:
        d.ellipse([x - s2, y - int(s2 * 0.42), x + s2, y + int(s2 * 0.42)],
                  fill=(58, 84, 58, 238))
        d.line([(x - s2 + 2, y), (x + s2 - 2, y)], fill=(40, 62, 42, 200), width=2)
    for x, y in [(1244, 1452), (1192, 1510), (1140, 1420)]:
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(126, 146, 96, 244))
        d.ellipse([x - 4, y - 5, x - 1, y - 2], fill=(168, 180, 130, 200))

    sp.caption(d, "点绛唇 · 蹴罢秋千", "〔宋〕李清照",
               ["蹴罢秋千，起来慵整纤纤手。", "露浓花瘦，薄汗轻衣透。",
                "见客入来，袜刬金钗溜。", "和羞走，倚门回首，却把青梅嗅。"],
               note="露浓花瘦 · 青梅嗅")
    sp.save(img, path)



def s6(path):
    """浣溪沙·簌簌衣巾落枣花：夏日村道，枣花落衣，古柳卖瓜，敲门讨茶。"""
    import random
    W, H = sp.W, sp.H
    img, d = sp.canvas((32, 34, 28))

    # 夏日午后：右上烫白的天
    for i in range(80):
        t = i / 79
        d.rectangle([0, i * 22, W, i * 22 + 22],
                    fill=(int(58 + 96 * t), int(60 + 88 * t), int(48 + 60 * t), 255))
    for k in range(6):
        d.ellipse([820 - k * 70, 60 - k * 34, 1400 + k * 70, 640 + k * 60],
                  fill=(255, 240, 196, 9))
    # 远树与田
    d.rectangle([0, 600, W, 700], fill=(120, 128, 92, 180))
    rnd = random.Random(3)
    for k in range(30):
        x = rnd.randint(0, W); y = 560 + rnd.randint(0, 40)
        d.ellipse([x, y, x + 90, y + 40], fill=(96, 106, 76, 130))
    d.rectangle([0, 690, W, 900], fill=(96, 94, 66, 255))       # 田埂
    for k in range(7):
        d.line([(0, 710 + k * 26), (W, 704 + k * 26)], fill=(78, 78, 54, 200), width=2)
    # 村舍两间，藏着缫车的响
    for hx in (150, 400):
        d.polygon([(hx - 8, 700), (hx + 178, 700), (hx + 152, 640), (hx + 20, 640)],
                  fill=(84, 66, 46, 255))
        d.rectangle([hx, 700, hx + 170, 796], fill=(150, 132, 104, 255))
        d.rectangle([hx + 62, 726, hx + 108, 796], fill=(70, 56, 42, 255))
        d.line([(hx + 62, 760), (hx + 108, 760)], fill=(112, 92, 66, 220), width=3)

    # 地：土路，中间偏亮
    d.rectangle([0, 894, W, H], fill=(104, 96, 70, 255))
    for i in range(24):
        d.ellipse([-60 + i * 62, 900 + (i % 3) * 20, 180 + i * 62, 986 + (i % 3) * 22],
                  fill=(146, 136, 102, 26))
    for k in range(5):
        d.line([(120 + k * 40, H), (420 + k * 60, 900)], fill=(128, 118, 88, 40), width=26)

    # 左：枣树，花正落
    d.polygon([(56, 1600), (196, 1600), (168, 900), (96, 856)], fill=(56, 46, 36, 255))
    d.polygon([(120, 900), (170, 900), (206, 700), (150, 690)], fill=(62, 50, 39, 255))
    d.polygon([(120, 930), (150, 930), (54, 760), (30, 786)], fill=(62, 50, 39, 255))
    d.line([(150, 780), (330, 700), (470, 664)], fill=(58, 47, 37, 255), width=12)
    for k in range(34):
        x = rnd.randint(-30, 480); y = rnd.randint(60, 560)
        s2 = rnd.randint(16, 34)
        d.ellipse([x, y, x + s2 * 1.6, y + s2], fill=(44, 58, 40, rnd.randint(140, 210)))
    for k in range(26):
        x = rnd.randint(60, 520); y = rnd.randint(90, 640)
        s2 = rnd.randint(5, 8)
        d.ellipse([x, y, x + s2, y + s2], fill=(196, 178, 116, rnd.randint(110, 180)))
    # 落花在衣上、在上
    for k in range(120):
        x = rnd.randint(0, W); y = rnd.randint(620, H)
        s2 = rnd.randint(3, 6)
        d.ellipse([x, y, x + s2, y + s2], fill=(212, 192, 128, rnd.randint(60, 140)))

    # 右：古柳，树下黄瓜担
    d.polygon([(1078, 1420), (1160, 1420), (1148, 940), (1104, 906)], fill=(58, 48, 37, 255))
    for k in range(18):
        x = 1010 + rnd.randint(0, 200); y = 580 + rnd.randint(0, 90)
        s2 = rnd.randint(22, 44)
        d.ellipse([x, y, x + s2 * 1.5, y + s2], fill=(56, 74, 48, rnd.randint(150, 220)))
    for k in range(16):
        x0 = 1040 + k * 12; y0 = 666 + (k % 3) * 12
        n = 60 + (k % 5) * 26
        x1 = x0 + (k - 8) * 5
        d.line([(x0, y0), (x1, y0 + n)], fill=(74, 92, 58, 120), width=2)
    # 担子与篮
    # 树下小摊：两只竹筐落在地上，一筐黄瓜
    for bx, by, rw in [(560, 1128, 92), (700, 1160, 74)]:
        d.ellipse([bx - rw // 2, by - 26, bx + rw // 2, by + 26], fill=(112, 84, 54, 250))
        d.ellipse([bx - rw // 2 + 4, by - 24, bx + rw // 2 - 4, by + 12], fill=(136, 104, 66, 250))
        for k in range(9):
            d.line([(bx - rw // 2 + 8 + k * (rw - 16) // 8, by - 22),
                    (bx - rw // 2 + 6 + k * (rw - 16) // 8, by + 4)],
                   fill=(92, 68, 44, 200), width=2)
    for x, y in [(546, 1106), (572, 1098), (600, 1110), (562, 1120)]:
        d.ellipse([x - 26, y - 10, x + 26, y + 10], fill=(108, 138, 74, 252))
        d.line([(x - 24, y), (x + 24, y)], fill=(86, 114, 58, 220), width=2)
    d.line([(516, 1084), (516, 1140)], fill=(74, 58, 40, 240), width=5)

    # 前：旅人背影，斗笠，正敲门
    px = 830
    d.ellipse([px - 66, 940, px + 66, 1010], fill=(176, 152, 108, 250))       # 斗笠
    d.polygon([(px - 66, 1006), (px + 66, 1006), (px + 44, 970), (px - 44, 970)],
              fill=(150, 126, 86, 250))
    d.ellipse([px - 20, 1000, px + 20, 1044], fill=(74, 58, 44, 255))        # 颈
    d.ellipse([px - 26, 1050, px + 26, 1076], fill=(66, 52, 40, 255))        # 领口
    d.polygon([(px - 44, 1070), (px + 44, 1070), (px + 62, 1240), (px - 62, 1240)],
              fill=(58, 62, 58, 250))                                          # 衣
    d.polygon([(px - 62, 1234), (px + 62, 1234), (px + 72, 1400), (px - 74, 1400)],
              fill=(48, 52, 48, 250))
    d.line([(px + 56, 1104), (px + 118, 1058)], fill=(58, 62, 58, 250), width=16)
    d.ellipse([px + 110, 1046, px + 136, 1070], fill=(68, 60, 50, 250))
    d.line([(px - 30, 1400), (px - 42, 1490)], fill=(36, 32, 28, 255), width=12)
    d.line([(px + 34, 1400), (px + 46, 1490)], fill=(36, 32, 28, 255), width=12)
    d.line([(px - 48, 1180), (px - 20, 1490)], fill=(96, 78, 52, 240), width=7)  # 杖

    # 门前土墙小屋
    d.rectangle([1112, 1040, 1332, 1440], fill=(150, 134, 104, 255))
    d.polygon([(1100, 1044), (1340, 1040), (1320, 984), (1122, 988)], fill=(92, 72, 50, 255))
    d.rectangle([1160, 1112, 1284, 1440], fill=(74, 58, 42, 250))
    d.rectangle([1160, 1112, 1284, 1124], fill=(58, 46, 34, 250))
    for k in range(3):
        d.rectangle([1178 + k * 34, 1140, 1178 + k * 34 + 5, 1436], fill=(60, 47, 35, 210))

    sp.caption(d, "浣溪沙 · 簌簌衣巾落枣花", "〔宋〕苏轼",
               ["簌簌衣巾落枣花，村南村北响缲车，", "牛衣古柳卖黄瓜。",
                "酒困路长惟欲睡，日高人渴漫思茶，", "敲门试问野人家。"],
               note="日高人渴")
    sp.save(img, path)



def s7(path):
    """阮郎归·初夏：绿槐高柳，碧纱棋声，小荷翻、榴花燃，玉盆弄清泉。"""
    import random, math
    W, H = sp.W, sp.H
    img, d = sp.canvas((30, 36, 30))

    # 初夏上午的柔光
    for i in range(80):
        t = i / 79
        d.rectangle([0, i * 22, W, i * 22 + 22],
                    fill=(int(38 + 46 * t), int(44 + 52 * t), int(36 + 34 * t), 255))
    for k in range(6):
        d.ellipse([760 - k * 60, 80 - k * 30, 1400 + k * 60, 660 + k * 50],
                  fill=(255, 244, 204, 8))

    # 院中静水（远处小池）
    d.rectangle([0, 700, W, 860], fill=(74, 96, 86, 255))
    for i in range(16):
        y = 706 + i * 10
        d.line([(120 + i * 18, y), (W - 40 - i * 10, y)], fill=(150, 176, 158, 44), width=2)

    # 池岸
    d.rectangle([0, 856, W, H], fill=(72, 70, 52, 255))
    d.rectangle([0, 850, W, 872], fill=(96, 92, 68, 220))
    for i in range(20):
        d.ellipse([-40 + i * 70, 858 + (i % 3) * 10, 160 + i * 70, 904 + (i % 3) * 12],
                  fill=(108, 106, 76, 18))

    # 荷叶：几片圆叶浮水，一片小荷翻
    rnd = random.Random(21)
    for k in range(9):
        cx = 200 + k * 116 + rnd.randint(-16, 16)
        cy = 726 + rnd.randint(-14, 18)
        r = 40 + rnd.randint(-8, 10)
        d.ellipse([cx - r, cy - int(r * 0.42), cx + r, cy + int(r * 0.42)],
                  fill=(70, 104, 72, 232))
        d.arc([cx - r + 6, cy - int(r * 0.42) + 4, cx + r - 6, cy + int(r * 0.42) - 4],
              20, 160, fill=(96, 132, 92, 160), width=3)
    # 小荷翻：一片叶子被风掀起一角
    cx, cy, r = 880, 742, 58
    d.ellipse([cx - r, cy - 22, cx + r, cy + 24], fill=(78, 114, 78, 240))
    d.pieslice([cx - r, cy - 30, cx + r, cy + 16], 190, 300, fill=(150, 176, 140, 235))
    d.arc([cx - r, cy - 30, cx + r, cy + 16], 190, 300, fill=(104, 138, 98, 220), width=3)

    # 水面倒影：榴花的红
    d.ellipse([1040, 770, 1290, 820], fill=(186, 96, 72, 26))

    # 绿槐高柳：左与右两处，只作枝影
    def limb(pts, w0, col=(56, 44, 34, 255)):
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=col, width=max(2, w0 - i * 2))
    limb([(1328, 300), (1180, 250), (1050, 232), (960, 236)], 14)
    limb([(1180, 250), (1150, 176), (1120, 132)], 7)
    for k in range(26):
        x = 940 + rnd.randint(0, 330); y = 130 + rnd.randint(0, 150)
        s2 = rnd.randint(14, 30)
        d.ellipse([x, y, x + s2 * 1.5, y + s2], fill=(40, 60, 38, rnd.randint(150, 215))
        )
    # 柳丝垂在左上
    for k in range(12):
        x0 = 40 + k * 42; y0 = 60 + (k % 3) * 16
        n = 60 + (k % 4) * 30
        d.line([(x0, y0), (x0 + (k - 6) * 4, y0 + n)], fill=(66, 88, 56, 90), width=2)

    # 碧纱窗：右上偏中，半掩
    wx0, wy0, wx1, wy1 = 968, 322, 1292, 640
    d.rectangle([wx0 - 10, wy0 - 10, wx1 + 10, wy1 + 10], fill=(66, 54, 42, 255))
    for i in range(24):
        t = i / 23
        d.rectangle([wx0, wy0 + i * 14, wx1, wy0 + i * 14 + 14],
                    fill=(int(196 - 30 * t), int(206 - 30 * t), int(176 - 28 * t), 255))
    for k in range(9):
        d.line([(wx0 + 14 + k * 34, wy0), (wx0 + 8 + k * 34, wy1)], fill=(128, 138, 112, 90), width=3)
    d.line([(wx0, (wy0 + wy1) // 2), (wx1, (wy0 + wy1) // 2)], fill=(74, 62, 48, 255), width=8)
    d.line([((wx0 + wx1) // 2, wy0), ((wx0 + wx1) // 2, wy1)], fill=(74, 62, 48, 255), width=8)
    # 窗内：一缕水沉烟
    for k in range(16):
        d.ellipse([wx0 + 60 + k * 12, wy1 - 120 - k * 7, wx0 + 96 + k * 12, wy1 - 96 - k * 7],
                  fill=(232, 228, 208, 12))
    # 棋枰一角
    d.rectangle([wx0 + 40, wy1 - 60, wx0 + 150, wy1 + 10], fill=(126, 98, 62, 230))
    for k in range(4):
        d.line([(wx0 + 46 + k * 26, wy1 - 54), (wx0 + 46 + k * 26, wy1 + 4)], fill=(78, 60, 40, 200), width=2)
    for k in range(2):
        d.line([(wx0 + 44, wy1 - 46 + k * 26), (wx0 + 146, wy1 - 46 + k * 26)], fill=(78, 60, 40, 200), width=2)
    for x, y in [(wx0 + 62, wy1 - 40), (wx0 + 114, wy1 - 20)]:
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(238, 234, 220, 245))

    # 榴花：一丛，红得要燃
    limb([(1330, 640), (1250, 590), (1186, 556)], 8, col=(70, 52, 38, 255))
    limb([(1250, 590), (1264, 520), (1290, 470)], 5, col=(70, 52, 38, 255))
    for cx, cy, s2 in [(1200, 552, 26), (1254, 508, 22), (1296, 470, 18), (1160, 600, 15)]:
        for a in range(6):
            ang = a * 1.05
            px = cx + math.cos(ang) * s2 * 0.7; py = cy + math.sin(ang) * s2 * 0.62
            d.ellipse([px - s2 * 0.46, py - s2 * 0.4, px + s2 * 0.46, py + s2 * 0.4],
                      fill=(204, 62, 44, 240))
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(232, 168, 92, 245))
    for k in range(10):
        x = 1180 + rnd.randint(0, 120); y = 620 + rnd.randint(0, 60)
        d.ellipse([x, y, x + 11, y + 11], fill=(198, 70, 52, rnd.randint(90, 170)))

    # 前景：玉盆与纤手，水珠碎圆
    bx, by = 690, 1240
    d.ellipse([bx - 320, by - 96, bx + 320, by + 150], fill=(72, 74, 56, 255))
    d.ellipse([bx - 306, by - 90, bx + 306, by + 128], fill=(214, 226, 214, 238))
    d.ellipse([bx - 288, by - 84, bx + 288, by + 100], fill=(118, 150, 138, 250))
    d.ellipse([bx - 272, by - 78, bx + 272, by + 78], fill=(166, 198, 188, 252))
    d.arc([bx - 288, by - 84, bx + 288, by + 100], 196, 344, fill=(240, 246, 236, 200), width=9)
    # 水面波纹
    for k in range(4):
        d.arc([bx - 70 - k * 26, by - 30 - k * 8, bx + 70 + k * 26, by + 30 + k * 8],
              200, 340, fill=(240, 250, 244, 90), width=3)
    # 一双纤手，自盆上探入，指尖点水（腕以上在画外，只留袖影）
    for hx, tilt in ((bx - 96, -6), (bx + 96, 6)):
        d.polygon([(hx - 26, by - 128), (hx + 26, by - 128), (hx + 20, by - 86), (hx - 20, by - 86)],
                  fill=(238, 226, 206, 250))                                   # 袖影
        d.ellipse([hx - 22, by - 96, hx + 22, by - 46], fill=(232, 208, 184, 252))  # 手背
        for k in range(4):
            fx = hx - 16 + k * 11
            d.line([(fx, by - 56), (fx + tilt * 0.4, by + 4)], fill=(228, 202, 178, 250), width=8)
            d.ellipse([fx - 4 + tilt * 0.4, by - 2, fx + 4 + tilt * 0.4, by + 6],
                      fill=(224, 196, 172, 245))
        d.line([(hx - 22, by - 58), (hx - 30 + tilt * 0.5, by - 22)], fill=(228, 202, 178, 245), width=9)
    # 水珠：碎而复圆
    for k in range(20):
        x = bx + rnd.randint(-230, 230); y = by + rnd.randint(-56, 46)
        r = rnd.randint(3, 9)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(244, 250, 240, rnd.randint(100, 200)))
    sp.caption(d, "阮郎归 · 初夏", "〔宋〕苏轼",
               ["绿槐高柳咽新蝉，薰风初入弦。", "碧纱窗下水沉烟，棋声惊昼眠。",
                "微雨过，小荷翻，榴花开欲燃。", "玉盆纤手弄清泉，琼珠碎却圆。"],
               note="咽新蝉 · 碎却圆")
    sp.save(img, path)



def s8(path):
    """采桑子·轻舟短棹西湖好：长堤芳草，绿水逶迤，小舟不觉移，沙禽掠岸。"""
    import random, math
    W, H = sp.W, sp.H
    img, d = sp.canvas((24, 34, 36))

    # 天：晨光淡青，自上而下渐亮
    for i in range(60):
        t = i / 59
        d.rectangle([0, i * 16, W, i * 16 + 16],
                    fill=(int(28 + 62 * t), int(40 + 66 * t), int(44 + 52 * t), 255))
    for k in range(7):
        d.ellipse([900 - k * 60, 60 - k * 30, 1420 + k * 60, 560 + k * 54],
                  fill=(214, 220, 198, 7))

    hz = 520
    # 远岸：淡墨一线
    d.rectangle([0, hz - 26, W, hz], fill=(96, 112, 96, 255))
    for k in range(12):
        x = 640 + k * 70
        d.ellipse([x, hz - 44, x + 120, hz - 6], fill=(88, 104, 88, 150))

    # 远岸树影与一角亭：隐隐笙歌处
    for k in range(9):
        x = 660 + k * 76
        d.ellipse([x, 452, x + 96, 512], fill=(46, 58, 48, 230))
    d.polygon([(1150, 508), (1186, 452), (1222, 508)], fill=(40, 50, 42, 240))
    d.rectangle([1160, 500, 1212, 520], fill=(42, 52, 44, 240))
    d.line([(1186, 448), (1186, 430)], fill=(42, 52, 44, 240), width=4)

    # 水：琉璃，静得发亮
    for i in range(90):
        t = i / 89
        d.rectangle([0, hz + i * 20, W, hz + i * 20 + 20],
                    fill=(int(28 + 22 * t), int(48 + 26 * t), int(48 + 20 * t), 255))
    for k in range(26):
        y = hz + 40 + k * 46
        d.line([(60 + k * 20, y), (W - 40 - k * 12, y + 2)], fill=(126, 156, 148, 18), width=2)
    # 芳草长堤：近岸细带，自左下斜向右上
    d.polygon([(0, 1600), (W, 1360), (W, 1408), (0, 1648)], fill=(90, 96, 68, 255))
    d.polygon([(0, 1600), (W, 1360), (W, 1374), (0, 1614)], fill=(126, 134, 92, 255))
    rnd = random.Random(31)
    for k in range(130):
        x = rnd.randint(0, W)
        y = 1364 + (W - x) * 0.2 - rnd.randint(0, 16)
        d.line([(x, y), (x + rnd.randint(-6, 6), y - rnd.randint(7, 24))],
               fill=(136, 152, 98, rnd.randint(90, 170)), width=2)
    # 轻舟：一叶，短棹
    bx, by = 690, 1112
    d.polygon([(bx - 96, by), (bx + 96, by), (bx + 74, by + 40), (bx - 74, by + 40)],
              fill=(58, 46, 34, 250))
    d.polygon([(bx - 92, by), (bx + 92, by), (bx + 88, by - 10), (bx - 88, by - 10)],
              fill=(150, 128, 92, 245))
    d.line([(bx - 96, by + 2), (bx + 96, by + 2)], fill=(176, 154, 112, 200), width=3)
    # 舟中人：小蓬与小影
    d.polygon([(bx - 34, by - 12), (bx + 30, by - 12), (bx + 16, by - 62), (bx - 20, by - 66)],
              fill=(46, 42, 36, 235))
    d.ellipse([bx - 24, by - 44, bx + 4, by - 18], fill=(40, 36, 32, 235))
    d.line([(bx + 70, by - 6), (bx + 150, by - 74)], fill=(112, 88, 60, 245), width=5)  # 棹

    # 微动涟漪：船边五六圈
    for k in range(4):
        d.arc([bx - 120 - k * 22, by + 16 + k * 8, bx + 120 + k * 22, by + 60 + k * 8],
              200, 340, fill=(176, 192, 176, 60), width=2)

    # 沙禽：掠岸而飞，三两只
    def bird(x, y, s2, flip=1):
        d.line([(x, y), (x + flip * s2 * 0.9, y - s2 * 0.5)], fill=(18, 26, 24, 250), width=max(2, int(s2 * 0.16)))
        d.line([(x, y), (x + flip * s2 * 0.9, y + s2 * 0.32)], fill=(18, 26, 24, 250), width=max(2, int(s2 * 0.16)))
        d.line([(x - flip * s2 * 0.4, y + s2 * 0.1), (x + flip * s2 * 1.1, y + s2 * 0.34)],
               fill=(24, 32, 28, 230), width=max(2, int(s2 * 0.12)))
    for x, y, s2, fl in [(1080, 760, 34, 1), (1176, 800, 26, 1), (1010, 826, 20, 1), (1264, 742, 22, -1)]:
        bird(x, y, s2, fl)

    sp.caption(d, "采桑子 · 轻舟短棹西湖好", "〔宋〕欧阳修",
               ["轻舟短棹西湖好，绿水逶迤。", "芳草长堤，隐隐笙歌处处随。",
                "无风水面琉璃滑，不觉船移。", "微动涟漪，惊起沙禽掠岸飞。"],
               note="不觉船移")
    sp.save(img, path)



def s9(path):
    """浣溪沙·一曲新词酒一杯：夕照小园，旧亭一角，落花满径，归燕一双，独影徘徊。"""
    import random
    W, H = sp.W, sp.H
    img, d = sp.canvas((46, 36, 32))

    for i in range(80):
        t = i / 79
        d.rectangle([0, i * 22, W, i * 22 + 22],
                    fill=(int(50 + 40 * t), int(38 + 32 * t), int(34 + 22 * t), 255))
    for k in range(8):
        d.ellipse([1080 - k * 60, 120 - k * 30, 1440 + k * 60, 640 + k * 50],
                  fill=(238, 168, 100, 8))
    d.ellipse([1206, 250, 1306, 330], fill=(250, 198, 128, 46))

    # 远树：高低错落，两层虚影
    rnd = random.Random(23)
    for k in range(16):
        x = 560 + k * 50; y = 500 + rnd.randint(-26, 26)
        s2 = rnd.randint(56, 84)
        d.ellipse([x, y, x + s2 * 1.3, y + s2 * 0.7], fill=(44, 36, 30, 190))
    for k in range(12):
        x = 620 + k * 62; y = 560 + rnd.randint(-18, 18)
        d.ellipse([x, y, x + 90, y + 44], fill=(38, 32, 26, 150))

    # 园地
    d.rectangle([0, 700, W, H], fill=(54, 46, 38, 255))
    for i in range(24):
        d.ellipse([-60 + i * 62, 706 + (i % 3) * 20, 200 + i * 62, 786 + (i % 3) * 22],
                  fill=(160, 118, 74, 14))

    # 旧亭一角：右侧远处，只露重檐与两柱
    tx, ty = 1096, 790
    d.rectangle([tx - 96, ty - 210, tx + 96, ty + 40], fill=(60, 48, 38, 245))
    d.polygon([(tx - 130, ty - 210), (tx + 130, ty - 210), (tx + 74, ty - 276), (tx - 74, ty - 276)],
              fill=(50, 40, 30, 245))
    d.polygon([(tx - 96, ty - 272), (tx + 96, ty - 272), (tx + 52, ty - 322), (tx - 52, ty - 322)],
              fill=(44, 34, 26, 245))
    d.line([(tx - 134, ty - 208), (tx + 134, ty - 208)], fill=(128, 96, 58, 210), width=4)
    for k in range(2):
        d.rectangle([tx - 70 + k * 96, ty - 200, tx - 62 + k * 96, ty + 36], fill=(42, 34, 28, 235))
    d.rectangle([tx - 96, ty + 34, tx + 96, ty + 50], fill=(32, 27, 23, 250))

    # 花径：自亭前斜向左下
    d.polygon([(1040, 900), (1136, 900), (772, 1580), (588, 1580)], fill=(56, 48, 38, 250))
    for k in range(7):
        d.line([(1030 - k * 14, 916 + k * 6), (640 + k * 16, 1560)], fill=(70, 60, 48, 110), width=2)

    # 落花：径上零红
    for k in range(170):
        x = rnd.randint(40, 1260); y = rnd.randint(720, 1700)
        s2 = rnd.randint(4, 8)
        d.ellipse([x, y, x + s2, y + int(s2 * 0.7)], fill=(204, 124, 106, rnd.randint(40, 130)))

    # 归燕：两笔横扫的长翼，尖端收细
    def swallow(x, y, s2, flip=1):
        for k in range(3):
            w = max(1, int(s2 * 0.09) - k * 1)
            d.line([(x, y), (x + flip * s2 * 0.62, y - s2 * 0.30 - k * s2 * 0.14)],
                   fill=(26, 22, 19, 250), width=w + 2)
            d.line([(x + flip * s2 * 0.62, y - s2 * 0.30 - k * s2 * 0.14),
                    (x + flip * s2 * 1.62, y - s2 * 0.02 + k * s2 * 0.06)],
                   fill=(26, 22, 19, 248), width=max(1, w))
            d.line([(x, y), (x + flip * s2 * 0.55, y + s2 * 0.22 + k * s2 * 0.1)],
                   fill=(32, 27, 23, 244), width=max(1, w))
            d.line([(x + flip * s2 * 0.55, y + s2 * 0.22 + k * s2 * 0.1),
                    (x + flip * s2 * 1.5, y + s2 * 0.5 + k * s2 * 0.06)],
                   fill=(32, 27, 23, 240), width=max(1, w - 1))
        d.ellipse([x - 3, y - 4, x + 5, y + 4], fill=(24, 20, 18, 250))
        d.line([(x + flip * s2 * 1.5, y - s2 * 0.1), (x + flip * s2 * 2.0, y - s2 * 0.02)],
               fill=(28, 24, 20, 246), width=3)
    swallow(880, 592, 52, 1)
    swallow(1040, 690, 38, 1)

    # 独影：径上背身，衣沉
    px = 700
    d.ellipse([px - 120, 1500, px + 130, 1544], fill=(26, 22, 20, 130))
    d.ellipse([px - 46, 1044, px + 46, 1112], fill=(210, 196, 178, 245))   # 肩
    d.ellipse([px - 22, 1000, px + 22, 1044], fill=(44, 38, 32, 250))       # 头
    d.ellipse([px - 14, 992, px + 12, 1012], fill=(40, 34, 28, 250))        # 髻
    d.polygon([(px - 46, 1108), (px + 46, 1108), (px + 58, 1310), (px - 58, 1310)],
              fill=(222, 212, 196, 244))
    d.polygon([(px - 58, 1304), (px + 58, 1304), (px + 70, 1500), (px - 70, 1500)],
              fill=(52, 46, 40, 248))
    d.line([(px - 46, 1124), (px - 62, 1290)], fill=(212, 202, 186, 240), width=12)
    d.line([(px + 46, 1124), (px + 62, 1290)], fill=(212, 202, 186, 240), width=12)
    d.line([(px - 18, 1498), (px - 26, 1546)], fill=(30, 26, 22, 255), width=9)
    d.line([(px + 20, 1498), (px + 28, 1546)], fill=(30, 26, 22, 255), width=9)

    sp.caption(d, "浣溪沙 · 一曲新词酒一杯", "〔宋〕晏殊",
               ["一曲新词酒一杯，去年天气旧亭台。", "夕阳西下几时回？",
                "无可奈何花落去，似曾相识燕归来。", "小园香径独徘徊。"],
               note="花落去 · 燕归来")
    sp.save(img, path)



def s10(path):
    """长相思·吴山青：两岸青山夹一江，潮平舟发，泪在两岸。"""
    import random
    W, H = sp.W, sp.H
    img, d = sp.canvas((26, 34, 34))

    # 晨雾天色
    for i in range(70):
        t = i / 69
        d.rectangle([0, i * 20, W, i * 20 + 20],
                    fill=(int(30 + 70 * t), int(40 + 72 * t), int(42 + 60 * t), 255))
    for k in range(6):
        d.ellipse([760 - k * 70, 80 - k * 34, 1400 + k * 70, 620 + k * 54],
                  fill=(214, 224, 206, 8))

    hz = 566
    import math
    def ridge(x0, x1, top, col, amp, phase, alpha=255):
        pts = [(x0, hz)]
        n = 96
        for i in range(n + 1):
            t = i / n
            x = x0 + (x1 - x0) * t
            y = top + amp * (0.6 + 0.4 * math.cos(t * 3.1 + phase)) + 26 * math.sin(t * 7.3 + phase * 2)
            pts.append((x, y))
        pts.append((x1, hz))
        d.polygon(pts, fill=col + (alpha,))
    # 左山（吴）
    ridge(-60, 700, 372, (34, 48, 40), 74, 0.4)
    ridge(-60, 740, 440, (44, 62, 48), 52, 1.9)
    ridge(-60, 800, 486, (58, 80, 60), 34, 3.4)
    # 右山（越）
    ridge(700, W + 60, 366, (34, 48, 40), 76, 5.2)
    ridge(680, W + 60, 436, (44, 62, 48), 54, 2.7)
    ridge(620, W + 60, 484, (58, 80, 60), 32, 1.2)

    # 江：静而阔
    for i in range(70):
        t = i / 69
        d.rectangle([0, hz + i * 18, W, hz + i * 18 + 18],
                    fill=(int(30 + 18 * t), int(44 + 20 * t), int(44 + 16 * t), 255))
    for k in range(26):
        y = hz + 26 + k * 44
        d.line([(40 + k * 16, y), (W - 30 - k * 10, y + 2)], fill=(140, 168, 156, 16), width=2)
    # 倒影：两山各垂一条影
    for k in range(22):
        d.line([(300 - k * 4, hz + k * 12), (640 - k * 2, hz + k * 12)],
               fill=(26, 40, 36, max(4, 34 - k)), width=34)

    # 舟：一叶将发，桨在
    bx, by = 748, 968
    d.polygon([(bx - 88, by), (bx + 88, by), (bx + 66, by + 34), (bx - 66, by + 34)],
              fill=(52, 42, 32, 250))
    d.polygon([(bx - 84, by), (bx + 84, by), (bx + 80, by - 9), (bx - 80, by - 9)],
              fill=(148, 126, 92, 244))
    d.line([(bx - 88, by + 2), (bx + 88, by + 2)], fill=(172, 150, 110, 200), width=3)
    d.polygon([(bx - 26, by - 12), (bx + 30, by - 12), (bx + 14, by - 56), (bx - 18, by - 60)],
              fill=(44, 38, 32, 236))
    d.ellipse([bx - 20, by - 42, bx + 4, by - 16], fill=(40, 34, 30, 236))
    d.line([(bx + 64, by - 4), (bx + 140, by - 62)], fill=(108, 84, 58, 244), width=5)

    # 潮已平：船边一道极平的水线
    d.line([(bx - 170, by + 46), (bx + 190, by + 40)], fill=(196, 208, 190, 60), width=3)

    # 岸：右侧近岸，两人立在潮边（背影小）
    d.polygon([(1150, 1620), (W + 40, 1500), (W + 40, H), (1090, H)], fill=(38, 40, 32, 255))
    d.polygon([(1150, 1620), (W + 40, 1500), (W + 40, 1512), (1150, 1632)], fill=(98, 102, 70, 255))
    for fx, fy, sc in [(1210, 1572, 1.0), (1290, 1556, 0.86)]:
        d.ellipse([fx - int(19 * sc), fy - int(196 * sc), fx + int(19 * sc), fy - int(156 * sc)],
                  fill=(36, 31, 27, 250))
        d.ellipse([fx - int(13 * sc), fy - int(204 * sc), fx + int(11 * sc), fy - int(184 * sc)],
                  fill=(34, 29, 25, 250))
        d.polygon([(fx - int(32 * sc), fy - int(156 * sc)), (fx + int(32 * sc), fy - int(156 * sc)),
                   (fx + int(40 * sc), fy - int(26 * sc)), (fx - int(40 * sc), fy - int(26 * sc))],
                  fill=(52, 47, 41, 252))
        d.line([(fx - int(12 * sc), fy - int(26 * sc)), (fx - int(14 * sc), fy + int(6 * sc))],
               fill=(30, 27, 23, 255), width=max(4, int(8 * sc)))
        d.line([(fx + int(12 * sc), fy - int(26 * sc)), (fx + int(14 * sc), fy + int(6 * sc))],
               fill=(30, 27, 23, 255), width=max(4, int(8 * sc)))

    sp.caption(d, "长相思 · 吴山青", "〔宋〕林逋",
               ["吴山青，越山青，", "两岸青山相送迎。谁知离别情？",
                "君泪盈，妾泪盈，", "罗带同心结未成。江头潮已平。"],
               note="潮已平")
    sp.save(img, path)



def s11(path):
    """卜算子·送鲍浩然之浙东：水横如眼波，山聚如眉峰，行人往眉眼盈盈处。"""
    import random, math
    W, H = sp.W, sp.H
    img, d = sp.canvas((30, 36, 34))

    for i in range(70):
        t = i / 69
        d.rectangle([0, i * 20, W, i * 20 + 20],
                    fill=(int(36 + 66 * t), int(44 + 68 * t), int(40 + 52 * t), 255))
    for k in range(6):
        d.ellipse([900 - k * 60, 90 - k * 30, 1420 + k * 60, 600 + k * 50],
                  fill=(226, 228, 198, 8))

    hz = 640
    # 山：一道眉峰聚在右，一道淡在左
    def brow(x0, x1, top, amp, col, alpha=255):
        pts = [(x0, hz)]
        for i in range(61):
            t = i / 60
            x = x0 + (x1 - x0) * t
            y = top - amp * (0.5 + 0.5 * math.sin(math.pi * t * 1.0)) + 18 * math.sin(4.2 * math.pi * t)
            pts.append((x, y))
        pts.append((x1, hz))
        d.polygon(pts, fill=col + (alpha,))
    brow(560, 1440, 470, 70, (52, 68, 54))
    brow(800, 1440, 520, 46, (66, 84, 64))
    brow(-60, 620, 540, 34, (56, 72, 58))

    # 水：横横的眼波
    for i in range(70):
        t = i / 69
        d.rectangle([0, hz + i * 18, W, hz + i * 18 + 18],
                    fill=(int(38 + 20 * t), int(54 + 22 * t), int(48 + 18 * t), 255))
    rnd = random.Random(29)
    for k in range(34):
        y = hz + 26 + k * 40
        x0 = rnd.randint(80, 900)
        d.line([(x0, y), (x0 + rnd.randint(120, 320), y)], fill=(168, 190, 168, 18), width=3)
    # 山影
    d.ellipse([860, hz + 10, 1360, hz + 120], fill=(44, 62, 50, 40))

    # 岸：右下近岸，草与柳
    d.polygon([(0, 1500), (W, 1250), (W, H), (0, H)], fill=(62, 60, 44, 255))
    d.polygon([(0, 1500), (W, 1250), (W, 1264), (0, 1514)], fill=(104, 108, 74, 255))
    for k in range(120):
        x = rnd.randint(0, W)
        y = 1254 + (W - x) * 0.17 + rnd.randint(0, 14)
        d.line([(x, y), (x + rnd.randint(-5, 5), y - rnd.randint(8, 26))],
               fill=(120, 132, 86, rnd.randint(90, 160)), width=2)

    # 柳与桃：一枝春
    d.line([(60, 1520), (120, 1120), (196, 980)], fill=(60, 48, 36, 255), width=12)
    for k in range(14):
        x0 = 100 + k * 10; n = 90 + (k % 4) * 40
        d.line([(x0, 1040 + (k % 3) * 10), (x0 - (k - 7) * 5, 1040 + (k % 3) * 10 + n)],
               fill=(96, 118, 66, 110), width=2)
    d.line([(150, 1080), (250, 980), (330, 940)], fill=(66, 52, 38, 255), width=6)
    for k in range(8):
        bx = 200 + k * 18; by = 1010 - k * 10 + rnd.randint(-8, 8)
        d.line([(150 + (k - 2) * 12, 1080 - (k - 2) * 10), (bx, by)], fill=(66, 52, 38, 230), width=3)
        d.ellipse([bx - 13, by - 9, bx + 13, by + 9], fill=(208, 140, 130, rnd.randint(130, 190)))

    # 行人：一人往右去，背影，挑一小包
    px, py = 880, 1360
    d.ellipse([px - 116, py + 128, px + 130, py + 160], fill=(30, 28, 24, 130))
    d.ellipse([px - 21, py - 170, px + 21, py - 128], fill=(44, 38, 32, 252))
    d.polygon([(px - 34, py - 128), (px + 34, py - 128), (px + 42, py + 46), (px - 42, py + 46)],
              fill=(70, 62, 52, 252))
    d.polygon([(px - 42, py + 40), (px + 42, py + 40), (px + 52, py + 130), (px - 52, py + 130)],
              fill=(52, 46, 40, 252))
    d.line([(px - 34, py - 116), (px - 66, py - 40)], fill=(66, 58, 48, 250), width=12)
    d.line([(px + 34, py - 116), (px + 62, py - 46)], fill=(66, 58, 48, 250), width=12)
    d.ellipse([px + 50, py - 60, px + 84, py - 26], fill=(126, 98, 66, 250))   # 小包
    d.line([(px - 18, py + 128), (px - 26, py + 176)], fill=(32, 28, 24, 255), width=9)
    d.line([(px + 20, py + 128), (px + 28, py + 176)], fill=(32, 28, 24, 255), width=9)

    sp.caption(d, "卜算子 · 送鲍浩然之浙东", "〔宋〕王观",
               ["水是眼波横，山是眉峰聚。", "欲问行人去那边？眉眼盈盈处。",
                "才始送春归，又送君归去。", "若到江南赶上春，千万和春住。"],
               note="眉眼盈盈处")
    sp.save(img, path)



def s12(path):
    """清平乐·春归何处：空径无路，蔷薇一丛，黄鹂叫罢乘风飞过。"""
    import random, math
    W, H = sp.W, sp.H
    img, d = sp.canvas((36, 34, 30))

    # 春末天光：淡而不亮，右上微暖
    for i in range(70):
        t = i / 69
        d.rectangle([0, i * 20, W, i * 20 + 20],
                    fill=(int(40 + 48 * t), int(38 + 44 * t), int(32 + 30 * t), 255))
    for k in range(6):
        d.ellipse([860 - k * 60, 70 - k * 30, 1420 + k * 60, 600 + k * 52],
                  fill=(230, 220, 186, 7))

    # 远处一片空：只一条极淡的地平
    for i in range(18):
        d.rectangle([0, 552 + i * 6, W, 558 + i * 6], fill=(70, 66, 50, int(14 * i)))
    d.rectangle([0, 660, W, H], fill=(58, 54, 42, 255))

    # 「寂寞无行路」：地上没有路，只有些散落的石子与落瓣
    rnd = random.Random(41)
    for k in range(80):
        x = rnd.randint(420, 800); y = rnd.randint(960, 1580)
        s2 = rnd.randint(3, 6)
        d.ellipse([x, y, x + s2, y + int(s2 * 0.6)], fill=(128, 118, 96, rnd.randint(20, 60)))

    # 左：枯枝两三，春已去
    def limb(pts, w0, col=(48, 40, 32, 255)):
        for i in range(len(pts) - 1):
            d.line([pts[i], pts[i + 1]], fill=col, width=max(2, w0 - i * 2))
    limb([(60, 1560), (120, 1180), (196, 980), (260, 880)], 14)
    limb([(196, 980), (150, 880), (128, 800)], 6)
    limb([(196, 980), (280, 900), (360, 848)], 6)
    limb([(120, 1180), (58, 1080), (36, 1010)], 5)

    # 右：蔷薇一丛，开在春末
    rx = 980
    limb([(rx, 1560), (rx + 10, 1240), (rx - 10, 1020), (rx + 40, 900)], 10,
         col=(54, 46, 36, 255))
    limb([(rx + 6, 1240), (rx + 120, 1140), (rx + 210, 1108)], 6, col=(54, 46, 36, 255))
    limb([(rx + 2, 1080), (rx - 100, 1010), (rx - 170, 996)], 5, col=(54, 46, 36, 255))
    limb([(rx + 20, 980), (rx + 130, 950), (rx + 220, 946)], 5, col=(54, 46, 36, 255))
    for x, y in [(rx + 210, 1108), (rx + 150, 1128), (rx - 170, 996), (rx - 110, 1016),
                 (rx + 220, 946), (rx + 150, 962), (rx - 10, 1020), (rx + 60, 1000)]:
        for k in range(4):
            d.ellipse([x - 16 + k * 10, y - 4 + (k % 2) * 5, x + k * 10, y + 10 + (k % 2) * 5],
                      fill=(56, 74, 52, 185))
    for x, y in [(rx + 210, 1100), (rx - 168, 990), (rx + 220, 938), (rx + 40, 916),
                 (rx + 130, 1104), (rx + 160, 958)]:
        s2 = 11
        for a2 in range(5):
            ang = -2.4 + a2 * 1.26
            px2 = x + math.cos(ang) * s2 * 0.62; py2 = y + math.sin(ang) * s2 * 0.58
            d.ellipse([px2 - 6, py2 - 5, px2 + 6, py2 + 5], fill=(212, 162, 180, 236))
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(236, 210, 182, 240))

    # 黄鹂：一只，乘风向蔷薇那边去
    bx, by = 918, 934
    d.ellipse([bx - 18, by - 10, bx + 16, by + 10], fill=(196, 160, 58, 250))
    d.ellipse([bx + 12, by - 16, bx + 30, by + 2], fill=(204, 168, 64, 250))
    d.polygon([(bx + 28, by - 8), (bx + 42, by - 3), (bx + 28, by + 4)], fill=(84, 62, 28, 240))
    d.ellipse([bx + 20, by - 12, bx + 25, by - 7], fill=(28, 24, 20, 250))
    d.polygon([(bx - 6, by - 6), (bx - 46, by - 40), (bx - 24, by - 2)], fill=(170, 136, 46, 244))
    d.polygon([(bx - 4, by + 2), (bx - 40, by + 26), (bx - 20, by + 4)], fill=(160, 128, 44, 236))
    d.line([(bx - 20, by + 8), (bx - 42, by + 18)], fill=(112, 86, 36, 240), width=3)
    # 风：几道斜线
    for k in range(5):
        d.line([(bx - 120 + k * 14, by - 40 - k * 12), (bx - 60 + k * 12, by - 62 - k * 12)],
               fill=(206, 200, 170, 40), width=2)

    sp.caption(d, "清平乐 · 春归何处", "〔宋〕黄庭坚",
               ["春归何处？寂寞无行路。", "若有人知春去处，唤取归来同住。",
                "春无踪迹谁知？除非问取黄鹂。", "百啭无人能解，因风飞过蔷薇。"],
               note="飞过蔷薇")
    sp.save(img, path)



def s13(path):
    """阳关曲·中秋月：暮云收尽，银河无声，玉盘转上，一人仰看。"""
    import random
    W, H = sp.W, sp.H
    img, d = sp.canvas((12, 16, 24))

    for i in range(70):
        t = i / 69
        d.rectangle([0, i * 20, W, i * 20 + 20],
                    fill=(int(12 + 14 * t), int(16 + 18 * t), int(26 + 22 * t), 255))

    # 暮云收尽：西边只剩几条残云
    for k in range(9):
        y = 380 + k * 26
        d.ellipse([-80 + k * 40, y, 700 - k * 30, y + 24], fill=(34, 38, 44, 150 - k * 14))
    for k in range(5):
        d.ellipse([820 + k * 40, 430 + k * 14, 1440 - k * 20, 470 + k * 14], fill=(34, 38, 44, 110))

    # 月：玉盘，转上来
    mx, my, mr = 966, 468, 108
    for k in range(9):
        d.ellipse([mx - mr - k * 26, my - mr - k * 26, mx + mr + k * 26, my + mr + k * 26],
                  fill=(226, 220, 190, 8))
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(238, 232, 206, 250))
    for (cx, cy, r) in [(mx - 34, my - 24, 26), (mx + 30, my + 18, 20), (mx - 8, my + 44, 14)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 208, 182, 235))

    # 银河：一条极淡的斜带，无声
    import math
    for k in range(24):
        t = k / 23
        x = 180 + t * 900
        y = 128 + t * 26 + math.sin(t * 4) * 12
        d.ellipse([x - 120, y - 16, x + 120, y + 16], fill=(196, 204, 216, 8))
    for k in range(120):
        x = 160 + random.Random(k).randint(0, 960)
        y = 96 + random.Random(k + 90).randint(0, 70)
        s2 = random.Random(k + 7).randint(1, 2)
        d.ellipse([x, y, x + s2, y + s2], fill=(226, 230, 226, random.Random(k + 3).randint(60, 170)))

    # 夜色里的地：一层远树、一道坡
    for k in range(16):
        x = -20 + k * 96
        d.ellipse([x, 1260, x + 130, 1340], fill=(10, 14, 20, 210))
    d.rectangle([0, 1330, W, H], fill=(14, 18, 24, 255))
    d.polygon([(0, 1420), (W, 1330), (W, H), (0, H)], fill=(18, 22, 28, 255))

    # 月光的冷：地上一条淡影
    d.polygon([(mx - 60, 1336), (mx + 60, 1336), (mx + 230, H), (mx - 230, H)],
              fill=(196, 200, 190, 14))

    # 人：一人仰看，背影小小
    px, py = 700, 1520
    d.ellipse([px - 19, py - 232, px + 19, py - 194], fill=(6, 8, 12, 255))
    d.ellipse([px - 25, py - 200, px + 25, py - 150], fill=(8, 10, 14, 255))
    d.polygon([(px - 34, py - 150), (px + 34, py - 150), (px + 44, py - 20), (px - 44, py - 20)],
              fill=(10, 13, 18, 255))
    d.polygon([(px - 44, py - 26), (px + 44, py - 26), (px + 56, py + 34), (px - 56, py + 34)],
              fill=(8, 11, 16, 255))
    d.line([(px - 14, py + 32), (px - 18, py + 62)], fill=(6, 8, 12, 255), width=8)
    d.line([(px + 14, py + 32), (px + 18, py + 62)], fill=(6, 8, 12, 255), width=8)

    sp.caption(d, "阳关曲 · 中秋月", "〔宋〕苏轼",
               ["暮云收尽溢清寒，银汉无声转玉盘。", "此生此夜不长好，明月明年何处看。"],
               note="明月明年何处看")
    sp.save(img, path)



def s14(path):
    """鹧鸪天·代人赋：晚日寒鸦、柳塘新绿、小红楼阑干、远山遮断。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((236, 224, 200))

    for i in range(74):
        t = i / 73
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(246 - 54 * t), int(230 - 52 * t), int(200 - 46 * t), 255))

    # 远山：两重，把「山遮断」写出来
    d.polygon([(0, 690), (210, 552), (440, 658), (700, 516), (980, 640), (1230, 566), (W, 656), (W, 860), (0, 860)],
              fill=(102, 114, 112, 128))
    d.polygon([(0, 792), (250, 692), (530, 770), (830, 700), (1110, 786), (W, 726), (W, 900), (0, 900)],
              fill=(74, 86, 86, 180))

    # 晚日
    sx, sy, sr = 1000, 292, 88
    for k in range(7):
        d.ellipse([sx - sr - k * 22, sy - sr - k * 22, sx + sr + k * 22, sy + sr + k * 22],
                  fill=(226, 178, 132, 12))
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(232, 186, 138, 246))

    # 寒鸦三只：两笔长翼带身
    for (bx, by, sc) in [(262, 392, 1.0), (372, 336, .74), (452, 396, .58)]:
        q = 13 * sc
        d.line([(bx - q, by - q * .5), (bx, by + q * .12)], fill=(32, 32, 30, 255), width=max(2, int(3 * sc)))
        d.line([(bx + q, by - q * .58), (bx, by + q * .12)], fill=(32, 32, 30, 255), width=max(2, int(3 * sc)))
        d.ellipse([bx - 3, by, bx + 3, by + 7], fill=(32, 32, 30, 255))

    # 岸与塘
    d.rectangle([0, 1016, W, 1310], fill=(150, 162, 150, 255))
    for k in range(10):
        d.line([(0, 1034 + k * 27), (W, 1024 + k * 27)], fill=(172, 182, 170, 78), width=3)
    # 倒影（山与日）
    for k in range(22):
        d.line([(0, 1046 + k * 12), (W, 1042 + k * 12)], fill=(96, 108, 104, 16), width=8)

    # 柳：主干斜出，枝条自高处垂落成弧
    lx, ly = 170, 700
    d.line([(lx + 18, ly), (lx - 4, 1014)], fill=(56, 60, 46, 255), width=20)
    d.line([(lx + 10, ly + 10), (lx + 92, ly + 96)], fill=(56, 60, 46, 255), width=12)
    d.line([(lx + 2, ly + 40), (lx - 76, ly + 140)], fill=(56, 60, 46, 255), width=10)
    import math
    for j in range(9):
        ax = lx - 78 + j * 20
        ay = ly + 30 + (j % 3) * 46
        L = 190 + (j % 4) * 40
        for st in range(14):
            t = st / 13
            d.ellipse([ax + math.sin(t * 3.0) * 12 - 4, ay + t * L, ax + math.sin(t * 3.0) * 12 + 4, ay + t * L + 12],
                      fill=(104, 126, 68, 190))
        d.arc([ax - 34, ay + L - 40, ax + 34, ay + L + 26], 210, 330, fill=(104, 126, 68, 150), width=3)

    # 小红楼：一座两层小楼，立在水岸边
    bx0, bx1, by0, by1 = 812, 1136, 962, 1300
    d.rectangle([bx0, by0, bx1, by1], fill=(164, 78, 56, 255))
    d.polygon([(bx0 - 30, by0), (bx1 + 30, by0), (bx1 + 6, by0 - 52), (bx0 - 6, by0 - 52)],
              fill=(110, 50, 38, 255))
    d.rectangle([bx0 + 42, by0 + 44, bx1 - 42, by0 + 196], fill=(226, 204, 168, 244))
    for k in range(3):
        d.line([(bx0 + 42 + k * 68, by0 + 44), (bx0 + 42 + k * 68, by0 + 196)], fill=(126, 58, 42, 255), width=4)
    d.line([(bx0 + 42, by0 + 120), (bx1 - 42, by0 + 120)], fill=(126, 58, 42, 255), width=4)
    # 阑干：楼前临水一面
    ry = 1216
    d.line([(bx0 - 14, ry), (bx1 + 14, ry)], fill=(92, 40, 30, 255), width=8)
    for k in range(10):
        x = bx0 - 8 + k * 38
        d.line([(x, ry), (x, ry + 84)], fill=(92, 40, 30, 255), width=6)
    d.line([(bx0 - 14, ry + 84), (bx1 + 14, ry + 84)], fill=(92, 40, 30, 255), width=6)

    # 倚阑人：侧背，单手扶栏，一直望山
    px, py = 900, 1212
    d.ellipse([px - 17, py - 196, px + 17, py - 162], fill=(42, 32, 34, 255))
    d.ellipse([px - 19, py - 170, px + 19, py - 152], fill=(28, 22, 24, 255))
    d.polygon([(px - 26, py - 162), (px + 26, py - 162), (px + 34, py - 46), (px - 34, py - 46)],
              fill=(204, 196, 184, 255))
    d.polygon([(px - 34, py - 64), (px + 34, py - 64), (px + 44, py + 8), (px - 44, py + 8)],
              fill=(182, 174, 164, 255))
    d.line([(px + 22, py - 108), (px + 52, py - 6)], fill=(214, 206, 194, 255), width=9)

    # 前景地：几丛草、两块石头
    d.rectangle([0, 1310, W, H], fill=(186, 172, 144, 255))
    import random as _r
    for k in range(26):
        gx = _r.Random(k).randint(20, 1300)
        gy = 1400 + _r.Random(k + 5).randint(0, 300)
        for q in range(3):
            d.line([(gx, gy), (gx + (q - 1) * 7, gy - 22 - q % 2 * 8)], fill=(150, 142, 112, 150), width=3)
    for (ex, ey, er) in [(300, 1560, 34), (980, 1660, 26)]:
        d.ellipse([ex - er, ey - er * 0.6, ex + er, ey + er * 0.5], fill=(160, 148, 122, 255))
        d.line([(ex - er, ey + er * 0.1), (ex + er * .6, ey - er * .1)], fill=(136, 126, 102, 200), width=3)

    sp.caption(d, "鹧鸪天 · 代人赋", "〔宋〕辛弃疾",
               ["晚日寒鸦一片愁，柳塘新绿却温柔。", "若教眼底无离恨，不信人间有白头。",
                "肠已断，泪难收，相思重上小红楼。", "情知已被山遮断，频倚阑干不自由。"],
               ink=(48, 42, 38), sub=(96, 86, 76), rule=(150, 106, 52),
               note="情知已被山遮断")
    sp.save(img, path)



def s15(path):
    """清平乐·检校山园书所见：松竹连云、山园梨枣、儿童举竿、老夫静看。"""
    import math, random
    W, H = sp.W, sp.H
    img, d = sp.canvas((222, 224, 208))

    for i in range(74):
        t = i / 73
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(230 - 44 * t), int(232 - 42 * t), int(214 - 40 * t), 255))

    # 连云
    d.polygon([(0, 770), (250, 640), (520, 730), (800, 610), (1080, 730), (W, 650), (W, 900), (0, 900)],
              fill=(152, 160, 144, 116))
    for k in range(6):
        d.ellipse([k * 250 - 60, 566 + (k % 3) * 28, k * 250 + 160, 632 + (k % 3) * 28],
                  fill=(210, 214, 202, 140))

    # 松：一干斜上，针簇向下扇形
    sx, sy = 236, 600
    d.line([(sx + 30, sy + 60), (sx - 6, 1000)], fill=(52, 56, 44, 255), width=26)
    branches = [(-96, 168, 70), (88, 130, 62), (-40, 300, 96), (112, 320, 74), (10, 430, 84)]
    for (dx, dy, r) in branches:
        bx, by = sx + dx, sy + dy
        d.line([(sx + 14, sy + dy - 20), (bx, by)], fill=(52, 56, 44, 255), width=9)
        for k in range(26):
            ang2 = math.pi * (.12 + .76 * (k / 25))
            ex = bx + math.cos(ang2) * r * .9
            ey = by + math.sin(ang2) * r * .55
            d.line([(bx, by), (ex, ey)], fill=(66, 82, 54, 200), width=3)

    # 竹：三竿，上端叶簇，竿上有节无横档
    for j, (px, top) in enumerate([(452, 540), (520, 596), (586, 566)]):
        d.line([(px, top), (px + 10, 1000)], fill=(78, 92, 56, 255), width=10)
        for seg in range(1, 6):
            ny = top + seg * 72
            d.ellipse([px + seg * 1.2 - 7, ny - 3, px + seg * 1.2 + 7, ny + 3], fill=(56, 68, 42, 255))
        for lf in range(7):
            yy = top + 16 + lf * 22
            ln = 56 - lf * 5
            for sgn in (-1, 1):
                if random.Random(j * 7 + lf + sgn).randint(0, 3) == 0:
                    continue
                d.line([(px + 4, yy), (px + 4 + sgn * ln, yy - 18 - lf * 2)],
                       fill=(100, 116, 66, 200), width=4)

    # 山园地面
    d.polygon([(0, 1014), (W, 964), (W, H), (0, H)], fill=(188, 180, 150, 255))
    d.polygon([(0, 1124), (W, 1084), (W, H), (0, H)], fill=(176, 168, 138, 255))

    # 梨枣两株：冠小而成团，果落在冠内
    for (tx, ty, col) in [(906, 980, (204, 176, 86)), (1140, 1010, (158, 64, 54))]:
        d.line([(tx, ty), (tx, 1200)], fill=(72, 58, 42, 255), width=16)
        d.line([(tx, ty + 60), (tx - 56, ty + 128)], fill=(72, 58, 42, 255), width=9)
        d.line([(tx, ty + 60), (tx + 58, ty + 132)], fill=(72, 58, 42, 255), width=9)
        ccx, ccy, cr = tx, ty - 70, 96
        for k in range(7):
            ang = k * 0.9
            ox = ccx + math.cos(ang) * cr * .42
            oy = ccy + math.sin(ang) * cr * .34
            d.ellipse([ox - cr * .66, oy - cr * .5, ox + cr * .66, oy + cr * .5], fill=(94, 108, 64, 176))
        for k in range(8):
            ang2 = k * 0.78
            fx = ccx + math.cos(ang2) * cr * .52
            fy = ccy + math.sin(ang2) * cr * .38
            r = 10
            d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col + (238,))

    # 儿童：举竿侧背
    cx, cy = 690, 1180
    d.ellipse([cx - 21, cy - 252, cx + 21, cy - 212], fill=(44, 36, 30, 255))
    d.ellipse([cx - 29, cy - 240, cx + 29, cy - 200], fill=(38, 30, 26, 255))
    d.polygon([(cx - 27, cy - 210), (cx + 27, cy - 210), (cx + 35, cy - 96), (cx - 35, cy - 96)],
              fill=(220, 206, 180, 255))
    d.polygon([(cx - 35, cy - 112), (cx + 35, cy - 112), (cx + 44, cy - 34), (cx - 44, cy - 34)],
              fill=(192, 178, 150, 255))
    d.line([(cx - 20, cy - 34), (cx - 26, cy + 8)], fill=(62, 52, 42, 255), width=7)
    d.line([(cx + 20, cy - 34), (cx + 27, cy + 8)], fill=(62, 52, 42, 255), width=7)
    d.line([(cx + 26, cy - 150), (cx + 118, cy - 216)], fill=(214, 198, 172, 255), width=9)
    d.line([(cx + 20, cy - 250), (cx + 236, cy - 402)], fill=(146, 118, 78, 255), width=7)

    # 老夫：白头，拄杖，背面远立
    ox, oy = 486, 1140
    d.ellipse([ox - 18, oy - 240, ox + 18, oy - 204], fill=(54, 46, 40, 255))
    d.ellipse([ox - 23, oy - 252, ox + 23, oy - 232], fill=(240, 236, 226, 255))
    d.polygon([(ox - 30, oy - 204), (ox + 30, oy - 204), (ox + 40, oy - 44), (ox - 40, oy - 44)],
              fill=(150, 142, 132, 255))
    d.polygon([(ox - 40, oy - 60), (ox + 40, oy - 60), (ox + 50, oy + 12), (ox - 50, oy + 12)],
              fill=(128, 120, 110, 255))
    d.line([(ox - 6, oy - 208), (ox - 40, oy - 214)], fill=(150, 142, 132, 255), width=8)
    d.line([(ox + 34, oy - 158), (ox + 66, oy + 20)], fill=(96, 82, 60, 255), width=7)

    sp.caption(d, "清平乐 · 检校山园书所见", "〔宋〕辛弃疾",
               ["连云松竹，万事从今足。", "拄杖东家分社肉，白酒床头初熟。",
                "西风梨枣山园，儿童偷把长竿。", "莫遣旁人惊去，老夫静处闲看。"],
               ink=(46, 42, 36), sub=(98, 90, 78), rule=(150, 106, 52),
               note="老夫静处闲看")
    sp.save(img, path)



def s16(path):
    """西江月·遣兴：松边醉倒——只画松、倒壶、酒渍与满地松针，人留在画外。"""
    import math, random
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 218, 196))

    for i in range(74):
        t = i / 73
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(240 - 54 * t), int(232 - 52 * t), int(208 - 48 * t), 255))

    # 远坡、地面
    d.polygon([(0, 1000), (W, 950), (W, 1110), (0, 1110)], fill=(176, 170, 144, 108))
    d.polygon([(0, 1084), (W, 1044), (W, H), (0, H)], fill=(192, 182, 152, 255))
    d.polygon([(0, 1240), (W, 1200), (W, H), (0, H)], fill=(180, 170, 142, 255))

    # 松：一干斜出，树干上细枝成簇
    base, top = (322, 1440), (600, 566)
    d.line([base, top], fill=(56, 50, 40, 255), width=74)
    for k in range(15):
        t = k / 14
        x = base[0] + (top[0] - base[0]) * t
        y = base[1] + (top[1] - base[1]) * t
        d.arc([x - 26, y - 14, x + 26, y + 24], 195, 345, fill=(34, 30, 24, 165), width=5)
    # 枝：左右交错，末端针簇（下垂式）
    for (tt, sgn, ln, r) in [(.20, -1, 150, 62), (.34, 1, 190, 72), (.50, -1, 140, 58), (.66, 1, 158, 64), (.82, -1, 112, 46)]:
        bx = base[0] + (top[0] - base[0]) * tt
        by = base[1] + (top[1] - base[1]) * tt
        tipx, tipy = bx + sgn * ln, by - ln * .45
        d.line([(bx, by), (tipx, tipy)], fill=(56, 50, 40, 255), width=10)
        for k in range(34):
            spread = .62
            ang = (math.pi * (.5 - spread / 2 + spread * (k / 33))) if sgn > 0 else (math.pi * (.5 + spread / 2 - spread * (k / 33)))
            ln2 = r * (1.0 + .35 * math.sin(k))
            d.line([(tipx, tipy), (tipx + math.cos(ang) * ln2 * sgn, tipy + math.sin(ang) * ln2 * .55)],
                   fill=(74, 90, 60, 185), width=3)

    # 树根：根盘与接触影
    d.ellipse([250, 1386, 420, 1432], fill=(120, 112, 90, 90))
    for dx in (-40, -10, 22, 50):
        d.line([(322 + dx, 1436), (322 + dx * 2.4, 1442)], fill=(56, 50, 40, 220), width=9)

    # 松针满地
    for k in range(46):
        r2 = random.Random(k)
        lx = r2.randint(90, 1260)
        ly = r2.randint(1230, 1520)
        d.line([(lx, ly), (lx + r2.randint(-18, 18), ly + 13)], fill=(100, 108, 80, 120), width=3)

    # 倒着的酒壶：侧卧，壶口朝外，酒渍一摊
    gx, gy = 800, 1330
    # 壶身侧卧：一大一小两球，颈与嘴朝右
    d.ellipse([gx - 96, gy - 52, gx + 44, gy + 42], fill=(120, 100, 72, 255))
    d.ellipse([gx - 124, gy - 26, gx - 52, gy + 36], fill=(112, 94, 66, 255))
    d.polygon([(gx + 20, gy - 40), (gx + 74, gy - 30), (gx + 74, gy - 4), (gx + 18, gy + 2)],
              fill=(150, 126, 92, 255))
    d.line([(gx + 62, gy - 28), (gx + 88, gy - 34)], fill=(96, 80, 56, 255), width=7)
    # 壶盖与嘴斜落
    d.ellipse([gx + 44, gy - 40, gx + 80, gy - 10], fill=(104, 86, 60, 255))
    # 酒渍
    d.ellipse([gx + 20, gy + 26, gx + 240, gy + 84], fill=(134, 116, 84, 62))
    d.ellipse([gx + 90, gy + 44, gx + 160, gy + 66], fill=(120, 102, 74, 70))
    # 一条散开的腰带
    d.line([(gx - 150, gy + 96), (gx - 20, gy + 82)], fill=(150, 138, 118, 200), width=9)
    d.line([(gx - 20, gy + 82), (gx + 40, gy + 110)], fill=(150, 138, 118, 190), width=8)

    sp.caption(d, "西江月 · 遣兴", "〔宋〕辛弃疾",
               ["醉里且贪欢笑，要愁那得工夫。", "近来始觉古人书，信着全无是处。",
                "昨夜松边醉倒，问松我醉何如。", "只疑松动要来扶，以手推松曰去。"],
               ink=(44, 40, 34), sub=(98, 90, 78), rule=(150, 106, 52),
               note="以手推松曰去")
    sp.save(img, path)



def s17(path):
    """临江仙·探梅：江村、一枝先破、竹根流水带溪云、归路月黄昏。"""
    import math, random
    W, H = sp.W, sp.H
    img, d = sp.canvas((230, 224, 208))

    for i in range(76):
        t = i / 75
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(246 - 58 * t), int(238 - 60 * t), int(222 - 58 * t), 255))

    # 远山
    d.polygon([(0, 744), (300, 662), (620, 732), (900, 652), (W, 722), (W, 830), (0, 830)],
              fill=(176, 174, 156, 116))

    # 对岸江村：小屋三间，立在远远的水线上
    for (vx, vw, vh) in [(286, 150, 62), (452, 118, 52), (588, 138, 58)]:
        d.rectangle([vx, 842, vx + vw, 900], fill=(206, 198, 178, 255))
        d.polygon([(vx - 12, 846), (vx + vw + 12, 846), (vx + vw * .68, 796), (vx + vw * .24, 796)],
                  fill=(104, 100, 90, 255))
        d.rectangle([vx + vw * .44, 862, vx + vw * .56, 900], fill=(94, 90, 82, 210))

    # 水面
    d.polygon([(0, 900), (W, 900), (W, 1270), (0, 1270)], fill=(198, 202, 194, 255))
    for k in range(10):
        d.line([(0, 912 + k * 34), (W, 906 + k * 34)], fill=(216, 218, 208, 110), width=4)
    for k in range(4):
        d.ellipse([740 + k * 120, 926 + (k % 2) * 28, 1000 + k * 120, 976 + (k % 2) * 28],
                  fill=(230, 226, 210, 140))

    # 近岸：一个缓坡，不是陡坎
    d.ellipse([560, 1064, 1560, 1520], fill=(198, 190, 164, 255))
    d.ellipse([600, 1140, 1560, 1620], fill=(188, 180, 154, 255))
    d.polygon([(0, 1254), (W, 1254), (W, H), (0, H)], fill=(194, 186, 160, 255))

    # 竹根：一丛矮竹，贴着水边
    for j, (bx, top, lean) in enumerate([(120, 1056, 8), (176, 1016, 4), (232, 1076, 10), (286, 1036, 6)]):
        d.line([(bx, top), (bx + lean * 3, 1272)], fill=(96, 108, 68, 255), width=12)
        for seg in range(2, 6):
            ny = top + seg * 52
            d.ellipse([bx + lean * seg - 8, ny - 3, bx + lean * seg + 8, ny + 4], fill=(74, 86, 52, 255))
        for lf in range(4):
            yy = top + 20 + lf * 34
            for sgn in (-1, 1):
                if random.Random(j * 9 + lf + sgn).randint(0, 2):
                    continue
                d.line([(bx + 3, yy), (bx + 3 + sgn * (58 - lf * 6), yy - 22 - lf * 3)],
                       fill=(110, 124, 74, 205), width=4)

    # 一枝梅：从坡上斜出，白花数点
    mcol = (70, 62, 52, 255)
    d.line([(1150, 1196), (1006, 1022)], fill=mcol, width=19)
    d.line([(1064, 1090), (920, 1006)], fill=mcol, width=11)
    d.line([(1046, 1064), (1066, 900)], fill=mcol, width=9)
    d.line([(1066, 900), (1052, 828)], fill=mcol, width=5)
    d.line([(920, 1006), (846, 1032)], fill=mcol, width=6)
    for (bx, by) in [(1038, 984), (982, 1046), (928, 992), (1062, 872), (1054, 820), (846, 1036), (900, 1002)]:
        for k in range(5):
            ang = k * 2 * math.pi / 5
            d.ellipse([bx + math.cos(ang) * 9 - 8, by + math.sin(ang) * 9 - 8,
                       bx + math.cos(ang) * 9 + 8, by + math.sin(ang) * 9 + 8],
                      fill=(248, 246, 238, 252))
        d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(176, 130, 84, 240))

    # 归人：极小，拄杖走在坡下
    px, py = 420, 1290
    d.ellipse([px - 12, py - 124, px + 12, py - 100], fill=(48, 44, 40, 255))
    d.polygon([(px - 18, py - 100), (px + 18, py - 100), (px + 26, py - 6), (px - 26, py - 6)],
              fill=(120, 114, 106, 255))
    d.line([(px - 4, py - 6), (px - 12, py + 26)], fill=(70, 64, 58, 255), width=6)
    d.line([(px + 4, py - 6), (px + 14, py + 26)], fill=(70, 64, 58, 255), width=6)
    d.line([(px + 22, py - 60), (px + 52, py + 30)], fill=(96, 82, 60, 255), width=5)

    # 月：黄昏里一点
    d.ellipse([1150, 556, 1230, 636], fill=(240, 234, 214, 185))

    sp.caption(d, "临江仙 · 探梅", "〔宋〕辛弃疾",
               ["老去惜花心已懒，爱梅犹绕江村。", "一枝先破玉溪春。更无花态度，全有雪精神。",
                "剩向空山餐秀色，为渠著句清新。", "竹根流水带溪云。醉中浑不记，归路月黄昏。"],
               ink=(46, 42, 36), sub=(98, 90, 78), rule=(150, 106, 52),
               note="全有雪精神")
    sp.save(img, path)



def s18(path):
    """鹊桥仙·己酉山行书所见：松冈、怪石飞泉、灯火门前、千顷稻花。"""
    import math, random
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 222, 204))

    # 暮色：上灰蓝，下暖
    for i in range(76):
        t = i / 75
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(206 - 40 * t), int(208 - 42 * t), int(204 - 40 * t), 255))

    # 远山
    d.polygon([(0, 780), (280, 690), (560, 770), (860, 676), (1150, 762), (W, 700), (W, 860), (0, 860)],
              fill=(126, 134, 128, 120))

    # 松冈：左半边一道山脊，松几株
    d.polygon([(0, 1500), (0, 900), (240, 840), (520, 900), (640, 1010), (700, 1500)],
              fill=(146, 148, 126, 255))
    for (sx, sy, sc) in [(150, 880, 1.0), (320, 856, .86), (470, 900, .72)]:
        d.line([(sx, sy), (sx - 6, sy + 92 * sc)], fill=(74, 70, 56, 255), width=int(14 * sc))
        for lv in range(4):
            w2 = (78 - lv * 15) * sc
            yy = sy - 26 * sc + lv * 40 * sc
            d.polygon([(sx - w2, yy + 22 * sc), (sx + w2, yy + 22 * sc), (sx, yy - 34 * sc)],
                      fill=(84, 96, 64, 210 - lv * 12))
            d.line([(sx - w2, yy + 22 * sc), (sx + w2, yy + 22 * sc)], fill=(66, 78, 52, 190), width=3)

    # 怪石：水边一块奇石
    d.polygon([(560, 1090), (640, 960), (720, 990), (770, 1096), (660, 1120)],
              fill=(92, 92, 84, 255))
    d.polygon([(640, 960), (700, 1010), (668, 1052), (612, 1022)], fill=(112, 112, 102, 220))

    # 飞泉：自右上落下，白线几道
    d.polygon([(796, 900), (884, 900), (856, 1156), (812, 1158)], fill=(240, 242, 238, 120))
    d.polygon([(818, 900), (856, 900), (838, 1142), (824, 1144)], fill=(248, 250, 247, 150))
    for k in range(9):
        d.line([(802 + k * 10, 906), (814 + k * 6, 1128)], fill=(236, 240, 236, 80), width=2)
    # 溅起的水雾
    for k in range(6):
        d.ellipse([790 + k * 22, 1120 + (k % 2) * 12, 830 + k * 22, 1148 + (k % 2) * 12],
                  fill=(232, 236, 230, 26))
    d.ellipse([780, 1116, 920, 1174], fill=(226, 230, 224, 110))
    d.ellipse([806, 1146, 890, 1200], fill=(214, 220, 214, 130))

    # 稻田：千顷，横作条垄，稻花细点
    d.polygon([(0, 1290), (W, 1240), (W, H), (0, H)], fill=(196, 188, 154, 255))
    d.polygon([(0, 1380), (W, 1330), (W, H), (0, H)], fill=(186, 178, 146, 255))
    for row in range(4):
        y = 1336 + row * 58
        d.line([(0, y), (W, y - 20)], fill=(158, 152, 120, 120), width=4)
        for k in range(42):
            px = 20 + k * 34 + (row % 2) * 17 + int(10 * math.sin(k))
            d.line([(px, y - 2), (px + 4, y - 30)], fill=(168, 174, 128, 190), width=3)
            d.ellipse([px + 2, y - 36, px + 10, y - 28], fill=(230, 218, 158, 210))

    # 村：东家西家，灯火门前
    d.polygon([(620, 1240), (W, 1200), (W, 1300), (620, 1300)], fill=(198, 190, 160, 255))
    for (bx, bw, bh, lit) in [(880, 150, 84, True), (1070, 128, 72, True), (1230, 140, 78, False)]:
        d.rectangle([bx, 1118, bx + bw, 1118 + bh], fill=(186, 178, 158, 255))
        d.polygon([(bx - 14, 1120), (bx + bw + 14, 1120), (bx + bw * .7, 1074), (bx + bw * .26, 1074)],
                  fill=(96, 90, 78, 255))
        if lit:
            d.rectangle([bx + bw * .38, 1136, bx + bw * .62, 1174], fill=(238, 206, 132, 250))
            d.ellipse([bx + bw * .16, 1132, bx + bw * .84, 1188], fill=(240, 208, 132, 40))

    # 门前笑语：几点人影
    for (hx2, scale) in [(952, 1.0), (1006, .86), (1166, .92), (1210, .8)]:
        d.ellipse([hx2 - 7 * scale, 1236 - 52 * scale, hx2 + 7 * scale, 1236 - 34 * scale], fill=(70, 62, 54, 255))
        d.polygon([(hx2 - 11 * scale, 1236 - 34 * scale), (hx2 + 11 * scale, 1236 - 34 * scale),
                   (hx2 + 14 * scale, 1236), (hx2 - 14 * scale, 1236)], fill=(92, 82, 72, 255))

    # 灯笼两点
    for lx in (918, 1108):
        d.ellipse([lx - 9, 1104, lx + 9, 1122], fill=(226, 148, 96, 240))

    sp.caption(d, "鹊桥仙 · 己酉山行书所见", "〔宋〕辛弃疾",
               ["松冈避暑，茅檐避雨，闲去闲来几度。", "醉扶怪石看飞泉，又却是、前回醒处。",
                "东家娶妇，西家归女，灯火门前笑语。", "酿成千顷稻花香，夜夜费、一天风露。"],
               ink=(46, 42, 36), sub=(98, 90, 78), rule=(150, 106, 52),
               note="酿成千顷稻花香")
    sp.save(img, path)



def s19(path):
    """西江月·夜行黄沙道中：月惊鹊、稻花、星雨、社林茅店、溪桥。"""
    import math, random
    W, H = sp.W, sp.H
    img, d = sp.canvas((16, 22, 34))

    # 夜空：上深下略浅
    for i in range(76):
        t = i / 75
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(14 + 26 * t), int(20 + 30 * t), int(34 + 30 * t), 255))

    # 月
    mx, my, mr = 980, 336, 96
    for k in range(7):
        d.ellipse([mx - mr - k * 26, my - mr - k * 26, mx + mr + k * 26, my + mr + k * 26],
                  fill=(226, 226, 200, 8))
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(240, 236, 210, 244))

    # 七八个星
    for (sxx, syy) in [(180, 420), (300, 350), (430, 470), (620, 300), (700, 430), (1180, 470), (1250, 360), (860, 250)]:
        d.ellipse([sxx - 3, syy - 3, sxx + 3, syy + 3], fill=(232, 232, 214, 210))

    # 远山：暗影
    d.polygon([(0, 900), (260, 800), (540, 880), (860, 790), (1180, 870), (W, 800), (W, 1010), (0, 1010)],
              fill=(28, 38, 44, 255))
    # 两三点雨：山前斜线
    for (rx, ry) in [(760, 860), (812, 900), (872, 872)]:
        d.line([(rx, ry), (rx - 18, ry + 44)], fill=(206, 216, 214, 130), width=4)

    # 稻花田：一大片，垄上泛光
    d.polygon([(0, 1000), (W, 990), (W, 1290), (0, 1320)], fill=(52, 60, 48, 255))
    for row in range(7):
        y = 1010 + row * 44
        d.line([(0, y), (W, y - 8)], fill=(96, 104, 72, 120), width=4)
        rnd = random.Random(row * 13)
        for k in range(56):
            px = 8 + k * 24 + (row % 2) * 11 + rnd.randint(-5, 5)
            hh = 22 + rnd.randint(-6, 10)
            d.line([(px, y - 2), (px + rnd.randint(-4, 4), y - hh)], fill=(118, 126, 76, 150), width=3)
            if k % 3 != 1:
                d.ellipse([px - 2, y - hh - 8, px + 6, y - hh], fill=(224, 214, 164, 200))

    # 枝：自左上横出，喜鹊立在枝头
    mcol = (20, 20, 22, 255)
    d.line([(W + 20, 452), (880, 520)], fill=mcol, width=13)
    d.line([(1080, 476), (1010, 402)], fill=mcol, width=8)
    d.line([(968, 500), (900, 430)], fill=mcol, width=7)
    # 鹊：身与长尾，侧立
    qx, qy = 886, 500
    d.ellipse([qx - 13, qy - 30, qx + 13, qy - 4], fill=mcol)            # 身
    d.ellipse([qx + 8, qy - 40, qx + 24, qy - 24], fill=mcol)            # 头
    d.line([(qx + 24, qy - 34), (qx + 38, qy - 32)], fill=mcol, width=4) # 喙
    d.polygon([(qx - 10, qy - 10), (qx - 54, qy + 16), (qx - 46, qy + 26), (qx - 4, qy - 2)], fill=mcol)  # 尾
    d.line([(qx - 2, qy - 4), (qx - 4, qy + 2)], fill=mcol, width=4)      # 足

    # 社林：右侧一片深树
    for k in range(6):
        d.ellipse([980 + k * 70, 1000 + (k % 3) * 26, 1120 + k * 70, 1130 + (k % 3) * 26],
                  fill=(26, 34, 36, 255))
    # 茅店：低矮一间，一点灯
    bx, by, bw2, bh2 = 1054, 1100, 132, 86
    d.rectangle([bx, by, bx + bw2, by + bh2], fill=(58, 52, 46, 255))
    d.polygon([(bx - 16, by + 2), (bx + bw2 + 16, by + 2), (bx + bw2 * .66, by - 46), (bx + bw2 * .24, by - 46)],
              fill=(42, 38, 34, 255))
    d.rectangle([bx + bw2 * .36, by + 26, bx + bw2 * .62, by + 62], fill=(238, 200, 128, 246))
    d.ellipse([bx + bw2 * .1, by + 14, bx + bw2 * .9, by + 80], fill=(240, 202, 130, 40))

    # 溪桥：前景右下，一条木桥过溪
    d.polygon([(0, 1300), (W, 1270), (W, H), (0, H)], fill=(46, 50, 44, 255))
    d.polygon([(0, 1380), (700, 1340), (700, H), (0, H)], fill=(38, 46, 48, 255))
    for k in range(9):
        d.line([(0, 1392 + k * 20), (700, 1350 + k * 20)], fill=(70, 86, 88, 90), width=3)
    # 桥板与栏
    d.polygon([(600, 1452), (W, 1300), (W, 1372), (600, 1524)], fill=(104, 90, 66, 255))
    for k in range(16):
        d.line([(616 + k * 46, 1452 - k * 9.6), (616 + k * 46, 1524 - k * 9.6)], fill=(78, 66, 48, 190), width=3)
    d.line([(600, 1452), (W, 1300)], fill=(146, 126, 92, 255), width=9)
    d.line([(600, 1524), (W, 1372)], fill=(118, 102, 74, 255), width=8)
    # 桥栏
    for k in range(9):
        px = 660 + k * 78
        py = 1448 - k * 12.6
        d.line([(px, py), (px, py - 66)], fill=(126, 108, 78, 220), width=5)
    d.line([(660, 1382), (1290, 1280)], fill=(140, 122, 90, 235), width=6)

    # 夜行的人：立在桥头，背影，一盏小灯在茅店那头替他亮
    px, py = 900, 1400
    d.ellipse([px - 15, py - 148, px + 15, py - 122], fill=(14, 16, 18, 255))
    d.polygon([(px - 22, py - 122), (px + 22, py - 122), (px + 32, py - 10), (px - 32, py - 10)],
              fill=(22, 26, 28, 255))
    d.line([(px - 6, py - 10), (px - 14, py + 22)], fill=(16, 18, 20, 255), width=6)
    d.line([(px + 6, py - 10), (px + 16, py + 22)], fill=(16, 18, 20, 255), width=6)

    sp.caption(d, "西江月 · 夜行黄沙道中", "〔宋〕辛弃疾",
               ["明月别枝惊鹊，清风半夜鸣蝉。", "稻花香里说丰年，听取蛙声一片。",
                "七八个星天外，两三点雨山前。", "旧时茅店社林边，路转溪桥忽见。"],
               ink=(238, 232, 210), sub=(206, 198, 176), rule=(200, 172, 110),
               note="路转溪桥忽见")
    sp.save(img, path)



# ── s20–s29 ───────────────────────────────────────────────────────────
def _grad(d, top, bot, W=sp.W):
    for i in range(76):
        t = i / 75
        d.rectangle([0, i * 24, W, i * 24 + 24],
                    fill=(int(top[0] + (bot[0] - top[0]) * t), int(top[1] + (bot[1] - top[1]) * t),
                          int(top[2] + (bot[2] - top[2]) * t), 255))


def _reeds(d, x0, x1, y, n, col, rnd_seed=1):
    import random
    r = random.Random(rnd_seed)
    for k in range(n):
        px = x0 + (x1 - x0) * k / max(1, n - 1)
        hh = r.randint(40, 96)
        lean = r.randint(-10, 10)
        d.line([(px, y), (px + lean, y - hh)], fill=col, width=3)
        d.ellipse([px + lean - 3, y - hh - 8, px + lean + 4, y - hh + 2], fill=col)


def s20(path):
    """鹧鸪天·林断山明竹隐墙：竹墙、小池、白鸟、红蕖、夕照。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((238, 228, 204))
    _grad(d, (248, 236, 208), (222, 206, 176))
    d.polygon([(0, 860), (300, 760), (620, 840), (900, 742), (W, 820), (W, 960), (0, 960)],
              fill=(186, 178, 152, 180))
    # 竹墙：一列竹，密排
    for k in range(26):
        bx = 120 + k * 34
        top = 620 + (k % 5) * 26
        d.line([(bx, top), (bx + 3, 1000)], fill=(104, 118, 72, 230), width=8)
        for lf in range(3):
            d.line([(bx + 3, top + lf * 30), (bx + 3 + (34 if (k + lf) % 2 else -30), top + lf * 30 - 16)],
                   fill=(120, 134, 82, 190), width=3)
    # 池塘
    d.polygon([(0, 1000), (W, 1000), (W, 1280), (0, 1280)], fill=(192, 200, 186, 255))
    for k in range(8):
        d.line([(0, 1016 + k * 34), (W, 1010 + k * 34)], fill=(210, 214, 202, 110), width=4)
    # 红蕖：三枝
    for (rx, ry) in [(300, 1080), (520, 1120), (760, 1090)]:
        d.line([(rx, ry + 40), (rx - 4, 1140)], fill=(96, 108, 68, 255), width=4)
        for k in range(5):
            ang = -2.2 + k * .5
            d.ellipse([rx + 26 * k - 8, ry - 34 + 6 * k, rx + 26 * k + 8, ry - 18 + 6 * k],
                      fill=(198, 104, 92, 235))
    # 白鸟：两三只翻飞
    for (bx, by, sc) in [(560, 860, 1.0), (700, 800, .8)]:
        q = 18 * sc
        d.line([(bx - q, by - q * .2), (bx, by + q * .1)], fill=(246, 246, 240, 235), width=int(4 * sc))
        d.line([(bx + q, by - q * .3), (bx, by + q * .1)], fill=(246, 246, 240, 235), width=int(4 * sc))
    # 地
    d.polygon([(0, 1270), (W, 1250), (W, H), (0, H)], fill=(196, 186, 158, 255))
    # 藜杖倚石
    d.line([(980, 1370), (1040, 1480)], fill=(120, 96, 66, 255), width=8)
    d.ellipse([950, 1440, 1100, 1520], fill=(168, 160, 132, 255))
    sp.caption(d, "鹧鸪天 · 林断山明竹隐墙", "〔宋〕苏轼",
               ["林断山明竹隐墙，乱蝉衰草小池塘。", "翻空白鸟时时见，照水红蕖细细香。",
                "村舍外，古城旁，杖藜徐步转斜阳。", "殷勤昨夜三更雨，又得浮生一日凉。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="又得浮生一日凉")
    sp.save(img, path)


def s21(path):
    """浣溪沙·山下兰芽短浸溪：兰芽、松间沙路、暮雨子规、溪水西流。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((224, 226, 214))
    _grad(d, (232, 236, 226), (206, 200, 176))
    d.polygon([(0, 780), (320, 700), (640, 780), (W, 706), (W, 900), (0, 900)], fill=(160, 168, 154, 140))
    # 溪：自右上斜向左下
    d.polygon([(W, 880), (W, 1080), (200, 1260), (0, 1200), (0, 1080), (700, 940)], fill=(196, 204, 196, 255))
    for k in range(9):
        d.line([(700 - k * 70, 960 + k * 22), (240 - k * 30, 1160 + k * 14)], fill=(214, 220, 210, 120), width=3)
    # 沙路与松
    d.polygon([(0, 1260), (W, 1180), (W, H), (0, H)], fill=(198, 186, 158, 255))
    for (sx, sy, sc) in [(180, 700, 1.0), (420, 660, .8), (660, 700, .9)]:
        d.line([(sx, sy), (sx, 1220)], fill=(78, 70, 54, 255), width=int(16 * sc))
        for lv in range(4):
            r = (112 - lv * 22) * sc
            d.polygon([(sx - r, sy + 26 + lv * 30 * sc), (sx + r, sy + 26 + lv * 30 * sc), (sx, sy - 54 * sc)],
                      fill=(92, 104, 70, 205 - lv * 10))
    # 兰芽：贴水几簇短叶
    d.polygon([(700, 940), (900, 900), (1000, 1200), (860, 1230)], fill=(210, 198, 168, 255))
    for k in range(8):
        bx = 420 + k * 56
        by = 1140 - k * 8
        for j in range(3):
            d.line([(bx, by), (bx - 12 + j * 12, by - 26 - j * 6)], fill=(96, 122, 78, 225), width=4)
    # 暮雨：细斜线
    import random
    r = random.Random(7)
    for k in range(70):
        x = r.randint(0, W)
        y = r.randint(300, 1000)
        d.line([(x, y), (x - 8, y + 30)], fill=(232, 236, 230, 90), width=2)
    # 子规：一只小影停枝
    d.ellipse([900, 690, 916, 706], fill=(70, 66, 60, 255))
    d.line([(916, 700), (938, 712)], fill=(70, 66, 60, 255), width=4)
    sp.caption(d, "浣溪沙 · 山下兰芽短浸溪", "〔宋〕苏轼",
               ["山下兰芽短浸溪，松间沙路净无泥，", "萧萧暮雨子规啼。",
                "谁道人生无再少？门前流水尚能西！", "休将白发唱黄鸡。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="门前流水尚能西")
    sp.save(img, path)


def s22(path):
    """望海潮·东南形胜：江潮、城郭十万人家、烟柳画桥、十里荷花。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 226, 214))
    _grad(d, (238, 232, 210), (206, 202, 182))
    # 江：横贯
    d.polygon([(0, 700), (W, 640), (W, 980), (0, 1040)], fill=(186, 196, 194, 255))
    for k in range(6):
        d.line([(0, 720 + k * 46), (W, 656 + k * 46)], fill=(210, 216, 212, 110), width=5)
    # 怒涛：一条白浪
    for k in range(4):
        d.line([(120 + k * 60, 830), (300 + k * 60, 800)], fill=(246, 248, 244, 200), width=8)
    # 城郭：成排屋脊，十万人家
    import random
    r = random.Random(3)
    for row in range(3):
        y = 1000 + row * 66
        for k in range(9):
            shv.house(d, 60 + k * 148 + row * 26, y, 122, 96, seed=row * 9 + k, lit=(k % 3 == 0))
    # 近景：柳与画桥，荷
    d.polygon([(0, 1240), (W, 1180), (W, H), (0, H)], fill=(190, 182, 154, 255))
    for k in range(4):
        shv.willow(d, 70 + k * 170, 1280, 300, seed=20 + k)
    # 画桥
    shv.bridge(d, 950, 1270, 300, 60)
    # 荷花十里
    for k in range(20):
        px = 560 + (k % 10) * 62
        py = 1330 + (k // 10) * 46
        d.ellipse([px - 10, py - 8, px + 10, py + 8], fill=(208, 138, 140, 220))
    sp.caption(d, "望海潮 · 东南形胜", "〔宋〕柳永",
               ["东南形胜，三吴都会，钱塘自古繁华。", "烟柳画桥，风帘翠幕，参差十万人家。",
                "云树绕堤沙。怒涛卷霜雪，天堑无涯。", "市列珠玑，户盈罗绮，竞豪奢。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="参差十万人家")
    sp.save(img, path)


def s23(path):
    """采桑子·群芳过后西湖好：残红、飞絮、垂柳、双燕细雨。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 226, 210))
    _grad(d, (236, 236, 218), (208, 204, 184))
    d.polygon([(0, 720), (300, 660), (620, 730), (W, 664), (W, 860), (0, 860)], fill=(164, 170, 156, 120))
    d.polygon([(0, 860), (W, 860), (W, 1280), (0, 1280)], fill=(196, 202, 192, 255))
    for k in range(8):
        d.line([(0, 880 + k * 46), (W, 872 + k * 46)], fill=(212, 216, 206, 110), width=4)
    # 残红：水面点点
    import random
    r = random.Random(11)
    for k in range(70):
        px = r.randint(0, W)
        py = r.randint(900, 1240)
        d.ellipse([px, py, px + r.randint(6, 14), py + 5], fill=(190, 120, 112, 130))
    # 飞絮
    for k in range(40):
        px = r.randint(0, W); py = r.randint(600, 1200)
        d.ellipse([px, py, px + 6, py + 6], fill=(246, 246, 238, 120))
    # 垂柳与阑干
    d.polygon([(0, 1260), (W, 1230), (W, H), (0, H)], fill=(192, 184, 156, 255))
    for k in range(4):
        lx = 120 + k * 340
        d.line([(lx, 960), (lx + 12, 1300)], fill=(78, 72, 54, 255), width=10)
        for j in range(7):
            d.arc([lx - 50, 980 + j * 44, lx + 50, 1064 + j * 44], 205, 335, fill=(112, 126, 78, 195), width=3)
    d.polygon([(120, 760), (W, 742), (W, 900), (120, 900)], fill=(176, 180, 158, 90))
    for k in range(14):
        d.line([(60 + k * 96, 1330), (60 + k * 96, 1420)], fill=(150, 136, 110, 220), width=6)
    d.line([(70, 1330), (W, 1320)], fill=(150, 136, 110, 230), width=7)
    # 双燕
    for (bx, by) in [(880, 900), (936, 860)]:
        d.line([(bx - 16, by), (bx, by + 4)], fill=(70, 66, 60, 255), width=4)
        d.line([(bx + 16, by - 6), (bx, by + 4)], fill=(70, 66, 60, 255), width=4)
    sp.caption(d, "采桑子 · 群芳过后西湖好", "〔宋〕欧阳修",
               ["群芳过后西湖好，狼籍残红，飞絮濛濛，", "垂柳阑干尽日风。",
                "笙歌散尽游人去，始觉春空，垂下帘栊，", "双燕归来细雨中。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="双燕归来细雨中")
    sp.save(img, path)


def s24(path):
    """生查子·元夕：灯市如昼、月上柳梢、人约黄昏，今年灯月依旧而人不见。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((20, 22, 30))
    _grad(d, (26, 28, 36), (44, 40, 38))
    # 一街灯：两排
    import random
    r = random.Random(5)
    for k in range(12):
        x = 60 + k * 108
        y = 760
        d.line([(x, 700), (x, y)], fill=(90, 74, 56, 220), width=3)
        d.ellipse([x - 26, y - 30, x + 26, y + 30], fill=(236, 200, 132, 210))
        d.ellipse([x - 60, y - 60, x + 60, y + 60], fill=(238, 202, 134, 34))
    # 柳梢与月
    d.line([(1080, 1000), (1180, 640)], fill=(26, 24, 20, 255), width=12)
    d.line([(1140, 760), (1260, 720)], fill=(26, 24, 20, 255), width=8)
    for k in range(6):
        d.arc([1120 + k * 20, 660 + k * 26, 1230 + k * 20, 780 + k * 26], 200, 340, fill=(40, 52, 34, 210), width=3)
    d.ellipse([1188, 640, 1252, 704], fill=(240, 232, 206, 235))
    # 地
    d.polygon([(0, 900), (W, 900), (W, H), (0, H)], fill=(30, 30, 34, 255))
    # 两个人影：去年的一对，今年只剩一个
    px, py = 800, 1000
    d.ellipse([px - 12, py - 150, px + 12, py - 126], fill=(12, 12, 14, 255))
    d.polygon([(px - 18, py - 126), (px + 18, py - 126), (px + 26, py - 20), (px - 26, py - 20)],
              fill=(16, 16, 18, 255))
    # 空位：一个淡淡的轮廓
    d.ellipse([px + 44, py - 146, px + 64, py - 124], fill=(120, 112, 96, 60))
    d.polygon([(px + 40, py - 124), (px + 68, py - 124), (px + 74, py - 20), (px + 34, py - 20)],
              fill=(120, 112, 96, 50))
    sp.caption(d, "生查子 · 元夕", "〔宋〕旧题欧阳修",
               ["去年元夜时，花市灯如昼。", "月上柳梢头，人约黄昏后。",
                "今年元夜时，月与灯依旧。", "不见去年人，泪湿春衫袖。"],
               ink=(238, 230, 206), sub=(206, 198, 176), rule=(200, 172, 110), note="不见去年人")
    sp.save(img, path)


def s25(path):
    """青玉案·元夕：满城灯火，众里寻他，阑珊处一盏灯。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((18, 18, 26))
    _grad(d, (22, 22, 30), (48, 34, 34))
    import random
    r = random.Random(9)
    # 东风夜放花千树：满画面亮点，左下密集，右上渐稀
    for k in range(150):
        x = r.randint(0, W)
        y = r.randint(380, 1240)
        if x < 640 and y < 580:
            y += 640
        rr = r.randint(4, 11)
        col = (232, 196, 132) if k % 3 else (212, 150, 106)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (200,))
        if rr > 8:
            d.ellipse([x - rr * 3, y - rr * 3, x + rr * 3, y + rr * 3], fill=col + (26,))
    # 鱼龙灯：两尾长灯横过
    for (lx, ly, sc) in [(300, 700, 1.0), (740, 640, .8)]:
        q = 60 * sc
        d.line([(lx - q, ly), (lx, ly - q * .3)], fill=(226, 178, 118, 190), width=int(7 * sc))
        d.line([(lx, ly - q * .3), (lx + q, ly - q * .1)], fill=(226, 178, 118, 190), width=int(7 * sc))
        d.ellipse([lx + q - 8, ly - q * .24, lx + q + 8, ly - q * .02], fill=(238, 200, 132, 220))
    # 街面与人群：一排暗影
    d.polygon([(0, 1250), (W, 1230), (W, H), (0, H)], fill=(24, 22, 24, 255))
    for k in range(16):
        px = 40 + k * 82
        py = 1290 + (k % 3) * 16
        d.ellipse([px - 10, py - 96, px + 10, py - 76], fill=(10, 10, 12, 255))
        d.polygon([(px - 14, py - 76), (px + 14, py - 76), (px + 20, py), (px - 20, py)], fill=(14, 14, 16, 255))
    # 阑珊处：远处一盏将尽的灯，与一个孤立人影
    lx2, ly2 = 1120, 1060
    d.ellipse([lx2 - 16, ly2 - 18, lx2 + 16, ly2 + 18], fill=(214, 168, 108, 150))
    d.ellipse([lx2 - 60, ly2 - 60, lx2 + 60, ly2 + 60], fill=(216, 170, 110, 20))
    d.ellipse([lx2 - 9, ly2 + 40, lx2 + 9, ly2 + 58], fill=(14, 12, 14, 255))
    d.polygon([(lx2 - 12, ly2 + 58), (lx2 + 12, ly2 + 58), (lx2 + 16, ly2 + 130), (lx2 - 16, ly2 + 130)],
              fill=(16, 14, 16, 255))
    sp.caption(d, "青玉案 · 元夕", "〔宋〕辛弃疾",
               ["东风夜放花千树。更吹落、星如雨。", "宝马雕车香满路。凤箫声动，玉壶光转，一夜鱼龙舞。",
                "蛾儿雪柳黄金缕，笑语盈盈暗香去。", "众里寻他千百度。蓦然回首，那人却在，灯火阑珊处。"],
               ink=(238, 230, 206), sub=(206, 198, 176), rule=(200, 172, 110), note="灯火阑珊处")
    sp.save(img, path)


def s26(path):
    """蝶恋花·庭院深深：重门、帘幕、杨柳堆烟、秋千与乱红。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 222, 206))
    _grad(d, (236, 232, 214), (204, 198, 176))
    # 三道院墙，一层深一层
    for k, (yy, col) in enumerate([(1000, (176, 168, 148)), (1120, (188, 180, 158))]):
        d.rectangle([0, yy, W, H], fill=col + (255,))
        d.line([(0, yy), (W, yy)], fill=(150, 142, 120, 255), width=6)
        # 墙头瓦：一排短脊
        for j in range(24):
            px = 10 + j * 56
            d.polygon([(px, yy - 26), (px + 46, yy - 26), (px + 40, yy - 40), (px + 8, yy - 40)],
                      fill=(104, 96, 82, 255))
        d.line([(0, yy - 26), (W, yy - 26)], fill=(120, 112, 96, 255), width=5)
    # 门：一扇掩着的门
    d.rectangle([500, 1260, 720, 1480], fill=(126, 112, 92, 255))
    d.rectangle([516, 1276, 704, 1464], fill=(104, 90, 74, 255))
    for r in range(4):
        for c in range(3):
            d.ellipse([540 + c * 62, 1300 + r * 40, 552 + c * 62, 1312 + r * 40], fill=(168, 132, 80, 235))
    d.ellipse([660, 1352, 674, 1368], fill=(196, 172, 108, 255))
    d.rectangle([480, 1480, 740, 1502], fill=(150, 138, 116, 255))
    # 杨柳堆烟
    for k in range(4):
        shv.willow(d, 90 + k * 152, 1090, 420, tone=(118, 128, 84), seed=40 + k)
    # 帘幕：垂下的褶
    for k in range(7):
        d.line([(740 + k * 40, 1000), (740 + k * 40, 1240)], fill=(206, 198, 180, 220), width=3)
    # 秋千与乱红
    d.line([(960, 1200), (1080, 1200)], fill=(126, 104, 76, 255), width=7)
    d.line([(970, 1200), (990, 1080)], fill=(126, 104, 76, 255), width=5)
    d.line([(1070, 1200), (1050, 1080)], fill=(126, 104, 76, 255), width=5)
    import random
    r = random.Random(4)
    for k in range(26):
        px = r.randint(860, 1180); py = r.randint(1060, 1420)
        d.ellipse([px, py, px + r.randint(7, 13), py + 6], fill=(190, 118, 110, 190))
    sp.caption(d, "蝶恋花 · 庭院深深深几许", "〔宋〕欧阳修",
               ["庭院深深深几许，杨柳堆烟，帘幕无重数。", "玉勒雕鞍游冶处，楼高不见章台路。",
                "雨横风狂三月暮，门掩黄昏，无计留春住。", "泪眼问花花不语，乱红飞过秋千去。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="乱红飞过秋千去")
    sp.save(img, path)


def s27(path):
    """蝶恋花·伫倚危楼：危楼、残照、草色烟光、凭栏一人。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 220, 196))
    _grad(d, (244, 226, 196), (216, 190, 160))
    # 残照：一抹暖色横在原野
    d.ellipse([-60, 700, 900, 1000], fill=(238, 194, 148, 60))
    d.polygon([(0, 940), (W, 900), (W, 1080), (0, 1100)], fill=(188, 176, 148, 200))
    d.polygon([(0, 1080), (W, 1040), (W, H), (0, H)], fill=(192, 182, 152, 255))
    # 草色烟光：细草与烟
    import random
    r = random.Random(6)
    for k in range(120):
        px = r.randint(0, W); py = r.randint(1100, 1480)
        d.line([(px, py), (px + r.randint(-5, 5), py - r.randint(14, 30))], fill=(150, 152, 108, 160), width=3)
    for k in range(5):
        d.ellipse([k * 280 - 40, 1010 + (k % 2) * 30, k * 280 + 240, 1080 + (k % 2) * 30],
                  fill=(232, 216, 188, 70))
    # 危楼：一角高楼在左
    shv.tower(d, 860, 1180, 340, 760, floors=3, lit=True)
    # 阑干与凭栏人
    d.line([(640, 900), (1070, 900)], fill=(96, 84, 70, 255), width=8)
    for k in range(8):
        d.line([(660 + k * 52, 900), (660 + k * 52, 980)], fill=(96, 84, 70, 255), width=5)
    shv.figure(d, 880, 900, 150)
    sp.caption(d, "蝶恋花 · 伫倚危楼风细细", "〔宋〕柳永",
               ["伫倚危楼风细细，望极春愁，黯黯生天际。", "草色烟光残照里，无言谁会凭阑意。",
                "拟把疏狂图一醉，对酒当歌，强乐还无味。", "衣带渐宽终不悔，为伊消得人憔悴。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="衣带渐宽终不悔")
    sp.save(img, path)


def s28(path):
    """雨霖铃·寒蝉凄切：长亭、骤雨初歇、兰舟催发、杨柳岸晓风残月。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((198, 202, 196))
    _grad(d, (210, 212, 204), (176, 172, 154))
    # 江天
    d.polygon([(0, 820), (W, 780), (W, 1180), (0, 1220)], fill=(186, 192, 190, 255))
    for k in range(7):
        d.line([(0, 840 + k * 50), (W, 800 + k * 50)], fill=(204, 208, 204, 110), width=4)
    # 骤雨初歇：斜雨止在半空
    import random
    r = random.Random(8)
    for k in range(60):
        x = r.randint(0, W); y = r.randint(300, 820)
        d.line([(x, y), (x - 10, y + 26)], fill=(226, 230, 226, 70), width=2)
    # 长亭：亭子一角
    shv.pavilion(d, 250, 1200, 230, 150, tone=(146, 136, 118))
    # 兰舟：江上一舟将发
    d.polygon([(760, 1120), (980, 1120), (960, 1160), (780, 1160)], fill=(92, 80, 62, 255))
    d.line([(870, 1120), (870, 1040)], fill=(90, 78, 60, 255), width=6)
    d.polygon([(872, 1044), (930, 1090), (872, 1096)], fill=(206, 198, 176, 235))
    # 都门帐饮：岸边一顶帐
    d.polygon([(420, 1160), (640, 1160), (600, 1090), (460, 1090)], fill=(210, 200, 178, 240))
    d.line([(430, 1160), (430, 1088)], fill=(150, 138, 116, 220), width=5)
    d.line([(632, 1160), (632, 1088)], fill=(150, 138, 116, 220), width=5)

    # 岸与柳
    d.polygon([(0, 1200), (W, 1160), (W, H), (0, H)], fill=(184, 176, 148, 255))
    for k in range(3):
        shv.willow(d, 600 + k * 210, 1400, 340, seed=50 + k)
    # 晓风残月：天边残月
    d.ellipse([1140, 420, 1200, 480], fill=(238, 232, 208, 170))
    # 寒蝉：枯枝一点
    d.line([(1040, 860), (1180, 800)], fill=(60, 56, 46, 255), width=7)
    d.ellipse([1064, 830, 1080, 846], fill=(60, 56, 46, 255))
    sp.caption(d, "雨霖铃 · 寒蝉凄切", "〔宋〕柳永",
               ["寒蝉凄切，对长亭晚，骤雨初歇。", "都门帐饮无绪，留恋处，兰舟催发。",
                "执手相看泪眼，竟无语凝噎。", "念去去，千里烟波，暮霭沉沉楚天阔。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="兰舟催发")
    sp.save(img, path)


def s29(path):
    """八声甘州·对潇潇暮雨洒江天：暮雨江天、关河冷落、残照当楼、长江东流。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((196, 200, 196))
    _grad(d, (204, 208, 204), (168, 166, 150))
    # 江天：大雨
    import random
    r = random.Random(12)
    for k in range(140):
        x = r.randint(-20, W); y = r.randint(240, 1000)
        d.line([(x, y), (x - 14, y + 40)], fill=(226, 230, 226, 80), width=2)
    # 关河与残照
    d.polygon([(0, 900), (W, 860), (W, 1060), (0, 1100)], fill=(176, 182, 178, 255))
    d.ellipse([560, 760, 1200, 980], fill=(232, 190, 146, 70))
    d.polygon([(0, 1040), (W, 1000), (W, H), (0, H)], fill=(180, 174, 148, 255))
    # 红衰翠减：岸边残枝枯苇
    _reeds(d, 60, 400, 1240, 22, (150, 140, 104, 210), 3)
    d.line([(460, 1180), (780, 1120)], fill=(96, 84, 66, 255), width=9)
    d.line([(520, 1164), (600, 1090)], fill=(96, 84, 66, 255), width=6)
    # 当楼：远处高楼
    shv.tower(d, 1010, 1120, 240, 340, floors=2, lit=True)
    # 天际归舟
    d.polygon([(700, 1010), (790, 1010), (782, 1030), (708, 1030)], fill=(96, 86, 68, 235))
    d.line([(745, 1010), (745, 972)], fill=(96, 86, 68, 235), width=4)
    d.polygon([(746, 974), (776, 1000), (746, 1004)], fill=(212, 204, 182, 225))

    # 长江东流：水纹向东
    for k in range(6):
        d.line([(120 + k * 20, 1180 + k * 24), (W - 40, 1120 + k * 24)], fill=(200, 206, 200, 120), width=5)
    sp.caption(d, "八声甘州 · 对潇潇暮雨洒江天", "〔宋〕柳永",
               ["对潇潇暮雨洒江天，一番洗清秋。", "渐霜风凄紧，关河冷落，残照当楼。",
                "是处红衰翠减，苒苒物华休。", "惟有长江水，无语东流。"],
               ink=(48, 42, 36), sub=(100, 90, 78), rule=(150, 106, 52), note="残照当楼")
    sp.save(img, path)


def s30(path):
    """苏幕遮·碧云天：碧天黄叶、秋色连波、山映斜阳、楼头月。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((246, 236, 214))
    _grad(d, (126, 158, 168), (232, 214, 172))
    import random
    r = random.Random(30)
    # 黄叶地
    d.polygon([(0, 1120), (W, 1080), (W, H), (0, H)], fill=(206, 178, 120, 255))
    for k in range(90):
        x = r.randint(0, W); y = r.randint(1120, 1560)
        d.ellipse([x, y, x + 12, y + 7], fill=(176, 140, 84, 190))
    # 秋色连波：水带与寒烟翠
    d.polygon([(0, 960), (W, 930), (W, 1120), (0, 1140)], fill=(150, 168, 160, 230))
    for k in range(9):
        d.line([(0, 970 + k * 18), (W, 946 + k * 18)], fill=(198, 208, 198, 90), width=4)
    for k in range(5):
        d.ellipse([k * 300 - 60, 900 + (k % 2) * 24, k * 300 + 240, 960 + (k % 2) * 24],
                  fill=(168, 190, 168, 90))
    # 山映斜阳
    d.polygon([(0, 900), (240, 800), (520, 880), (820, 780), (W, 860), (W, 950), (0, 950)],
              fill=(152, 148, 138, 235))
    d.ellipse([700, 820, 1000, 940], fill=(240, 194, 140, 80))
    # 芳草更在斜阳外
    for k in range(60):
        x = 20 + k * 22; y = 1060
        d.line([(x, y), (x + 4, y - 18)], fill=(150, 152, 100, 170), width=3)
    # 明月楼高
    shv.tower(d, 1100, 1120, 230, 320, floors=2, lit=True)
    d.ellipse([1240, 470, 1320, 550], fill=(246, 240, 216, 190))
    sp.caption(d, "苏幕遮 · 碧云天", "〔宋〕范仲淹",
               ["碧云天，黄叶地。", "秋色连波，波上寒烟翠。", "山映斜阳天接水。",
                "芳草无情，更在斜阳外。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="波上寒烟翠")
    sp.save(img, path)


def s31(path):
    """渔家傲·秋思：千嶂、孤城闭、长烟落日、霜与雁。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((236, 226, 206))
    _grad(d, (198, 190, 172), (226, 208, 174))
    import random
    r = random.Random(31)
    # 千嶂
    layers = [(900, (150, 148, 140)), (780, (132, 132, 126)), (660, (114, 116, 112))]
    for y, col in layers:
        pts = [(0, y)]
        for k in range(7):
            pts.append((k * 220 + 60, y - r.randint(40, 110)))
            pts.append((k * 220 + 170, y - r.randint(10, 40)))
        pts += [(W, y), (W, H), (0, H)]
        d.polygon(pts, fill=col + (240,))
    # 霜满地
    for k in range(120):
        x = r.randint(0, W); y = r.randint(1240, 1560)
        d.line([(x, y), (x + 3, y - 10)], fill=(238, 236, 226, 170), width=2)
    # 长烟落日孤城闭
    d.line([(720, 1180), (720, 760)], fill=(226, 218, 200, 150), width=9)
    d.ellipse([880, 800, 1000, 900], fill=(226, 174, 116, 180))
    shv.citywall(d, 380, 900, 1250, 240, gate=650)
    shv.house(d, 760, 1180, 120, 86, seed=3)
    # 衡阳雁去
    for k in range(5):
        d.arc([200 + k * 46, 420 + k * 22, 236 + k * 46, 448 + k * 22], 200, 340,
              fill=(70, 64, 54, 220), width=4)
    sp.caption(d, "渔家傲 · 秋思", "〔宋〕范仲淹",
               ["塞下秋来风景异，衡阳雁去无留意。", "四面边声连角起。", "千嶂里，长烟落日孤城闭。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="长烟落日孤城闭")
    sp.save(img, path)


def s32(path):
    """念奴娇·过洞庭：素月、银河、三万顷玉镜、一叶舟。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((16, 22, 30))
    _grad(d, (14, 22, 32), (34, 46, 52))
    # 湖面
    d.polygon([(0, 980), (W, 950), (W, H), (0, H)], fill=(26, 40, 48, 255))
    # 素月
    d.ellipse([820, 470, 1000, 650], fill=(238, 238, 220, 230))
    d.ellipse([780, 430, 1040, 690], fill=(238, 238, 220, 22))
    # 明河
    for k in range(22):
        d.ellipse([60 + k * 58, 620 + (k % 3) * 10, 120 + k * 58, 640 + (k % 3) * 10],
                  fill=(210, 214, 216, 90))
    # 三万顷玉镜：淡淡的横向纹
    for k in range(12):
        d.line([(0, 1000 + k * 44), (W, 992 + k * 44)], fill=(150, 176, 180, 60), width=3)
    # 月影倒映
    for k in range(9):
        d.ellipse([860 - k * 14, 1010 + k * 26, 960 + k * 14, 1030 + k * 26],
                  fill=(228, 230, 214, 34))
    # 扁舟一叶
    d.polygon([(600, 1120), (740, 1120), (728, 1146), (612, 1146)], fill=(56, 50, 44, 255))
    d.line([(670, 1120), (670, 1060)], fill=(50, 44, 38, 255), width=5)
    d.polygon([(672, 1062), (716, 1096), (672, 1102)], fill=(214, 208, 188, 225))
    # 远山淡影（表里俱澄澈）
    d.polygon([(0, 700), (200, 660), (420, 700), (0, 700)], fill=(52, 66, 66, 60))
    sp.caption(d, "念奴娇 · 过洞庭", "〔宋〕张孝祥",
               ["洞庭青草，近中秋、更无一点风色。", "玉鉴琼田三万顷，着我扁舟一叶。", "素月分辉，明河共影，表里俱澄澈。"],
               ink=(232, 228, 208), sub=(190, 190, 172), rule=(200, 176, 120), note="表里俱澄澈")
    sp.save(img, path)


def s33(path):
    """西江月·满载一船秋色：十里湖光、鳞浪、斜阳、岳阳楼。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((240, 232, 212))
    _grad(d, (240, 224, 190), (238, 228, 206))
    # 十里湖光
    d.polygon([(0, 1040), (W, 1010), (W, H), (0, H)], fill=(188, 196, 178, 255))
    # 鳞鳞细浪
    for row in range(9):
        for k in range(11):
            x = k * 120 + (row % 2) * 60; y = 1060 + row * 48
            d.arc([x, y, x + 96, y + 40], 190, 350, fill=(228, 230, 214, 150), width=4)
    # 斜阳
    d.ellipse([1020, 700, 1160, 840], fill=(240, 190, 128, 190))
    d.ellipse([980, 660, 1200, 880], fill=(240, 190, 128, 26))
    # 一船满载秋色
    d.polygon([(420, 1160), (760, 1160), (720, 1220), (456, 1220)], fill=(104, 84, 60, 255))
    d.line([(680, 1156), (680, 1060)], fill=(96, 78, 56, 255), width=6)
    d.polygon([(682, 1062), (748, 1108), (682, 1114)], fill=(228, 218, 190, 235))
    import random
    r = random.Random(33)
    for k in range(16):
        ex = 456 + r.randint(0, 230); ey = 1128 + r.randint(0, 14)
        d.ellipse([ex, ey, ex + 20, ey + 12], fill=(196, 152, 86, 210))
    # 岳阳楼远影
    shv.tower(d, 1120, 1030, 190, 230, floors=2)
    sp.caption(d, "西江月 · 满载一船秋色", "〔宋〕张孝祥",
               ["满载一船秋色，平铺十里湖光。", "波神留我看斜阳，放起鳞鳞细浪。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="波神留我看斜阳")
    sp.save(img, path)


def s34(path):
    """扬州慢：荠麦青青、废池乔木、空城、二十四桥冷月红药。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((228, 224, 204))
    _grad(d, (216, 216, 198), (200, 198, 180))
    # 空城：残城墙
    shv.citywall(d, -40, 430, 1080, 190)
    # 废池
    d.ellipse([120, 1130, 460, 1230], fill=(150, 164, 150, 230))
    # 乔木：枯树
    d.line([(520, 1240), (540, 980)], fill=(96, 84, 66, 255), width=11)
    for k in range(5):
        d.line([(528, 1060 + k * 40), (470 + k * 20, 1000 + k * 30)], fill=(96, 84, 66, 220), width=5)
        d.line([(534, 1050 + k * 40), (610 - k * 16, 990 + k * 30)], fill=(96, 84, 66, 220), width=5)
    # 荠麦青青：满地细草
    import random
    r = random.Random(34)
    for k in range(220):
        x = r.randint(0, W); y = r.randint(1240, 1580)
        d.line([(x, y), (x + r.randint(-6, 6), y - r.randint(18, 40))], fill=(150, 158, 108, 200), width=3)
    # 二十四桥
    shv.bridge(d, 830, 1320, 260, 48)
    # 冷月无声
    d.ellipse([1120, 900, 1220, 1000], fill=(238, 236, 220, 210))
    d.ellipse([1100, 880, 1240, 1020], fill=(238, 236, 220, 26))
    # 红药：桥边红点
    for k in range(14):
        x = 720 + r.randint(0, 240); y = 1250 + r.randint(0, 40)
        d.ellipse([x, y, x + 12, y + 10], fill=(186, 110, 106, 220))
    sp.caption(d, "扬州慢 · 淮左名都", "〔宋〕姜夔",
               ["淮左名都，竹西佳处，解鞍少驻初程。", "过春风十里，尽荠麦青青。",
                "渐黄昏，清角吹寒，都在空城。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="都在空城")
    sp.save(img, path)


def s35(path):
    """一剪梅·舟过吴江：江舟、帘招、渡桥、樱桃芭蕉。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((236, 230, 210))
    _grad(d, (238, 230, 208), (226, 222, 200))
    # 江面
    d.polygon([(0, 1000), (W, 980), (W, H), (0, H)], fill=(186, 196, 178, 255))
    for k in range(8):
        d.line([(0, 1030 + k * 52), (W, 1020 + k * 52)], fill=(214, 220, 204, 100), width=4)
    # 岸：楼与帘
    d.polygon([(0, 940), (560, 920), (560, 1000), (0, 1010)], fill=(178, 166, 142, 255))
    shv.house(d, 240, 940, 330, 250, seed=7, lit=True)
    # 帘：自窗垂下
    for k in range(7):
        d.line([(150 + k * 24, 780), (146 + k * 24, 900)], fill=(214, 204, 182, 210), width=3)
    # 江上舟
    d.polygon([(640, 1080), (840, 1080), (820, 1120), (660, 1120)], fill=(106, 84, 60, 255))
    d.line([(760, 1076), (760, 1000)], fill=(96, 78, 56, 255), width=5)
    d.polygon([(762, 1002), (812, 1040), (762, 1046)], fill=(228, 218, 190, 235))
    # 秋娘渡、泰娘桥：远处小桥
    d.arc([960, 980, 1180, 1060], 180, 360, fill=(146, 138, 118, 235), width=12)
    d.line([(960, 1020), (1180, 1020)], fill=(150, 142, 120, 235), width=6)
    # 樱桃与芭蕉
    d.line([(1226, 1170), (1234, 1300)], fill=(96, 84, 60, 255), width=7)
    for k in range(9):
        d.ellipse([1200 + (k % 3) * 30, 1200 + (k // 3) * 30, 1218 + (k % 3) * 30, 1216 + (k // 3) * 30],
                  fill=(180, 76, 74, 230))
    shv.bananaleaf(d, 1030, 1400, 300, angle=-72, seed=8)
    shv.bananaleaf(d, 1100, 1430, 260, angle=-100, seed=9)
    sp.caption(d, "一剪梅 · 舟过吴江", "〔宋〕蒋捷",
               ["一片春愁待酒浇。", "江上舟摇，楼上帘招。",
                "流光容易把人抛，红了樱桃，绿了芭蕉。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="红了樱桃 绿了芭蕉")
    sp.save(img, path)


def s36(path):
    """虞美人·听雨：歌楼、客舟、僧庐，三段三场雨。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((34, 32, 40))
    _grad(d, (44, 32, 38), (18, 18, 24))
    # 上段：歌楼红烛
    d.rectangle([0, 600, W, 620], fill=(66, 44, 44, 255))
    d.rectangle([80, 380, 420, 600], fill=(74, 46, 44, 255))
    d.polygon([(56, 380), (444, 380), (414, 336), (86, 336)], fill=(52, 32, 32, 255))
    d.rectangle([150, 420, 350, 540], fill=(120, 68, 62, 235))
    for j in range(6):
        d.line([(150 + j * 34, 420), (150 + j * 34, 540)], fill=(146, 84, 74, 200), width=3)
    d.ellipse([250, 470, 268, 510], fill=(240, 186, 118, 235))
    d.ellipse([200, 430, 320, 550], fill=(240, 186, 118, 40))
    # 中段：江阔云低与断雁
    d.polygon([(0, 620), (W, 620), (W, 1020), (0, 1020)], fill=(40, 48, 56, 255))
    for k in range(5):
        d.ellipse([k * 300 - 40, 660 + (k % 2) * 30, k * 300 + 260, 730 + (k % 2) * 30],
                  fill=(78, 88, 96, 150))
    d.polygon([(220, 900), (500, 900), (476, 940), (244, 940)], fill=(20, 22, 26, 255))
    d.arc([520, 780, 560, 812], 200, 340, fill=(200, 198, 190, 220), width=5)
    d.arc([548, 806, 588, 838], 200, 340, fill=(200, 198, 190, 220), width=5)
    # 下段：僧庐与阶前雨
    d.polygon([(0, 1020), (W, 1020), (W, H), (0, H)], fill=(26, 26, 32, 255))
    d.rectangle([120, 1140, 560, 1500], fill=(36, 36, 44, 255))
    d.polygon([(90, 1140), (590, 1140), (540, 1094), (140, 1094)], fill=(58, 58, 66, 255))
    for k in range(14):
        x = 140 + k * 76
        d.line([(x, 1150), (x, 1150 + 46)], fill=(150, 152, 148, 120), width=2)
    import random
    r = random.Random(36)
    for k in range(60):
        x = r.randint(0, W); y = r.randint(1120, 1560)
        d.line([(x, y), (x + 2, y + 26)], fill=(190, 194, 190, 80), width=2)
    for k in range(40):
        ex = r.randint(0, W); ey = r.randint(1400, 1560)
        d.ellipse([ex, ey, ex + 6, ey + 4], fill=(120, 140, 150, 60))
    sp.caption(d, "虞美人 · 听雨", "〔宋〕蒋捷",
               ["少年听雨歌楼上，红烛昏罗帐。", "壮年听雨客舟中，江阔云低、断雁叫西风。",
                "而今听雨僧庐下，鬓已星星也。"],
               ink=(232, 226, 206), sub=(184, 184, 168), rule=(196, 168, 116), note="点滴到天明")
    sp.save(img, path)


def s37(path):
    """卜算子·咏梅：驿外断桥、一枝梅、黄昏风雨。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((230, 224, 206))
    _grad(d, (222, 214, 196), (206, 198, 180))
    # 驿墙
    d.polygon([(0, 1080), (0, 700), (300, 690), (300, 1080)], fill=(172, 162, 142, 255))
    d.polygon([(0, 700), (300, 690), (286, 660), (14, 670)], fill=(140, 130, 112, 255))
    d.rectangle([90, 760, 210, 900], fill=(124, 114, 96, 240))
    # 断桥
    d.polygon([(380, 1100), (700, 1080), (700, 1120), (380, 1140)], fill=(160, 150, 130, 255))
    d.polygon([(760, 1090), (900, 1080), (900, 1120), (760, 1130)], fill=(160, 150, 130, 255))
    d.line([(420, 1120), (420, 1240)], fill=(140, 130, 112, 255), width=10)
    d.line([(660, 1110), (660, 1240)], fill=(140, 130, 112, 255), width=10)
    # 地面
    d.polygon([(0, 1140), (W, 1120), (W, H), (0, H)], fill=(208, 200, 176, 255))
    # 一枝梅
    d.line([(540, 1400), (560, 1080)], fill=(84, 74, 60, 255), width=10)
    d.line([(552, 1200), (470, 1130)], fill=(84, 74, 60, 240), width=6)
    d.line([(554, 1180), (650, 1100)], fill=(84, 74, 60, 240), width=6)
    for (mx, my) in [(470, 1124), (500, 1150), (560, 1074), (600, 1130), (648, 1094), (530, 1230)]:
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(246, 242, 228, 235))
        d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(188, 168, 120, 200))
    # 黄昏风雨
    import random
    r = random.Random(37)
    for k in range(50):
        x = r.randint(0, W); y = r.randint(600, 1400)
        d.line([(x, y), (x - 8, y + 22)], fill=(170, 176, 172, 90), width=2)
    d.ellipse([40, 640, 180, 780], fill=(226, 200, 160, 60))
    # 泥尘
    for k in range(40):
        x = r.randint(380, 900); y = r.randint(1250, 1500)
        d.ellipse([x, y, x + 14, y + 6], fill=(178, 168, 146, 180))
    sp.caption(d, "卜算子 · 咏梅", "〔宋〕陆游",
               ["驿外断桥边，寂寞开无主。", "已是黄昏独自愁，更著风和雨。", "零落成泥碾作尘，只有香如故。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="只有香如故")
    sp.save(img, path)


def s38(path):
    """点绛唇·登绝顶小亭：千峰之上、万里烟浪。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 236, 236))
    _grad(d, (226, 232, 234), (238, 234, 218))
    import random
    r = random.Random(38)
    # 千峰
    for k, (base, col) in enumerate([(1180, (170, 178, 178)), (1060, (150, 158, 160)), (940, (128, 138, 142))]):
        pts = [(0, base)]
        for j in range(6):
            pts.append((j * 240 + 40, base - r.randint(90, 180)))
            pts.append((j * 240 + 180, base - r.randint(40, 90)))
        pts += [(W, base), (W, H), (0, H)]
        d.polygon(pts, fill=col + (245,))
    # 万里横烟浪
    for k in range(6):
        d.ellipse([k * 260 - 80, 1010 + (k % 2) * 30, k * 260 + 240, 1090 + (k % 2) * 30],
                  fill=(216, 220, 216, 110))
    # 绝顶小亭
    shv.pavilion(d, 590, 810, 200, 170)
    shv.figure(d, 590, 800, 86, tone=(76, 70, 60))
    sp.caption(d, "点绛唇 · 绍兴乙卯登绝顶小亭", "〔宋〕叶梦得",
               ["缥缈危亭，笑谈独在千峰上。", "与谁同赏，万里横烟浪。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="万里横烟浪")
    sp.save(img, path)


def s39(path):
    """鹧鸪天·彩袖殷勤：玉钟、银灯、桃花扇、楼心月。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 216, 196))
    _grad(d, (232, 218, 190), (206, 190, 168))
    # 楼内：暗底桌与窗
    d.rectangle([0, 1040, W, H], fill=(150, 128, 102, 255))
    d.rectangle([700, 200, 1140, 580], fill=(96, 84, 68, 255))
    for j in range(3):
        d.line([(810 + j * 110, 200), (810 + j * 110, 580)], fill=(80, 70, 56, 255), width=6)
    d.line([(700, 390), (1140, 390)], fill=(80, 70, 56, 255), width=6)
    # 楼心月（窗外）
    d.ellipse([990, 450, 1090, 550], fill=(242, 232, 206, 235))
    # 桌
    d.polygon([(280, 1180), (1080, 1140), (1120, 1300), (240, 1340)], fill=(138, 112, 86, 255))
    # 玉钟
    d.polygon([(520, 1120), (590, 1120), (578, 1180), (532, 1180)], fill=(214, 226, 214, 235))
    d.line([(520, 1126), (590, 1126)], fill=(160, 186, 168, 255), width=5)
    # 银釭（银灯）
    d.line([(880, 1140), (880, 1060)], fill=(170, 168, 156, 255), width=8)
    d.polygon([(830, 1060), (930, 1060), (912, 1010), (848, 1010)], fill=(210, 208, 196, 245))
    d.ellipse([856, 1000, 904, 1040], fill=(250, 214, 140, 235))
    d.ellipse([800, 960, 960, 1090], fill=(250, 214, 140, 40))
    # 桃花扇
    d.polygon([(1080, 1090), (1180, 1010), (1200, 1110)], fill=(222, 206, 180, 240))
    for k in range(5):
        d.ellipse([1090 + k * 20, 1040 + k * 6, 1106 + k * 20, 1054 + k * 6], fill=(196, 108, 104, 220))
    # 彩袖：一抹彩色衣影在左
    d.polygon([(150, 1200), (330, 1180), (360, 1400), (120, 1420)], fill=(178, 106, 100, 150))
    d.polygon([(140, 1200), (300, 1180), (320, 1440), (110, 1450)], fill=(150, 128, 132, 60))
    sp.caption(d, "鹧鸪天 · 彩袖殷勤捧玉钟", "〔宋〕晏几道",
               ["彩袖殷勤捧玉钟，当年拚却醉颜红。", "舞低杨柳楼心月，歌尽桃花扇底风。",
                "今宵剩把银釭照，犹恐相逢是梦中。"],
               ink=(40, 36, 30), sub=(92, 82, 68), rule=(146, 104, 52), note="犹恐相逢是梦中")
    sp.save(img, path)


def s40(path):
    """临江仙·梦后楼台高锁：楼锁、帘垂、落花独立、微雨双燕、月照彩云。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 226, 208))
    _grad(d, (238, 232, 214), (208, 200, 180))
    # 地
    d.polygon([(0, 1200), (W, 1170), (W, H), (0, H)], fill=(198, 190, 164, 255))
    # 楼台高锁
    shv.house(d, 300, 1200, 340, 250, seed=1)
    d.rectangle([284, 1080, 316, 1120], fill=(74, 64, 54, 255))
    d.ellipse([290, 1096, 310, 1108], fill=(196, 168, 108, 235))
    # 帘幕低垂
    d.line([(452, 944), (740, 944)], fill=(132, 120, 100, 240), width=7)
    d.polygon([(456, 950), (736, 950), (728, 1198), (464, 1198)], fill=(214, 204, 182, 226))
    for k in range(6):
        xx = 492 + k * 44
        d.line([(xx, 962), (xx - 4, 1192)], fill=(182, 172, 150, 180), width=3)
        d.line([(xx + 12, 962), (xx + 9, 1192)], fill=(226, 218, 198, 150), width=2)
    # 落花
    import random
    r = random.Random(40)
    for k in range(9):
        cx = r.randint(120, 1180); cy = r.randint(1240, 1520)
        for j in range(5):
            ang = j * 72 + r.randint(-8, 8)
            import math
            px = cx + int(11 * math.cos(math.radians(ang))); py = cy + int(9 * math.sin(math.radians(ang)))
            d.ellipse([px - 7, py - 5, px + 7, py + 5], fill=(192, 124, 114, 205))
    # 人独立
    shv.figure(d, 700, 1290, 220)
    # 微雨与双燕
    for k in range(46):
        x = r.randint(0, W); y = r.randint(700, 1400)
        d.line([(x, y), (x - 6, y + 22)], fill=(196, 200, 196, 90), width=2)
    for (bx, by) in [(980, 860), (1030, 820)]:
        d.arc([bx - 20, by - 8, bx, by + 10], 200, 340, fill=(72, 68, 60, 240), width=4)
        d.arc([bx, by - 4, bx + 20, by + 14], 200, 340, fill=(72, 68, 60, 240), width=4)
    # 当时明月
    d.ellipse([1120, 420, 1220, 520], fill=(246, 240, 218, 220))
    d.ellipse([1096, 396, 1244, 544], fill=(246, 240, 218, 28))
    sp.caption(d, "临江仙 · 梦后楼台高锁", "〔宋〕晏几道",
               ["梦后楼台高锁，酒醒帘幕低垂。", "去年春恨却来时。", "落花人独立，微雨燕双飞。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="落花人独立 微雨燕双飞")
    sp.save(img, path)


def s41(path):
    """望江南·超然台作：超然台、半壕春水一城花、烟雨千家、新火新茶。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 230, 214))
    _grad(d, (236, 232, 214), (206, 206, 186))
    # 城与台
    shv.citywall(d, 240, 1100, 1180, 200)
    shv.tower(d, 660, 980, 240, 300, floors=2, lit=True)
    # 半壕春水
    d.polygon([(0, 1180), (W, 1160), (W, 1320), (0, 1340)], fill=(176, 192, 186, 245))
    for k in range(4):
        d.line([(0, 1200 + k * 30), (W, 1184 + k * 30)], fill=(206, 216, 210, 110), width=4)
    # 一城花：屋顶上点点
    import random
    r = random.Random(41)
    for k in range(64):
        px = r.randint(80, 1200); py = r.randint(1330, 1540)
        d.ellipse([px, py, px + 9, py + 7], fill=(198, 128, 118, 190))
    # 烟雨
    for k in range(5):
        d.ellipse([k * 280 - 40, 860 + (k % 2) * 26, k * 280 + 260, 950 + (k % 2) * 26],
                  fill=(214, 216, 206, 95))
    # 柳与草：前景
    d.polygon([(0, 1320), (W, 1300), (W, H), (0, H)], fill=(194, 190, 164, 255))
    shv.willow(d, 180, 1560, 330, seed=2)
    shv.willow(d, 1170, 1560, 300, seed=3)
    # 新火试新茶：茶炉一缕烟
    d.rectangle([900, 1360, 960, 1420], fill=(150, 122, 96, 245))
    d.line([(930, 1350), (930, 1250)], fill=(226, 222, 206, 150), width=8)
    d.ellipse([900, 1210, 964, 1264], fill=(228, 224, 208, 60))
    sp.caption(d, "望江南 · 超然台作", "〔宋〕苏轼",
               ["春未老，风细柳斜斜。", "试上超然台上看，半壕春水一城花。", "烟雨暗千家。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="半壕春水一城花")
    sp.save(img, path)


def s42(path):
    """鹊桥仙·纤云弄巧：纤云、飞星、银河、鹊桥、金风玉露。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((14, 18, 32))
    _grad(d, (10, 16, 30), (38, 32, 46))
    import random
    r = random.Random(42)
    for k in range(110):
        px = r.randint(0, W); py = r.randint(200, 1200)
        rr = r.choice([2, 2, 3, 4])
        d.ellipse([px, py, px + rr, py + rr], fill=(230, 228, 210, 190))
    # 飞星：一条斜线
    d.line([(180, 700), (520, 560)], fill=(246, 238, 200, 190), width=5)
    d.ellipse([170, 690, 196, 716], fill=(250, 244, 214, 235))
    # 纤云：几层细弧
    for k in range(6):
        d.arc([60 + k * 190, 380 + (k % 3) * 60, 400 + k * 190, 520 + (k % 3) * 60],
              200, 330, fill=(120, 120, 150, 95), width=8)
    # 银河
    for k in range(4):
        d.polygon([(60, 880 - k * 26), (W, 760 - k * 22), (W, 812 - k * 22), (60, 932 - k * 26)],
                  fill=(146, 156, 192, 26))
    for k in range(26):
        px = 80 + k * 48; py = 900 - k * 5
        d.ellipse([px, py, px + 3, py + 3], fill=(210, 214, 226, 190))
    # 鹊桥：一群鹊排成拱
    for k in range(11):
        t = k / 10
        px = 300 + t * 720
        py = 1050 - (110 * (1 - abs(t - 0.5) * 2))
        d.arc([px - 22, py - 10, px, py + 12], 200, 340, fill=(206, 202, 190, 225), width=4)
        d.arc([px, py - 4, px + 22, py + 18], 200, 340, fill=(206, 202, 190, 225), width=4)
    # 金风玉露：桥头两点露
    for (px, py) in [(300, 1060), (1020, 1060)]:
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(226, 226, 206, 190))
    sp.caption(d, "鹊桥仙 · 纤云弄巧", "〔宋〕秦观",
               ["纤云弄巧，飞星传恨，银汉迢迢暗度。", "金风玉露一相逢，便胜却人间无数。"],
               ink=(236, 230, 210), sub=(190, 190, 174), rule=(200, 174, 118), note="金风玉露一相逢")
    sp.save(img, path)


def s43(path):
    """醉花阴·薄雾浓云：帘、金兽香炉、东篱把酒、黄花、人瘦。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((230, 222, 200))
    _grad(d, (226, 216, 192), (204, 196, 172))
    # 帘：右半边垂着
    d.rectangle([988, 236, 1268, 258], fill=(150, 138, 114, 240))
    d.polygon([(992, 258), (1262, 258), (1254, 1120), (1004, 1120)], fill=(212, 202, 180, 236))
    for k in range(5):
        xx = 1026 + k * 48
        d.line([(xx, 270), (xx - 4, 1114)], fill=(186, 176, 154, 185), width=3)
    d.polygon([(1254, 300), (1274, 296), (1268, 1110), (1252, 1114)], fill=(196, 186, 164, 210))
    # 香炉：金兽
    d.ellipse([180, 1020, 340, 1140], fill=(176, 148, 98, 245))
    d.ellipse([180, 1000, 340, 1060], fill=(198, 168, 112, 245))
    d.ellipse([230, 966, 290, 1006], fill=(210, 180, 124, 245))
    # 一缕极细的烟
    d.line([(260, 960), (256, 880), (272, 800), (264, 700)], fill=(226, 220, 204, 110), width=3, joint="curve")
    # 东篱与黄花
    d.polygon([(0, 1180), (W, 1160), (W, H), (0, H)], fill=(200, 192, 166, 255))
    for k in range(6):
        d.line([(60 + k * 90, 1500), (66 + k * 90, 1230)], fill=(126, 116, 88, 235), width=5)
    d.line([(30, 1250), (560, 1236)], fill=(126, 116, 88, 235), width=7)
    import random
    r = random.Random(43)
    for k in range(26):
        px = r.randint(70, 600); py = r.randint(1300, 1520)
        d.line([(px, py), (px + 3, py - 70)], fill=(122, 128, 84, 210), width=3)
        d.ellipse([px - 9, py - 84, px + 9, py - 66], fill=(226, 196, 96, 245))
    # 人：一抹瘦影
    shv.figure(d, 860, 1480, 250, tone=(96, 84, 72))
    sp.caption(d, "醉花阴 · 薄雾浓云愁永昼", "〔宋〕李清照",
               ["薄雾浓云愁永昼，瑞脑消金兽。", "佳节又重阳，玉枕纱厨，半夜凉初透。",
                "莫道不销魂，帘卷西风，人比黄花瘦。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="人比黄花瘦")
    sp.save(img, path)


def s44(path):
    """一剪梅·红藕香残：兰舟、雁字、月满西楼、花飘水流。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 224, 206))
    _grad(d, (230, 216, 194), (200, 190, 174))
    # 水
    d.polygon([(0, 980), (W, 950), (W, 1400), (0, 1430)], fill=(172, 184, 178, 250))
    for k in range(8):
        d.line([(0, 1000 + k * 50), (W, 976 + k * 50)], fill=(200, 210, 202, 110), width=4)
    # 兰舟
    d.polygon([(560, 1170), (760, 1170), (742, 1210), (578, 1210)], fill=(96, 78, 58, 255))
    d.line([(660, 1166), (660, 1040)], fill=(92, 74, 54, 255), width=6)
    d.polygon([(662, 1042), (724, 1092), (662, 1098)], fill=(226, 216, 190, 235))
    # 西楼与月
    shv.tower(d, 1100, 980, 240, 300, floors=2, lit=True)
    d.ellipse([880, 380, 1000, 500], fill=(246, 240, 216, 225))
    d.ellipse([854, 354, 1026, 526], fill=(246, 240, 216, 26))
    # 雁字
    for k in range(5):
        bx = 300 + k * 46; by = 600 + abs(k - 2) * 26
        d.arc([bx - 18, by - 8, bx, by + 10], 200, 340, fill=(78, 72, 60, 235), width=4)
        d.arc([bx, by - 4, bx + 18, by + 14], 200, 340, fill=(78, 72, 60, 235), width=4)
    # 花飘水流
    import random
    r = random.Random(44)
    for k in range(34):
        px = r.randint(0, W); py = r.randint(1000, 1380)
        d.ellipse([px, py, px + r.randint(6, 11), py + 5], fill=(190, 116, 112, 185))
    # 岸
    d.polygon([(0, 1400), (W, 1370), (W, H), (0, H)], fill=(196, 186, 158, 255))
    sp.caption(d, "一剪梅 · 红藕香残玉簟秋", "〔宋〕李清照",
               ["红藕香残玉簟秋。", "云中谁寄锦书来？雁字回时，月满西楼。",
                "此情无计可消除，才下眉头，却上心头。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="才下眉头 却上心头")
    sp.save(img, path)


def s45(path):
    """武陵春：风住花尽、双溪、舴艋舟载愁。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 228, 210))
    _grad(d, (238, 232, 212), (206, 204, 184))
    # 溪
    d.polygon([(0, 1080), (W, 1040), (W, 1420), (0, 1460)], fill=(176, 190, 184, 250))
    for k in range(6):
        d.line([(0, 1100 + k * 56), (W, 1064 + k * 56)], fill=(204, 214, 206, 110), width=4)
    # 舴艋舟：极小的船
    d.polygon([(620, 1200), (740, 1200), (728, 1222), (632, 1222)], fill=(94, 78, 58, 255))
    d.line([(680, 1196), (680, 1116)], fill=(90, 74, 54, 255), width=4)
    d.polygon([(682, 1118), (722, 1152), (682, 1156)], fill=(222, 212, 188, 225))
    # 双溪岸与落花
    d.polygon([(0, 1440), (W, 1400), (W, H), (0, H)], fill=(198, 188, 160, 255))
    import random
    r = random.Random(45)
    for k in range(40):
        px = r.randint(0, 560); py = r.randint(1240, 1540)
        d.ellipse([px, py, px + r.randint(6, 11), py + 5], fill=(190, 126, 114, 190))
    # 半掩的窗
    shv.house(d, 1120, 1440, 320, 240, seed=12, lit=True)
    sp.caption(d, "武陵春 · 风住尘香花已尽", "〔宋〕李清照",
               ["风住尘香花已尽，日晚倦梳头。", "物是人非事事休，欲语泪先流。",
                "只恐双溪舴艋舟，载不动许多愁。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="载不动许多愁")
    sp.save(img, path)


def s46(path):
    """声声慢：黄花堆积、守着窗儿、梧桐细雨、旧雁。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((30, 30, 34))
    _grad(d, (38, 36, 40), (18, 18, 22))
    # 窗：右边亮一点
    d.rectangle([860, 620, 1240, 1180], fill=(56, 54, 52, 255))
    d.rectangle([880, 640, 1220, 1160], fill=(76, 72, 64, 255))
    d.line([(1050, 640), (1050, 1160)], fill=(44, 42, 40, 255), width=10)
    d.line([(880, 900), (1220, 900)], fill=(44, 42, 40, 255), width=10)
    # 窗外的雨
    import random
    r = random.Random(46)
    for k in range(60):
        x = r.randint(880, 1220); y = r.randint(640, 1160)
        d.line([(x, y), (x + 3, y + 30)], fill=(180, 184, 180, 90), width=2)
    # 黄花堆积
    for k in range(40):
        px = r.randint(60, 760); py = r.randint(1180, 1540)
        d.ellipse([px, py, px + 14, py + 10], fill=(214, 186, 96, 170))
    # 梧桐：一根横枝带叶
    d.line([(52, 486), (410, 540)], fill=(94, 84, 66, 255), width=15)
    for k in range(3):
        d.line([(150 + k * 40, 512 + k * 6), (190 + k * 40, 470 + k * 10)], fill=(86, 76, 60, 235), width=3)
    for k in range(3):
        bx = 150 + k * 100; by = 522 + k * 10
        d.line([(bx, by), (bx + 16, by + 66)], fill=(84, 74, 58, 255), width=5)
        shv.leaf_shape(d, bx + 28, by + 108, 50, (104, 112, 76), angle=6 + k * 8, alpha=238)
        shv.leaf_shape(d, bx - 14, by + 124, 38, (92, 100, 68), angle=-46 + k * 10, alpha=228)
    for (lx, ly, la, ls) in [(230, 1470, 22, 30), (330, 1520, -14, 24), (120, 1530, 40, 22)]:
        shv.leaf_shape(d, lx, ly, ls, (68, 70, 48), angle=la, alpha=210)
        d.line([(lx, ly), (lx + 3, ly - 8)], fill=(60, 58, 42, 200), width=2)
    # 旧雁
    for k in range(4):
        bx = 520 + k * 40; by = 380 + abs(k - 1.5) * 20
        d.arc([bx - 16, by - 8, bx, by + 10], 200, 340, fill=(120, 118, 108, 200), width=4)
    # 淡酒：一只杯
    d.polygon([(560, 1300), (610, 1300), (602, 1340), (568, 1340)], fill=(120, 116, 104, 235))
    # 人守窗
    shv.figure(d, 800, 1200, 230, tone=(26, 26, 28))
    sp.caption(d, "声声慢 · 寻寻觅觅", "〔宋〕李清照",
               ["寻寻觅觅，冷冷清清，凄凄惨惨戚戚。", "雁过也，正伤心，却是旧时相识。",
                "梧桐更兼细雨，到黄昏、点点滴滴。"],
               ink=(232, 226, 206), sub=(184, 184, 168), rule=(196, 168, 116), note="怎一个愁字了得")
    sp.save(img, path)


def s47(path):
    """渔家傲·天接云涛：云涛晓雾、星河千帆、大鹏、蓬舟。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((38, 46, 60))
    _grad(d, (30, 40, 56), (120, 116, 110))
    import random
    r = random.Random(47)
    # 云涛
    for band in range(4):
        pts = [(0, 780 + band * 46)]
        for k in range(8):
            pts.append((k * 190 + 40, 762 + band * 46 + (k % 2) * 26))
            pts.append((k * 190 + 140, 744 + band * 46 + (k % 2) * 20))
        pts += [(W, 820 + band * 46), (W, 900 + band * 46), (0, 920 + band * 46)]
        d.polygon(pts, fill=(88, 96, 108, 120 - band * 18))
    # 晓雾
    for k in range(5):
        d.ellipse([k * 300 - 60, 1000 + (k % 2) * 40, k * 300 + 280, 1100 + (k % 2) * 40],
                  fill=(150, 152, 152, 95))
    # 星河：一条斜带，带里千帆
    for k in range(4):
        d.polygon([(40, 640 + k * 30), (W - 40, 510 + k * 30), (W - 40, 556 + k * 30), (40, 686 + k * 30)],
                  fill=(150, 160, 186, 30))
    for k in range(9):
        px = 120 + k * 130; py = 600 + k * 8
        d.polygon([(px, py + 26), (px + 34, py + 26), (px + 30, py + 38), (px + 4, py + 38)],
                  fill=(62, 66, 74, 235))
        d.line([(px + 17, py + 26), (px + 17, py)], fill=(58, 62, 70, 235), width=3)
        d.polygon([(px + 18, py + 2), (px + 34, py + 18), (px + 18, py + 20)], fill=(206, 200, 184, 210))
    # 风鹏正举：两片大翅
    cx, cy = 760, 400
    d.polygon([(cx, cy), (cx - 240, cy - 130), (cx - 120, cy - 40), (cx - 190, cy + 10)],
              fill=(52, 54, 58, 245))
    d.polygon([(cx, cy), (cx + 240, cy - 150), (cx + 130, cy - 48), (cx + 200, cy + 6)],
              fill=(46, 48, 52, 245))
    d.ellipse([cx - 30, cy - 16, cx + 40, cy + 24], fill=(44, 46, 50, 250))
    d.polygon([(cx + 34, cy + 12), (cx + 78, cy + 4), (cx + 40, cy - 8)], fill=(60, 62, 66, 250))
    # 蓬舟
    d.polygon([(980, 1440), (1140, 1440), (1122, 1476), (998, 1476)], fill=(78, 70, 58, 245))
    d.line([(1060, 1436), (1060, 1330)], fill=(74, 66, 54, 245), width=5)
    d.polygon([(1062, 1332), (1112, 1380), (1062, 1386)], fill=(214, 206, 184, 225))
    sp.caption(d, "渔家傲 · 天接云涛连晓雾", "〔宋〕李清照",
               ["天接云涛连晓雾，星河欲转千帆舞。", "仿佛梦魂归帝所。", "九万里风鹏正举。"],
               ink=(234, 230, 210), sub=(186, 188, 176), rule=(198, 172, 116), note="风休住 蓬舟吹取三山去")
    sp.save(img, path)


def s48(path):
    """踏莎行·候馆梅残：梅残、溪桥柳细、行人、春山外。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 226, 206))
    _grad(d, (236, 228, 206), (208, 202, 182))
    # 春山：三层
    for k, (base, col) in enumerate([(980, (176, 178, 160)), (880, (164, 168, 152)), (800, (152, 158, 146))]):
        d.polygon([(0, base), (260, base - 90), (560, base - 30), (860, base - 110), (W, base - 40), (W, H), (0, H)],
                  fill=col + (240,))
    # 平芜
    d.polygon([(0, 1060), (W, 1020), (W, H), (0, H)], fill=(200, 192, 162, 255))
    # 候馆梅残
    shv.pavilion(d, 250, 1180, 220, 150, tone=(150, 140, 122))
    shv.plum(d, 400, 1300, 330, seed=4)
    # 溪桥柳细
    d.polygon([(600, 1120), (W, 1080), (W, 1200), (600, 1230)], fill=(182, 196, 190, 240))
    shv.bridge(d, 760, 1160, 200, 36)
    shv.willow(d, 960, 1280, 380, seed=5)
    shv.willow(d, 1140, 1300, 330, seed=6)
    # 草薰风暖：细草
    import random
    r = random.Random(48)
    for k in range(90):
        px = r.randint(0, W); py = r.randint(1240, 1540)
        d.line([(px, py), (px + r.randint(-4, 4), py - r.randint(14, 28))], fill=(152, 154, 108, 190), width=3)
    # 行人：背影在春山外
    shv.figure(d, 900, 1010, 96, tone=(84, 76, 64))
    sp.caption(d, "踏莎行 · 候馆梅残", "〔宋〕欧阳修",
               ["候馆梅残，溪桥柳细，草薰风暖摇征辔。", "离愁渐远渐无穷，迢迢不断如春水。",
                "平芜尽处是春山，行人更在春山外。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="行人更在春山外")
    sp.save(img, path)


def s49(path):
    """玉楼春·东城渐觉风光好：縠皱波纹、绿杨、红杏、斜阳晚照。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((240, 226, 198))
    _grad(d, (244, 222, 186), (226, 206, 176))
    # 水：縠皱波纹
    d.polygon([(0, 900), (W, 880), (W, 1240), (0, 1260)], fill=(180, 194, 186, 245))
    for row in range(6):
        for k in range(9):
            x = k * 150 + (row % 2) * 74; y = 930 + row * 50
            d.arc([x, y, x + 110, y + 34], 190, 350, fill=(216, 224, 212, 130), width=4)
    # 客船
    d.polygon([(240, 1090), (420, 1090), (404, 1122), (256, 1122)], fill=(96, 78, 58, 255))
    d.line([(330, 1086), (330, 1010)], fill=(92, 74, 54, 255), width=5)
    d.polygon([(332, 1012), (378, 1052), (332, 1058)], fill=(226, 216, 190, 235))
    # 岸：绿杨与红杏
    d.polygon([(0, 1230), (W, 1210), (W, H), (0, H)], fill=(200, 194, 166, 255))
    shv.willow(d, 1040, 1520, 320, seed=7)
    d.line([(720, 1500), (726, 1200)], fill=(92, 78, 60, 255), width=9)
    for k in range(4):
        d.line([(724, 1300 + k * 44), (660 + k * 16, 1236 + k * 38)], fill=(92, 78, 60, 235), width=5)
    for k in range(4):
        d.line([(726, 1290 + k * 44), (786 - k * 10, 1240 + k * 36)], fill=(92, 78, 60, 235), width=5)
    # 红杏

    import random
    r = random.Random(49)
    for k in range(24):
        px = r.randint(620, 900); py = r.randint(1160, 1330)
        d.ellipse([px, py, px + 13, py + 11], fill=(190, 84, 76, 225))
    # 斜阳
    d.ellipse([80, 560, 280, 760], fill=(244, 190, 130, 140))
    d.ellipse([20, 500, 340, 820], fill=(244, 190, 130, 26))
    sp.caption(d, "玉楼春 · 东城渐觉风光好", "〔宋〕宋祁",
               ["东城渐觉风光好，縠皱波纹迎客棹。", "绿杨烟外晓寒轻，红杏枝头春意闹。",
                "为君持酒劝斜阳，且向花间留晚照。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="红杏枝头春意闹")
    sp.save(img, path)


def s50(path):
    """浣溪沙·漠漠轻寒：小楼、画屏淡烟流水、宝帘银钩、飞花细雨。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 226, 220))
    _grad(d, (230, 230, 222), (204, 204, 198))
    # 小楼一角：左侧半楼
    shv.house(d, 300, 1240, 420, 300, seed=1)
    d.rectangle([250, 1080, 350, 1240], fill=(150, 138, 120, 255))
    # 画屏：中景一块屏，屏上淡烟与流水
    d.rectangle([470, 900, 800, 1300], fill=(196, 186, 168, 255))
    d.rectangle([486, 916, 784, 1284], fill=(214, 208, 194, 250))
    for k in range(3):
        d.arc([500 + k * 30, 960 + k * 30, 780 - k * 24, 1080 + k * 30], 200, 330, fill=(150, 154, 148, 120), width=6)
    for k in range(5):
        d.arc([500, 1140 + k * 24, 780, 1200 + k * 24], 190, 350, fill=(136, 150, 148, 110), width=5)
    # 宝帘与银钩：右
    d.line([(860, 930), (1230, 930)], fill=(140, 130, 114, 240), width=8)
    d.polygon([(866, 938), (1224, 938), (1216, 1560), (874, 1560)], fill=(214, 208, 194, 228))
    for k in range(9):
        d.line([(890 + k * 38, 950), (886 + k * 38, 1554)], fill=(190, 184, 170, 175), width=3)
    d.arc([1176, 900, 1232, 936], 340, 90, fill=(186, 186, 176, 245), width=7)
    # 飞花与细雨：左上
    import random
    r = random.Random(50)
    for k in range(30):
        px = r.randint(380, 1160); py = r.randint(560, 900)
        d.ellipse([px, py, px + 9, py + 5], fill=(200, 190, 176, 200))
    for k in range(70):
        x = r.randint(360, 1260); y = r.randint(600, 1500)
        d.line([(x, y), (x - 3, y + 18)], fill=(176, 182, 180, 80), width=2)
    sp.caption(d, "浣溪沙 · 漠漠轻寒上小楼", "〔宋〕秦观",
               ["漠漠轻寒上小楼，晓阴无赖似穷秋。", "自在飞花轻似梦，无边丝雨细如愁。"],
               ink=(42, 40, 36), sub=(90, 88, 80), rule=(146, 104, 52), note="自在飞花轻似梦")
    sp.save(img, path)


def s51(path):
    """踏莎行·郴州旅舍：雾失楼台、月迷津渡、孤馆、杜鹃斜阳、郴江绕山。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((206, 212, 214))
    _grad(d, (214, 218, 218), (188, 194, 196))
    # 远山
    d.polygon([(0, 940), (300, 800), (620, 900), (960, 780), (W, 900), (W, 1200), (0, 1200)],
              fill=(176, 184, 186, 240))
    # 雾中楼台：极淡
    shv.tower(d, 300, 1000, 220, 260, tone=(190, 194, 194), lit=False)
    for k in range(4):
        d.ellipse([k * 340 - 60, 900 + (k % 2) * 30, k * 340 + 300, 1010 + (k % 2) * 30],
                  fill=(214, 218, 218, 110))
    # 津渡与迷月
    d.polygon([(0, 1180), (W, 1150), (W, 1400), (0, 1420)], fill=(176, 190, 192, 245))
    for k in range(5):
        d.line([(0, 1200 + k * 36), (W, 1176 + k * 36)], fill=(202, 210, 210, 110), width=4)
    d.ellipse([900, 560, 1010, 670], fill=(226, 226, 216, 150))
    d.ellipse([874, 534, 1036, 696], fill=(226, 226, 216, 30))
    # 孤馆
    shv.house(d, 700, 1420, 300, 220, seed=2, tone=(150, 146, 134))
    # 斜阳一线
    d.rectangle([0, 1430, W, H], fill=(192, 188, 172, 255))
    d.ellipse([1160, 1290, 1300, 1430], fill=(220, 176, 128, 90))
    # 驿路
    d.line([(760, 1470), (1180, 1560)], fill=(174, 168, 152, 200), width=16)
    # 郴江绕山：一条水带绕过前方山
    d.polygon([(0, 1560), (420, 1500), (700, 1560), (W, 1520), (W, H), (0, H)], fill=(170, 186, 190, 245))
    sp.caption(d, "踏莎行 · 郴州旅舍", "〔宋〕秦观",
               ["雾失楼台，月迷津渡，桃源望断无寻处。", "可堪孤馆闭春寒，杜鹃声里斜阳暮。",
                "郴江幸自绕郴山，为谁流下潇湘去。"],
               ink=(40, 40, 38), sub=(84, 86, 82), rule=(146, 104, 52), note="郴江幸自绕郴山")
    sp.save(img, path)


def s52(path):
    """卜算子·我住长江头：江头江尾、一江贯通、两岸远山、共饮之水。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((228, 230, 222))
    _grad(d, (234, 234, 224), (206, 210, 202))
    # 江：斜贯画面
    d.polygon([(0, 760), (W, 960), (W, 1500), (0, 1240)], fill=(176, 192, 196, 245))
    for k in range(9):
        d.line([(0, 800 + k * 56), (W, 996 + k * 56)], fill=(204, 214, 214, 105), width=5)
    # 两岸
    d.polygon([(0, 700), (260, 690), (430, 760), (0, 800)], fill=(196, 196, 172, 255))
    d.polygon([(W, 940), (1080, 930), (940, 1000), (W, 1020)], fill=(192, 194, 172, 255))
    d.polygon([(0, 1240), (W, 1500), (W, H), (0, H)], fill=(196, 192, 166, 255))
    # 江头一枚石、江尾一叶舟
    d.ellipse([180, 660, 300, 720], fill=(168, 162, 140, 245))
    d.polygon([(980, 1010), (1120, 1020), (1104, 1052), (994, 1044)], fill=(96, 78, 58, 255))
    d.line([(1050, 1008), (1050, 930)], fill=(92, 74, 54, 255), width=5)
    d.polygon([(1052, 932), (1096, 972), (1052, 978)], fill=(224, 216, 192, 230))
    # 同饮：一只杯映在水中
    d.ellipse([600, 1120, 650, 1180], fill=(214, 210, 194, 160))
    sp.caption(d, "卜算子 · 我住长江头", "〔宋〕李之仪",
               ["我住长江头，君住长江尾。", "日日思君不见君，共饮长江水。",
                "只愿君心似我心，定不负相思意。"],
               ink=(42, 40, 36), sub=(90, 86, 78), rule=(146, 104, 52), note="共饮长江水")
    sp.save(img, path)


def s53(path):
    """青玉案·凌波不过横塘路：塘路、月桥花院琐窗、飞云、烟草风絮梅雨。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((228, 224, 210))
    _grad(d, (232, 226, 210), (202, 198, 182))
    # 塘与路
    d.polygon([(0, 1100), (W, 1070), (W, 1300), (0, 1320)], fill=(180, 192, 188, 240))
    d.line([(0, 1320), (W, 1300)], fill=(166, 156, 136, 245), width=14)
    d.polygon([(0, 1300), (W, 1280), (W, H), (0, H)], fill=(196, 188, 162, 255))
    # 月桥
    shv.bridge(d, 420, 1120, 300, 50)
    # 花院与琐窗朱户
    shv.house(d, 880, 1300, 360, 240, seed=3)
    d.rectangle([800, 1140, 960, 1300], fill=(150, 96, 72, 250))
    for k in range(3):
        d.line([(812 + k * 48, 1152), (812 + k * 48, 1288)], fill=(196, 168, 132, 210), width=3)
    # 飞云
    for k in range(4):
        d.arc([120 + k * 240, 420 + (k % 2) * 50, 460 + k * 240, 560 + (k % 2) * 50],
              200, 330, fill=(214, 210, 200, 110), width=8)
    # 一川烟草
    import random
    r = random.Random(53)
    for k in range(120):
        px = r.randint(0, W); py = r.randint(1340, 1540)
        d.line([(px, py), (px + r.randint(-5, 5), py - r.randint(16, 34))], fill=(156, 158, 118, 185), width=3)
    # 满城风絮
    for k in range(26):
        px = r.randint(80, 1240); py = r.randint(600, 1080)
        d.ellipse([px, py, px + 8, py + 6], fill=(238, 234, 220, 150))
    # 梅子黄时雨
    for k in range(54):
        x = r.randint(0, W); y = r.randint(560, 1300)
        d.line([(x, y), (x - 4, y + 26)], fill=(196, 202, 196, 85), width=2)
    sp.caption(d, "青玉案 · 凌波不过横塘路", "〔宋〕贺铸",
               ["凌波不过横塘路，但目送、芳尘去。", "试问闲愁都几许？一川烟草，满城风絮，梅子黄时雨。"],
               ink=(42, 38, 32), sub=(90, 84, 74), rule=(146, 104, 52), note="一川烟草 满城风絮")
    sp.save(img, path)


def s54(path):
    """鹧鸪天·重过阊门：城门、旧居、新垄、半死梧桐、失伴鸳鸯、空床灯。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((202, 200, 192))
    _grad(d, (208, 206, 196), (176, 176, 170))
    shv.citywall(d, 0, 620, 1180, 250, gate=200)
    # 旧居与新垄
    shv.house(d, 820, 1200, 320, 240, seed=4, tone=(140, 132, 118), lit=True)
    d.ellipse([1080, 1400, 1250, 1490], fill=(150, 140, 120, 245))
    d.rectangle([1146, 1300, 1188, 1404], fill=(136, 126, 108, 245))
    # 半死梧桐：一侧枯
    d.line([(300, 1180), (312, 1560)], fill=(110, 96, 76, 250), width=16)
    for k in range(3):
        d.line([(308, 1250 + k * 60), (232 - k * 20, 1200 + k * 60)], fill=(102, 90, 72, 235), width=6)
    for k in range(2):
        shv.leaf_shape(d, 232 - k * 22, 1188 + k * 58, 30, (108, 116, 80), angle=-30, alpha=220)
    # 白头鸳鸯：一只，独飞
    d.ellipse([700, 700, 776, 736], fill=(226, 222, 204, 240))
    d.polygon([(772, 712), (808, 722), (772, 728)], fill=(196, 178, 132, 240))
    d.arc([690, 690, 726, 720], 200, 340, fill=(214, 210, 196, 230), width=4)
    # 空床：房中一角
    d.line([(996, 1184), (1240, 1184)], fill=(120, 104, 86, 250), width=9)
    for xx in (1004, 1228):
        d.line([(xx, 1184), (xx, 1372)], fill=(120, 104, 86, 250), width=7)
    # 空床：只露右下一角，床板凉着
    d.rectangle([1130, 1270, W, 1300], fill=(126, 110, 90, 250))
    d.polygon([(1130, 1300), (W, 1300), (W, 1420), (1146, 1400)], fill=(146, 130, 110, 250))
    d.polygon([(1150, 1330), (1230, 1312), (1320, 1330), (W, 1372), (W, 1400), (1160, 1396)],
              fill=(180, 166, 144, 245))
    d.ellipse([1200, 1290, 1300, 1324], fill=(228, 218, 198, 245))
    # 帐：从上方垂下，半截
    d.polygon([(1120, 1180), (W, 1160), (W, 1300), (1124, 1306)], fill=(214, 204, 186, 120))
    # 一盏灯：床头的灯
    d.line([(1250, 1196), (1258, 1300)], fill=(120, 104, 84, 245), width=5)
    d.ellipse([1238, 1150, 1278, 1190], fill=(226, 188, 128, 180))
    d.ellipse([1230, 1142, 1286, 1198], fill=(226, 188, 128, 50))
    # 雨
    import random
    r = random.Random(54)
    for k in range(40):
        x = r.randint(700, 1200); y = r.randint(600, 1000)
        d.line([(x, y), (x - 3, y + 24)], fill=(210, 212, 206, 90), width=2)
    sp.caption(d, "鹧鸪天 · 重过阊门万事非", "〔宋〕贺铸",
               ["重过阊门万事非，同来何事不同归？", "梧桐半死清霜后，头白鸳鸯失伴飞。",
                "空床卧听南窗雨，谁复挑灯夜补衣。"],
               ink=(40, 38, 34), sub=(86, 82, 74), rule=(146, 104, 52), note="谁复挑灯夜补衣")
    sp.save(img, path)


def s55(path):
    """天仙子·水调数声：夜、沙上并禽、云破月来花弄影、帘幕遮灯。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((28, 30, 38))
    _grad(d, (24, 28, 38), (52, 50, 56))
    # 池
    d.polygon([(0, 1140), (W, 1110), (W, 1440), (0, 1470)], fill=(48, 58, 66, 255))
    for k in range(6):
        d.line([(0, 1160 + k * 40), (W, 1128 + k * 40)], fill=(76, 92, 98, 110), width=4)
    # 沙上并禽：两只
    for (px, py) in [(260, 1078), (372, 1084)]:
        d.ellipse([px, py, px + 74, py + 38], fill=(206, 204, 186, 235))
        d.polygon([(px + 70, py + 10), (px + 100, py + 20), (px + 70, py + 28)], fill=(190, 170, 128, 235))
    # 云破月来：云带断开，月露出
    for k in range(3):
        d.ellipse([40 + k * 320, 720 + (k % 2) * 30, 380 + k * 320, 830 + (k % 2) * 30],
                  fill=(60, 64, 76, 145))
    # 月：右上清出
    d.ellipse([860, 660, 1020, 820], fill=(236, 232, 210, 215))
    d.ellipse([826, 626, 1054, 854], fill=(236, 232, 210, 24))
    # 云：自左斜上，至月前断开
    for k, (x0, y0, x1, y1) in enumerate([(60, 800, 620, 900), (200, 860, 780, 950), (0, 740, 520, 830)]):
        d.ellipse([x0, y0, x1, y1], fill=(58, 62, 74, 150 - k * 16))
    d.polygon([(560, 856), (742, 826), (760, 900), (566, 926)], fill=(26, 30, 40, 255))
    # 花弄影：一枝花在月光下投出长影
    d.line([(1000, 1140), (1010, 760)], fill=(96, 86, 70, 250), width=12)
    for k in range(4):
        d.line([(1006, 860 + k * 60), (1090 + k * 30, 800 + k * 50)], fill=(92, 84, 68, 235), width=5)
        d.ellipse([1084 + k * 30, 786 + k * 50, 1112 + k * 30, 812 + k * 50], fill=(214, 196, 178, 220))
    # 影：一道淡影斜落
    d.polygon([(1014, 1140), (1052, 1140), (906, 1360), (872, 1332)], fill=(26, 30, 40, 95))
    # 重重帘幕遮灯：左侧一束灯与帘
    d.rectangle([100, 700, 340, 1120], fill=(54, 50, 48, 235))
    for k in range(5):
        d.line([(120 + k * 44, 706), (116 + k * 44, 1114)], fill=(74, 68, 62, 200), width=3)
    d.ellipse([200, 880, 246, 926], fill=(214, 172, 106, 120))
    sp.caption(d, "天仙子 · 水调数声持酒听", "〔宋〕张先",
               ["水调数声持酒听，午醉醒来愁未醒。", "沙上并禽池上暝，云破月来花弄影。"],
               ink=(232, 228, 208), sub=(186, 186, 172), rule=(198, 172, 116), note="云破月来花弄影")
    sp.save(img, path)


def s56(path):
    """青门引·乍暖还轻冷：庭院、残花中酒、画角、重门、墙头秋千影。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 220, 206))
    _grad(d, (230, 222, 204), (204, 198, 184))
    # 庭院地
    d.polygon([(0, 1200), (W, 1170), (W, H), (0, H)], fill=(196, 186, 158, 255))
    # 庭轩：左侧廊屋
    shv.house(d, 260, 1220, 380, 250, seed=5, tone=(146, 138, 120))
    # 楼头画角：右上楼角与一角
    shv.tower(d, 1080, 1160, 220, 250, floors=2, lit=False)
    d.polygon([(960, 860), (1010, 830), (1052, 862)], fill=(150, 140, 120, 245))
    # 残花中酒：地上残花、一只倒杯
    import random
    r = random.Random(56)
    for k in range(22):
        px = r.randint(420, 1000); py = r.randint(1240, 1520)
        d.ellipse([px, py, px + 12, py + 8], fill=(172, 128, 120, 190))
    d.polygon([(560, 1300), (610, 1300), (602, 1340), (568, 1340)], fill=(150, 140, 122, 240))
    # 重门：院墙上一道门洞

    # 隔墙：一道粉墙，月光在墙上送过秋千影
    d.rectangle([600, 1250, W, 1520], fill=(212, 204, 184, 250))
    d.rectangle([592, 1234, W, 1256], fill=(176, 166, 144, 250))
    d.line([(640, 1520), (640, 1256)], fill=(196, 188, 166, 245), width=9)
    # 门洞
    d.rectangle([700, 1370, 830, 1520], fill=(150, 138, 118, 245))
    d.rectangle([710, 1382, 820, 1520], fill=(104, 94, 78, 245))
    d.ellipse([764, 1452, 780, 1470], fill=(188, 168, 120, 240))
    # 影：两柱一板，压得很淡
    for xx in (1010, 1170):
        d.line([(xx, 1490), (xx + 6, 1290)], fill=(150, 140, 122, 125), width=7)
    d.line([(1012, 1300), (1178, 1300)], fill=(150, 140, 122, 125), width=8)
    d.polygon([(1026, 1352), (1168, 1352), (1178, 1372), (1016, 1372)], fill=(150, 140, 122, 125))
    for xx in (1040, 1148):
        d.line([(xx, 1352), (xx + 2, 1304)], fill=(150, 140, 122, 105), width=3)
    # 月光斜送
    d.polygon([(1000, 1440), (1260, 1440), (1100, 1530), (980, 1530)], fill=(238, 232, 214, 60))
    sp.caption(d, "青门引 · 乍暖还轻冷", "〔宋〕张先",
               ["乍暖还轻冷，风雨晚来方定。", "残花中酒，又是去年病。",
                "那堪更被明月，隔墙送过秋千影。"],
               ink=(42, 38, 32), sub=(88, 84, 76), rule=(146, 104, 52), note="隔墙送过秋千影")
    sp.save(img, path)


def s57(path):
    """苏幕遮·燎沉香：清晨荷塘、初阳、宿雨、鸟雀檐语、沉香炉。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((240, 234, 216))
    _grad(d, (246, 232, 206), (214, 218, 208))
    # 水面
    d.polygon([(0, 700), (W, 680), (W, 1420), (0, 1450)], fill=(184, 198, 196, 245))
    for k in range(6):
        d.line([(0, 720 + k * 60), (W, 700 + k * 60)], fill=(212, 222, 216, 105), width=5)
    # 荷叶：一一风荷举
    import random
    r = random.Random(57)
    for k in range(9):
        cx = 120 + k * 130 + r.randint(-16, 16)
        cy = 900 + (k % 3) * 110 + r.randint(-10, 10)
        sz = r.randint(80, 110)
        d.line([(cx, cy + sz), (cx, cy + sz + 60)], fill=(122, 140, 104, 235), width=5)
        # 叶：扁圆带缺口
        d.ellipse([cx - sz, cy - sz * 0.5, cx + sz, cy + sz * 0.5], fill=(126, 152, 108, 240))
        d.line([(cx - sz, cy), (cx + sz, cy)], fill=(104, 130, 90, 220), width=3)
    # 初阳与宿雨：叶上水珠
    d.ellipse([1120, 420, 1240, 540], fill=(246, 210, 150, 150))
    for k in range(16):
        px = r.randint(100, 1200); py = r.randint(830, 1000)
        d.ellipse([px, py, px + 7, py + 7], fill=(240, 244, 238, 220))
    # 檐与鸟雀
    d.rectangle([0, 240, 420, 320], fill=(146, 134, 112, 245))
    d.rectangle([0, 320, 420, 520], fill=(178, 168, 146, 240))
    for (bx, by) in [(300, 620), (370, 590)]:
        d.ellipse([bx, by, bx + 26, by + 18], fill=(96, 88, 74, 240))
        d.polygon([(bx + 24, by + 6), (bx + 42, by + 10), (bx + 24, by + 16)], fill=(180, 152, 96, 240))
    # 沉香炉
    d.ellipse([560, 1430, 680, 1500], fill=(150, 128, 100, 245))
    d.line([(620, 1424), (626, 1300)], fill=(226, 224, 212, 110), width=7)
    sp.caption(d, "苏幕遮 · 燎沉香", "〔宋〕周邦彦",
               ["燎沉香，消溽暑。鸟雀呼晴，侵晓窥檐语。", "叶上初阳干宿雨，水面清圆，一一风荷举。"],
               ink=(42, 40, 34), sub=(90, 86, 76), rule=(146, 104, 52), note="水面清圆 一一风荷举")
    sp.save(img, path)


def s58(path):
    """少年游·并刀如水：锦帐、兽烟、刀盐橙、笙、三更霜。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((236, 214, 188))
    _grad(d, (242, 222, 198), (214, 190, 170))
    # 锦帐：左一幅
    d.polygon([(0, 660), (300, 660), (286, 1240), (0, 1240)], fill=(176, 132, 112, 245))
    for k in range(3):
        d.line([(48 + k * 84, 676), (40 + k * 84, 1234)], fill=(198, 158, 136, 200), width=6)
    d.rectangle([0, 642, 306, 666], fill=(146, 106, 88, 245))
    # 案：桌上一应
    d.rectangle([480, 1120, 1180, 1160], fill=(140, 112, 84, 250))
    d.rectangle([500, 1160, 520, 1400], fill=(130, 104, 78, 245))
    d.rectangle([1140, 1160, 1160, 1400], fill=(130, 104, 78, 245))
    # 并刀
    d.polygon([(540, 1110), (700, 1100), (700, 1120), (540, 1128)], fill=(178, 184, 186, 245))
    d.line([(690, 1102), (720, 1104)], fill=(120, 106, 88, 245), width=8)
    # 盐碟
    d.ellipse([740, 1080, 830, 1122], fill=(236, 232, 220, 250))
    d.ellipse([750, 1090, 820, 1114], fill=(246, 246, 240, 250))
    # 橙
    d.ellipse([860, 1050, 960, 1140], fill=(226, 152, 84, 250))
    d.line([(908, 1052), (912, 1030)], fill=(110, 92, 70, 245), width=5)
    # 笙
    for k in range(5):
        d.line([(1040 + k * 12, 1140), (1052 + k * 12, 1020)], fill=(186, 160, 112, 245), width=8)
    # 兽炉与烟
    d.ellipse([300, 1200, 440, 1300], fill=(150, 132, 104, 245))
    d.line([(370, 1194), (374, 1040), (386, 940)], fill=(232, 226, 210, 90), width=9)
    # 窗外三更与霜：右侧一角
    d.rectangle([1180, 520, 1328, 1000], fill=(86, 96, 106, 245))
    d.rectangle([1196, 536, 1314, 984], fill=(126, 140, 150, 240))
    d.line([(1255, 536), (1255, 984)], fill=(90, 100, 110, 245), width=8)
    for k in range(22):
        d.line([(1200 + (k * 37) % 110, 900 - (k * 23) % 340), (1196 + (k * 37) % 110, 960 - (k * 23) % 340)],
               fill=(228, 232, 232, 120), width=2)
    sp.caption(d, "少年游 · 并刀如水", "〔宋〕周邦彦",
               ["并刀如水，吴盐胜雪，纤手破新橙。", "低声问：向谁行宿？", "马滑霜浓，不如休去，直是少人行。"],
               ink=(40, 36, 30), sub=(86, 78, 68), rule=(146, 104, 52), note="马滑霜浓 不如休去")
    sp.save(img, path)


def s59(path):
    """眼儿媚·杨柳丝丝：柳丝、烟、海棠、梨花、秦楼、丁香豆蔻。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((236, 232, 218))
    _grad(d, (242, 232, 214), (214, 210, 196))
    # 地
    d.polygon([(0, 1240), (W, 1220), (W, H), (0, H)], fill=(200, 194, 166, 255))
    # 柳丝
    shv.willow(d, 220, 1540, 420, seed=8)
    # 烟缕
    for k in range(4):
        d.arc([80 + k * 260, 700 + (k % 2) * 40, 380 + k * 260, 820 + (k % 2) * 40],
              200, 330, fill=(212, 210, 200, 110), width=9)
    # 秦楼
    shv.house(d, 980, 1280, 340, 240, seed=6, tone=(150, 142, 124), lit=True)
    # 海棠（未雨：红花未落）
    import random
    r = random.Random(59)
    d.line([(500, 1300), (516, 1000), (532, 920)], fill=(104, 88, 68, 245), width=9)
    for (bx, by, dx, dy) in [(520, 1040, 86, -46), (524, 1000, -74, -40), (528, 960, 92, -30), (530, 940, -40, -54)]:
        d.line([(bx, by), (bx + dx, by + dy)], fill=(100, 86, 66, 235), width=4)
        for j in range(7):
            px = bx + dx + (j % 3 - 1) * 16 + r.randint(-4, 4)
            py = by + dy + (j // 3) * 14 + r.randint(-4, 4)
            for kk in range(5):
                import math
                a = kk * 72
                d.ellipse([px + int(7 * math.cos(math.radians(a))) - 5, py + int(6 * math.sin(math.radians(a))) - 4,
                           px + int(7 * math.cos(math.radians(a))) + 5, py + int(6 * math.sin(math.radians(a))) + 4],
                          fill=(206, 126, 124, 235))
    # 梨花（先雪：白）
    d.line([(716, 1310), (724, 1010), (708, 930)], fill=(108, 96, 76, 245), width=8)
    for (bx, by, dx, dy) in [(718, 1050, 78, -40), (720, 1010, -70, -36), (714, 970, 84, -26), (710, 940, -44, -50)]:
        d.line([(bx, by), (bx + dx, by + dy)], fill=(104, 92, 72, 235), width=4)
        for j in range(7):
            px = bx + dx + (j % 3 - 1) * 15 + r.randint(-4, 4)
            py = by + dy + (j // 3) * 13 + r.randint(-4, 4)
            for kk in range(5):
                import math
                a = kk * 72 + 20
                d.ellipse([px + int(6 * math.cos(math.radians(a))) - 5, py + int(5 * math.sin(math.radians(a))) - 4,
                           px + int(6 * math.cos(math.radians(a))) + 5, py + int(5 * math.sin(math.radians(a))) + 4],
                          fill=(246, 242, 228, 240))
    # 丁香枝
    d.line([(1150, 1560), (1156, 1200)], fill=(100, 88, 70, 245), width=8)
    for k in range(4):
        d.line([(1154, 1260 + k * 60), (1220 - k * 10, 1220 + k * 52)], fill=(96, 84, 66, 235), width=4)
        for j in range(6):
            d.ellipse([1214 - k * 10 + (j % 3) * 10 - 4, 1210 + k * 52 + (j // 3) * 12,
                       1214 - k * 10 + (j % 3) * 10 + 4, 1220 + k * 52 + (j // 3) * 12], fill=(168, 150, 186, 235))
    # 豆蔻梢
    d.line([(400, 1560), (406, 1420)], fill=(110, 130, 92, 245), width=7)
    for k in range(3):
        d.ellipse([396 + k * 8, 1400 + k * 12, 424 + k * 8, 1430 + k * 12], fill=(208, 196, 152, 240))
    sp.caption(d, "眼儿媚 · 杨柳丝丝弄轻柔", "〔宋〕王雱",
               ["杨柳丝丝弄轻柔，烟缕织成愁。", "而今往事难重省，归梦绕秦楼。",
                "相思只在，丁香枝上，豆蔻梢头。"],
               ink=(42, 38, 32), sub=(90, 84, 72), rule=(146, 104, 52), note="丁香枝上 豆蔻梢头")
    sp.save(img, path)


def s70(path):
    """满江红·怒发冲冠：高楼凭栏、雨歇、仰天长啸的脊背。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((238, 206, 176))
    _grad(d, (246, 222, 190), (204, 164, 134))
    # 层云翻卷
    for k in range(5):
        d.ellipse([80 + k * 230, 520 + (k % 2) * 40, 460 + k * 210, 620 + (k % 2) * 50],
                  fill=(206, 168, 138, 120))
    # 高楼台基
    d.rectangle([280, 1300, 1060, 1776], fill=(140, 114, 88, 250))
    d.rectangle([280, 1300, 1060, 1340], fill=(158, 130, 102, 250))
    d.rectangle([280, 1284, 1060, 1310], fill=(166, 136, 108, 250))
    # 人：按剑仰首的脊背（先画，被栏半掩）
    shv.figure(d, 660, 1290, 250, tone=(58, 48, 40), back=True, staff=False)
    d.line([(640, 1170), (622, 1320)], fill=(60, 50, 42, 230), width=6)
    # 栏杆
    for k in range(9):
        d.line([(330 + k * 80, 1290), (330 + k * 80, 1150)], fill=(120, 96, 74, 245), width=8)
    d.line([(318, 1150), (1040, 1150)], fill=(120, 96, 74, 245), width=11)
    d.line([(318, 1216), (1040, 1216)], fill=(120, 96, 74, 245), width=8)
    # 敞轩顶：两坡
    d.polygon([(250, 1152), (1090, 1142), (1060, 1068), (282, 1078)], fill=(110, 90, 72, 250))
    d.polygon([(282, 1078), (1060, 1068), (1034, 1028), (308, 1038)], fill=(98, 80, 64, 250))
    # 台下廊柱，把「高楼」立起来
    for k in range(4):
        d.line([(360 + k * 200, 1300), (360 + k * 200, 1150)], fill=(112, 92, 72, 245), width=12)
    # 远山一抹
    d.polygon([(0, 900), (300, 846), (700, 904), (1040, 850), (W, 890), (W, 930), (0, 940)],
              fill=(196, 168, 146, 180))
    # 雨丝与积水
    for k in range(40):
        x = 60 + k * 32; y = 700 + (k % 7) * 70
        d.line([(x, y), (x - 8, y + 30)], fill=(176, 150, 126, 120), width=2)
    d.line([(300, 1342), (1042, 1340)], fill=(118, 96, 76, 200), width=3)
    sp.caption(d, "满江红 · 怒发冲冠", "〔旧题宋〕岳飞",
               ["怒发冲冠，凭栏处、潇潇雨歇。", "抬望眼、仰天长啸，壮怀激烈。",
                "三十功名尘与土，八千里路云和月。", "待从头、收拾旧山河，朝天阙。"],
               ink=(54, 40, 30), sub=(104, 80, 60), rule=(150, 96, 50), note="八千里路云和月")
    sp.save(img, path)


def s71(path):
    """六州歌头·长淮望断：长淮一线、关塞残平、隔水毡帐与猎火。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((224, 224, 210))
    _grad(d, (230, 228, 214), (196, 200, 190))
    # 远山
    d.polygon([(0, 640), (260, 560), (560, 640), (900, 540), (W, 620), (W, 700), (0, 700)],
              fill=(186, 190, 176, 230))
    # 淮河
    d.polygon([(0, 940), (W, 910), (W, 1170), (0, 1200)], fill=(168, 184, 188, 245))
    for k in range(6):
        d.line([(0, 960 + k * 40), (W, 932 + k * 40)], fill=(202, 210, 208, 110), width=4)
    # 关塞残平：断墙
    for x0, x1, h in [(180, 520, 70), (156, 210, 110)]:
        d.rectangle([x0, 900 - h, x1, 940], fill=(150, 142, 122, 245))
        d.line([(x0, 900 - h), (x1, 900 - h)], fill=(128, 120, 102, 235), width=6)
    # 隔水毡帐
    for k in range(4):
        tx = 720 + k * 140
        d.pieslice([tx, 852, tx + 100, 952], 180, 360, fill=(126, 112, 92, 245))
        d.rectangle([tx, 902, tx + 100, 918], fill=(118, 104, 86, 245))
        d.rectangle([tx + 38, 872, tx + 62, 918], fill=(86, 76, 62, 245))
        d.line([(tx + 50, 908), (tx + 50, 922)], fill=(86, 76, 62, 240), width=3)
    # 猎火
    for k in range(5):
        d.ellipse([760 + k * 100, 880, 776 + k * 100, 896], fill=(238, 150, 70, 235))
    # 牛羊
    for k in range(3):
        bx = 600 + k * 54
        d.ellipse([bx, 912, bx + 34, 930], fill=(150, 142, 124, 245))
        d.line([(bx + 6, 928), (bx + 4, 944)], fill=(140, 132, 116, 240), width=3)
        d.line([(bx + 28, 928), (bx + 30, 944)], fill=(140, 132, 116, 240), width=3)
    sp.caption(d, "六州歌头 · 长淮望断", "〔宋〕张孝祥",
               ["长淮望断，关塞莽然平。", "隔水毡乡，落日牛羊下，区脱纵横。",
                "看名王宵猎，骑火一川明。", "闻道中原遗老，常南望、翠葆霓旌。"],
               ink=(40, 42, 38), sub=(86, 90, 82), rule=(142, 104, 54), note="长淮望断")
    sp.save(img, path)


def s72(path):
    """贺新郎·送胡邦衡：南浦柳岸、对床夜语、举杯听歌。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((216, 222, 220))
    _grad(d, (226, 228, 222), (190, 200, 200))
    # 远山
    d.polygon([(0, 720), (300, 650), (700, 730), (1040, 640), (W, 700), (W, 800), (0, 800)],
              fill=(178, 188, 184, 230))
    # 江
    d.polygon([(0, 900), (W, 880), (W, 1240), (0, 1270)], fill=(160, 180, 186, 245))
    # 星月
    d.ellipse([980, 520, 1080, 620], fill=(246, 240, 218, 235))
    for k in range(9):
        d.ellipse([120 + k * 90, 500 + (k % 3) * 50, 132 + k * 90, 512 + (k % 3) * 50], fill=(246, 242, 224, 200))
    # 岸柳
    for k in range(3):
        shv.willow(d, 120 + k * 90, 1250, 380 + k * 20, tone=(96, 104, 80), leaf=(120, 132, 92), seed=k)
    # 小舟与举杯人
    d.polygon([(760, 1120), (960, 1116), (944, 1156), (776, 1160)], fill=(78, 66, 50, 245))
    shv.figure(d, 820, 1116, 120, tone=(52, 48, 42), back=True)
    shv.figure(d, 890, 1116, 112, tone=(62, 56, 48), back=True)
    d.rectangle([898, 1050, 916, 1074], fill=(214, 206, 186, 240))
    sp.caption(d, "贺新郎 · 送胡邦衡待制", "〔宋〕张元干",
               ["梦绕神州路。怅秋风、连营画角，故宫离黍。", "更南浦，送君去。",
                "回首对床夜语。雁不到、书成谁与。", "举大白，听金缕。"],
               ink=(40, 44, 42), sub=(84, 88, 84), rule=(140, 108, 60), note="举大白，听金缕")
    sp.save(img, path)


def s73(path):
    """燕山亭·北行见杏花：北地杏枝、薄瓣、双燕、故宫不见。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((236, 232, 216))
    _grad(d, (238, 234, 220), (200, 198, 184))
    # 北地远山
    d.polygon([(0, 820), (260, 700), (620, 800), (980, 690), (W, 780), (W, 900), (0, 900)],
              fill=(190, 188, 174, 235))
    # 杏枝自右上斜下
    d.line([(1328, 640), (1000, 900), (760, 980)], fill=(110, 96, 78, 245), width=14)
    for k in range(4):
        d.line([(1000 + k * 6, 900 - k * 40), (900 + k * 20, 830 - k * 30)], fill=(112, 98, 80, 240), width=7)
    # 杏花
    import random as r
    for k in range(28):
        cx = 640 + r.randint(0, 620); cy = 700 + r.randint(0, 300)
        ax = 14 + r.randint(0, 8)
        d.ellipse([cx - ax, cy - ax * 0.8, cx + ax, cy + ax * 0.8], fill=(248, 222, 220, 238))
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(196, 132, 120, 220))
    # 双燕
    for bx, by in [(880, 780), (940, 760)]:
        d.arc([bx - 22, by - 10, bx, by + 12], 200, 340, fill=(60, 56, 50, 235), width=5)
        d.arc([bx, by - 4, bx + 22, by + 18], 200, 340, fill=(60, 56, 50, 235), width=5)
    # 落瓣
    for k in range(9):
        d.ellipse([520 + k * 60, 1000 + (k % 3) * 60, 540 + k * 60, 1012 + (k % 3) * 60], fill=(240, 210, 206, 220))
    sp.caption(d, "燕山亭 · 北行见杏花", "〔宋〕赵佶",
               ["裁剪冰绡，轻叠数重，淡著燕脂匀注。", "易得凋零，更多少、无情风雨。",
                "天遥地远，万水千山，知他故宫何处。", "和梦也、新来不做。"],
               ink=(48, 40, 34), sub=(96, 84, 72), rule=(150, 106, 58), note="知他故宫何处")
    sp.save(img, path)


def s74(path):
    """满庭芳·山抹微云：山腰横云、征棹、寒鸦、孤村灯火。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((238, 228, 208))
    _grad(d, (242, 230, 208), (206, 196, 176))
    # 山与微云
    d.polygon([(0, 900), (200, 760), (420, 860), (620, 700), (860, 820), (W, 760), (W, 1120), (0, 1140)],
              fill=(186, 188, 168, 240))
    d.ellipse([60, 700, 420, 760], fill=(238, 232, 216, 150))
    d.ellipse([380, 660, 760, 720], fill=(238, 232, 216, 140))
    # 衰草天际
    for k in range(16):
        d.line([(k * 88, 900), (k * 88 + 10, 870)], fill=(160, 154, 132, 200), width=3)
    # 谯门
    shv.tower(d, 1120, 940, 200, 200, floors=1, tone=(140, 128, 108))
    # 江与船
    d.polygon([(0, 1120), (W, 1100), (W, 1400), (0, 1420)], fill=(166, 186, 190, 245))
    d.polygon([(520, 1180), (700, 1176), (686, 1214), (534, 1218)], fill=(80, 68, 52, 245))
    d.line([(600, 1176), (600, 1110)], fill=(78, 66, 50, 245), width=5)
    # 寒鸦
    for k in range(11):
        bx = 780 + k * 34; by = 980 - (k % 3) * 30
        d.arc([bx - 14, by - 6, bx, by + 8], 205, 335, fill=(66, 60, 52, 230), width=4)
        d.arc([bx, by - 2, bx + 14, by + 12], 205, 335, fill=(66, 60, 52, 230), width=4)
    # 孤村灯火
    for k in range(4):
        d.ellipse([150 + k * 60, 1090, 164 + k * 60, 1104], fill=(232, 170, 86, 235))
    sp.caption(d, "满庭芳 · 山抹微云", "〔宋〕秦观",
               ["山抹微云，天连衰草，画角声断谯门。", "斜阳外，寒鸦万点，流水绕孤村。",
                "销魂。当此际，香囊暗解，罗带轻分。", "伤情处，高城望断，灯火已黄昏。"],
               ink=(46, 40, 34), sub=(94, 84, 70), rule=(148, 106, 56), note="山抹微云")
    sp.save(img, path)


def s75(path):
    """桂枝香·金陵怀古：澄江似练、翠峰如簇、酒旗斜矗、六朝流水。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((228, 230, 216))
    _grad(d, (234, 234, 220), (198, 204, 190))
    # 翠峰如簇
    RIDGES = [[(0, 860), (60, 700), (120, 760), (190, 620), (260, 820), (300, 860)],
              [(270, 860), (330, 740), (390, 680), (450, 780), (500, 720), (560, 860)],
              [(520, 860), (590, 760), (650, 640), (720, 780), (760, 860)],
              [(740, 860), (800, 700), (860, 760), (930, 660), (1000, 800), (1040, 860)]]
    for pts in RIDGES:
        d.polygon(pts + [(pts[-1][0], 880), (pts[0][0], 880)], fill=(140, 154, 122, 245))
    # 澄江似练
    d.polygon([(0, 880), (W, 860), (W, 1230), (0, 1260)], fill=(186, 200, 198, 245))
    for k in range(7):
        d.line([(0, 900 + k * 46), (W, 878 + k * 46)], fill=(214, 222, 218, 120), width=5)
    # 归帆去棹
    for k in range(3):
        fx = 300 + k * 260
        d.polygon([(fx - 26, 1050), (fx + 56, 1046), (fx + 44, 1076), (fx - 14, 1080)], fill=(84, 72, 56, 245))
        d.polygon([(fx + 2, 1024), (fx + 34, 1020), (fx + 30, 1052), (fx + 4, 1054)], fill=(222, 218, 204, 240))
        d.line([(fx + 18, 1020), (fx + 18, 920)], fill=(94, 82, 64, 240), width=4)
    # 酒旗斜矗
    d.line([(1080, 1240), (1074, 1090)], fill=(120, 100, 78, 245), width=6)
    d.polygon([(1074, 1100), (1160, 1120), (1150, 1170), (1068, 1150)], fill=(198, 150, 92, 240))
    # 城楼一角
    shv.tower(d, 240, 1420, 240, 200, floors=2, tone=(138, 126, 106))
    sp.caption(d, "桂枝香 · 金陵怀古", "〔宋〕王安石",
               ["登临送目，正故国晚秋，天气初肃。", "千里澄江似练，翠峰如簇。",
                "六朝旧事随流水，但寒烟衰草凝绿。", "至今商女，时时犹唱，后庭遗曲。"],
               ink=(40, 42, 38), sub=(86, 88, 82), rule=(142, 104, 54), note="千里澄江似练")
    sp.save(img, path)


def s76(path):
    """浪淘沙令·伊吕两衰翁：渭水钓叟、田垄耕佣，两翁相望。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 228, 208))
    _grad(d, (234, 232, 214), (196, 200, 184))
    # 远山
    d.polygon([(0, 780), (320, 690), (700, 780), (1020, 690), (W, 760), (W, 860), (0, 860)],
              fill=(180, 186, 164, 235))
    # 田垄
    d.polygon([(0, 1180), (W, 1140), (W, 1430), (0, 1460)], fill=(170, 174, 140, 245))
    for k in range(7):
        d.line([(0, 1200 + k * 36), (W, 1164 + k * 36)], fill=(148, 152, 118, 210), width=5)
    # 渭水
    d.polygon([(0, 1000), (420, 990), (430, 1150), (0, 1170)], fill=(170, 188, 190, 245))
    # 钓叟
    shv.figure(d, 200, 1000, 190, tone=(56, 50, 44), back=True, hat=True)
    d.line([(214, 900), (300, 700)], fill=(104, 92, 74, 235), width=5)
    # 耕佣
    shv.figure(d, 900, 1180, 190, tone=(58, 52, 44), back=True)
    d.line([(914, 1080), (1000, 1120)], fill=(112, 100, 80, 235), width=6)
    sp.caption(d, "浪淘沙令 · 伊吕两衰翁", "〔宋〕王安石",
               ["伊吕两衰翁，历遍穷通。", "一为钓叟一耕佣。", "若使当时身不遇，老了英雄。",
                "汤武偶相逢，风虎云龙。"],
               ink=(40, 42, 36), sub=(86, 88, 80), rule=(142, 104, 54), note="若使当时身不遇")
    sp.save(img, path)


def s77(path):
    """鹧鸪天·西都作：洛阳酒楼、梅枝、云阙远影，人不肯归。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((240, 232, 214))
    _grad(d, (242, 234, 216), (204, 198, 180))
    # 玉楼金阙：远处宫阙剪影
    d.rectangle([0, 1010, W, 1076], fill=(206, 200, 182, 190))
    for k in range(3):
        cx = 390 + k * 250
        d.rectangle([cx - 70, 830, cx + 70, 1010], fill=(200, 194, 174, 205))
        for j in range(3):
            d.rectangle([cx - 54 + j * 36, 880, cx - 34 + j * 36, 988], fill=(186, 180, 160, 200))
        d.polygon([(cx - 96, 830), (cx + 96, 830), (cx + 70, 776), (cx - 70, 776)],
                  fill=(192, 186, 166, 205))

    # 地面
    d.rectangle([0, 1180, W, H], fill=(216, 208, 186))
    # 酒桌
    d.rectangle([520, 1240, 900, 1270], fill=(122, 106, 82, 245))
    d.line([(560, 1270), (560, 1400)], fill=(114, 98, 76, 240), width=8)
    d.line([(860, 1270), (860, 1400)], fill=(114, 98, 76, 240), width=8)
    # 酒壶与杯
    d.ellipse([620, 1180, 690, 1242], fill=(198, 190, 168, 245))
    d.rectangle([640, 1150, 668, 1184], fill=(190, 182, 160, 245))
    d.ellipse([730, 1216, 758, 1240], fill=(212, 204, 182, 245))
    # 插梅
    d.line([(800, 1240), (820, 1130)], fill=(104, 92, 74, 240), width=5)
    for k in range(6):
        d.ellipse([796 + k * 6, 1100 + k * 12, 816 + k * 6, 1114 + k * 12], fill=(196, 96, 92, 235))
    # 人倚桌
    shv.figure(d, 480, 1400, 220, tone=(52, 46, 40), back=True)
    sp.caption(d, "鹧鸪天 · 西都作", "〔宋〕朱敦儒",
               ["我是清都山水郎，天教分付与疏狂。", "诗万首，酒千觞。几曾着眼看侯王。",
                "玉楼金阙慵归去，且插梅花醉洛阳。"],
               ink=(44, 40, 34), sub=(92, 84, 70), rule=(148, 106, 56), note="且插梅花醉洛阳")
    sp.save(img, path)


def s78(path):
    """酹江月·和友驿中言别：驿舍、江水、残月、丹心。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((206, 210, 212))
    _grad(d, (216, 218, 216), (176, 184, 190))
    # 江
    d.polygon([(0, 960), (W, 940), (W, 1300), (0, 1320)], fill=(150, 168, 178, 245))
    for k in range(6):
        d.line([(0, 980 + k * 46), (W, 958 + k * 46)], fill=(190, 200, 204, 110), width=4)
    # 一线青山
    d.polygon([(0, 940), (W, 920), (W, 946), (0, 966)], fill=(122, 138, 120, 235))
    # 驿舍
    shv.house(d, 260, 1420, 380, 260, tone=(126, 118, 102))
    d.rectangle([196, 1290, 240, 1350], fill=(232, 176, 96, 220))
    # 残月
    d.ellipse([900, 520, 1010, 630], fill=(246, 240, 218, 235))
    d.ellipse([900, 500, 1020, 600], fill=(216, 218, 216, 245))
    # 杜鹃枝
    d.line([(1080, 1420), (1140, 1120)], fill=(92, 84, 68, 240), width=9)
    d.line([(1110, 1250), (1220, 1190)], fill=(92, 84, 68, 235), width=6)
    for k in range(4):
        d.ellipse([1180 + k * 18, 1170 + k * 8, 1204 + k * 18, 1186 + k * 8], fill=(150, 170, 136, 230))
    # 人北望
    shv.figure(d, 700, 1320, 200, tone=(48, 44, 40), back=True)
    sp.caption(d, "酹江月 · 和友驿中言别", "〔宋〕文天祥",
               ["乾坤能大，算蛟龙元不是池中物。", "江流如此，方来还有英杰。",
                "镜里朱颜都变尽，只有丹心难灭。", "故人应念，杜鹃枝上残月。"],
               ink=(38, 42, 46), sub=(84, 88, 90), rule=(134, 106, 64), note="只有丹心难灭")
    sp.save(img, path)


def s79(path):
    """千秋岁引·秋景：寒砧别馆、孤城画角、燕雁与月。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((222, 218, 202))
    _grad(d, (232, 226, 208), (188, 186, 172))
    # 孤城角楼
    d.rectangle([820, 900, 1240, 1240], fill=(160, 152, 132, 245))
    d.rectangle([860, 820, 1010, 900], fill=(150, 142, 122, 245))
    d.polygon([(826, 826), (935, 748), (1044, 826)], fill=(130, 122, 104, 245))
    d.polygon([(845, 826), (835, 846), (1035, 846), (1025, 826)], fill=(112, 104, 88, 245))
    for k in range(4):
        d.line([(880 + k * 40, 820), (880 + k * 40, 900)], fill=(118, 110, 92, 240), width=5)
    for k in range(5):
        d.rectangle([850 + k * 80, 880, 872 + k * 80, 916], fill=(120, 112, 96, 240))
    # 别馆
    shv.house(d, 300, 1420, 420, 280, tone=(120, 112, 96))
    # 寒砧
    d.rectangle([520, 1320, 660, 1360], fill=(142, 132, 112, 245))
    d.line([(540, 1320), (560, 1250)], fill=(118, 108, 90, 240), width=6)
    # 燕子东去
    for bx, by in [(520, 780), (580, 800)]:
        d.arc([bx - 20, by - 8, bx, by + 12], 200, 340, fill=(66, 60, 52, 230), width=4)
        d.arc([bx, by - 2, bx + 20, by + 18], 200, 340, fill=(66, 60, 52, 230), width=4)
    # 雁南来
    for k in range(3):
        d.arc([680 + k * 46, 860 + k * 20, 700 + k * 46, 878 + k * 20], 205, 335, fill=(74, 68, 58, 225), width=4)
        d.arc([700 + k * 46, 864 + k * 20, 720 + k * 46, 882 + k * 20], 205, 335, fill=(74, 68, 58, 225), width=4)
    # 月
    d.ellipse([1060, 620, 1150, 710], fill=(246, 242, 222, 235))
    sp.caption(d, "千秋岁引 · 秋景", "〔宋〕王安石",
               ["别馆寒砧，孤城画角，一派秋声入寥廓。", "东归燕从海上去，南来雁向沙头落。",
                "当初谩留华表语，而今误我秦楼约。", "梦阑时，酒醒后，思量著。"],
               ink=(46, 42, 34), sub=(94, 86, 72), rule=(148, 106, 56), note="一派秋声入寥廓")
    sp.save(img, path)


def s80(path):
    """行香子·过七里濑：一叶舟双桨、鱼鹭、三重山如画屏。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 234, 228))
    _grad(d, (232, 238, 230), (196, 208, 200))
    # 远山长
    d.polygon([(0, 760), (320, 640), (700, 740), (1040, 640), (W, 730), (W, 820), (0, 820)],
              fill=(186, 196, 182, 230))
    # 云山乱：一段云带横过山腰
    d.polygon([(0, 706), (320, 698), (700, 712), (W, 700), (W, 744), (620, 738), (240, 750), (0, 748)],
              fill=(232, 238, 230, 170))
    # 晓山青：近一层山
    d.polygon([(0, 1000), (120, 900), (300, 940), (430, 850), (600, 960), (760, 880),
               (900, 960), (1080, 860), (W, 940), (W, 1040), (0, 1050)],
              fill=(150, 172, 148, 245))
    # 水
    d.polygon([(0, 1000), (W, 980), (W, 1420), (0, 1450)], fill=(176, 198, 198, 245))
    for k in range(7):
        d.line([(0, 1016 + k * 46), (W, 996 + k * 46)], fill=(208, 220, 218, 120), width=4)
    # 一叶舟与双桨
    d.polygon([(430, 1180), (640, 1174), (620, 1220), (452, 1224)], fill=(74, 64, 50, 245))
    d.line([(480, 1180), (420, 1120)], fill=(96, 84, 66, 240), width=5)
    d.line([(600, 1180), (660, 1120)], fill=(96, 84, 66, 240), width=5)
    shv.figure(d, 520, 1180, 96, tone=(52, 46, 40), back=True)
    # 鱼翻藻鉴
    for k in range(3):
        bx = 760 + k * 60
        d.arc([bx, 1120, bx + 50, 1156], 190, 350, fill=(120, 146, 140, 230), width=5)
    # 鹭点烟汀
    d.ellipse([900, 1100, 1180, 1124], fill=(206, 214, 206, 190))
    for k in range(2):
        ex = 980 + k * 70
        d.ellipse([ex - 12, 1074, ex + 16, 1096], fill=(242, 240, 230, 245))
        d.line([(ex + 2, 1084), (ex + 20, 1066)], fill=(242, 240, 230, 245), width=6)
        d.line([(ex - 2, 1096), (ex - 4, 1130)], fill=(226, 224, 210, 240), width=3)
        d.line([(ex + 8, 1096), (ex + 10, 1130)], fill=(226, 224, 210, 240), width=3)
    sp.caption(d, "行香子 · 过七里濑", "〔宋〕苏轼",
               ["一叶舟轻，双桨鸿惊。水天清、影湛波平。", "鱼翻藻鉴，鹭点烟汀。",
                "重重似画，曲曲如屏。", "但远山长，云山乱，晓山青。"],
               ink=(40, 44, 40), sub=(86, 92, 86), rule=(140, 106, 58), note="晓山青")
    sp.save(img, path)


def s60(path):
    """如梦令·遥夜沉沉如水：驿亭深闭、鼠窥灯、霜寒侵被、门外马嘶。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((26, 30, 36))
    _grad(d, (30, 34, 42), (18, 20, 26))
    # 驿亭：深闭的门
    shv.pavilion(d, 700, 1400, 380, 260, tone=(58, 56, 52))
    d.rectangle([604, 1180, 796, 1400], fill=(40, 38, 36, 255))
    d.line([(700, 1190), (700, 1390)], fill=(30, 30, 30, 255), width=4)
    # 灯与鼠
    d.ellipse([846, 1236, 906, 1296], fill=(226, 186, 122, 200))
    d.ellipse([832, 1222, 920, 1310], fill=(226, 186, 122, 40))
    d.polygon([(760, 1350), (820, 1338), (826, 1362), (766, 1366)], fill=(70, 66, 58, 240))
    d.arc([760, 1336, 782, 1352], 200, 340, fill=(52, 50, 44, 240), width=3)
    # 霜与风线
    import random
    r = random.Random(60)
    for k in range(70):
        x = r.randint(0, W); y = r.randint(700, 1500)
        d.line([(x, y), (x + 26, y + 12)], fill=(150, 158, 168, 40), width=2)
    for k in range(30):
        px = r.randint(0, W); py = r.randint(1300, 1560)
        d.ellipse([px, py, px + 3, py + 3], fill=(212, 218, 224, 150))
    # 门外马与人
    shv.figure(d, 1180, 1420, 210, tone=(34, 34, 36))
    d.ellipse([250, 1330, 420, 1380], fill=(44, 42, 40, 255))
    d.polygon([(250, 1352), (222, 1330), (226, 1372)], fill=(42, 40, 38, 255))
    for (lx, ly) in [(290, 1380), (380, 1380)]:
        d.line([(lx, ly), (lx - 6, 1440)], fill=(38, 36, 34, 255), width=6)
    sp.caption(d, "如梦令 · 遥夜沉沉如水", "〔宋〕秦观",
               ["遥夜沉沉如水，风紧驿亭深闭。", "梦破鼠窥灯，霜送晓寒侵被。", "无寐，无寐，门外马嘶人起。"],
               ink=(228, 224, 206), sub=(178, 180, 170), rule=(190, 166, 114), note="霜送晓寒侵被")
    sp.save(img, path)


def s61(path):
    """念奴娇·赤壁怀古：大江、赤壁、乱石穿空、惊涛拍岸、卷起千堆雪。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 216, 198))
    _grad(d, (232, 220, 200), (200, 190, 176))
    # 江天
    d.polygon([(0, 620), (W, 600), (W, 1240), (0, 1280)], fill=(176, 186, 186, 245))
    for k in range(7):
        d.line([(0, 660 + k * 46), (W, 634 + k * 46)], fill=(206, 214, 212, 105), width=5)
    # 赤壁：赭色崖
    # 赤壁：自左出水，岩体褶与裂
    d.polygon([(0, 700), (150, 660), (250, 700), (300, 820), (330, 980), (420, 1120),
               (430, 1260), (0, 1290)], fill=(174, 108, 84, 250))
    d.polygon([(150, 660), (250, 700), (230, 800), (130, 760)], fill=(196, 132, 98, 245))
    for k in range(9):
        d.line([(40 + k * 40, 1270), (120 + k * 30, 720 + k * 18)], fill=(146, 88, 68, 225), width=5)
    for k in range(3):
        d.line([(90 + k * 110, 1260), (200 + k * 60, 940)], fill=(128, 76, 58, 215), width=3)
    # 乱石穿空：崖脚参差的石尖
    for k, (bx, bw, bh) in enumerate([(520, 150, 240), (700, 120, 300), (860, 170, 200)]):
        d.polygon([(bx, 1120), (bx + bw * 0.18, 1120 - bh * 0.86), (bx + bw * 0.40, 1120 - bh * 0.58),
                   (bx + bw * 0.56, 1120 - bh * 0.92), (bx + bw * 0.80, 1120 - bh * 0.40),
                   (bx + bw, 1120)], fill=(146, 134, 114, 245))
        d.line([(bx + bw * 0.40, 1120 - bh * 0.55), (bx + bw * 0.46, 1118)], fill=(122, 110, 94, 220), width=4)
    # 惊涛拍岸：波浪涌到崖脚
    for k in range(3):
        d.arc([90 + k * 96, 1140, 380 + k * 96, 1230], 200, 340, fill=(238, 236, 226, 215), width=10)
        d.arc([110 + k * 96, 1156, 360 + k * 96, 1222], 200, 340, fill=(212, 214, 206, 190), width=6)
    # 江岸
    d.polygon([(0, 1240), (W, 1200), (W, H), (0, H)], fill=(192, 180, 152, 255))
    sp.caption(d, "念奴娇 · 赤壁怀古", "〔宋〕苏轼",
               ["大江东去，浪淘尽，千古风流人物。", "乱石穿空，惊涛拍岸，卷起千堆雪。",
                "人生如梦，一尊还酹江月。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="大江东去 浪淘尽")
    sp.save(img, path)


def s62(path):
    """江城子·密州出猎：平冈千骑、牵黄擎苍、雕弓如满月、射天狼。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((232, 222, 200))
    _grad(d, (238, 226, 202), (208, 194, 170))
    # 平冈
    d.polygon([(0, 1000), (420, 930), (900, 980), (W, 950), (W, 1240), (0, 1280)], fill=(198, 190, 162, 250))
    d.polygon([(0, 1240), (W, 1200), (W, H), (0, H)], fill=(190, 180, 150, 255))
    # 千骑：一排小人
    for k in range(9):
        shv.figure(d, 260 + k * 96, 1000 - (k % 3) * 8, 84, tone=(86, 74, 60))
    # 犬与鹰
    d.ellipse([180, 1010, 250, 1046], fill=(176, 138, 84, 245))
    d.polygon([(180, 1016), (162, 1002), (168, 1028)], fill=(170, 132, 80, 245))
    for lx in (200, 226):
        d.line([(lx, 1044), (lx - 4, 1080)], fill=(150, 118, 74, 245), width=5)
    d.polygon([(300, 900), (374, 886), (352, 924)], fill=(96, 90, 82, 245))
    # 雕弓如满月
    d.arc([860, 560, 1160, 860], 300, 60, fill=(120, 96, 70, 250), width=16)
    d.line([(1008, 574), (1008, 846)], fill=(112, 106, 96, 235), width=3)
    d.line([(1008, 574), (1180, 700)], fill=(120, 106, 84, 245), width=6)
    # 天狼
    for k in range(4):
        d.line([(1150 + k * 30, 380 + k * 18), (1174 + k * 30, 396 + k * 18)], fill=(220, 200, 160, 150), width=5)
    d.ellipse([1220, 330, 1264, 374], fill=(236, 206, 150, 190))
    sp.caption(d, "江城子 · 密州出猎", "〔宋〕苏轼",
               ["老夫聊发少年狂，左牵黄，右擎苍。", "千骑卷平冈。", "会挽雕弓如满月，西北望，射天狼。"],
               ink=(42, 38, 32), sub=(92, 84, 72), rule=(146, 104, 52), note="千骑卷平冈")
    sp.save(img, path)


def s63(path):
    """定风波·莫听穿林打叶声：雨中竹杖芒鞋、蓑衣、山头斜照、回首。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((228, 230, 220))
    _grad(d, (234, 232, 218), (204, 206, 192))
    # 山林
    for k, (base, col) in enumerate([(900, (168, 176, 158)), (860, (156, 166, 150))]):
        d.polygon([(0, base), (300, base - 120), (700, base - 40), (W, base - 130), (W, H), (0, H)],
                  fill=col + (238,))
    # 竹：几竿
    for k in range(3):
        bx = 230 + k * 130
        d.line([(bx, 1520), (bx + 10, 900)], fill=(96, 88, 70, 245), width=13)
        for j in range(3):
            d.line([(bx + 8, 1060 + j * 90), (bx + 96 + j * 10, 990 + j * 80)], fill=(92, 84, 66, 235), width=6)
            shv.leaf_shape(d, bx + 104 + j * 10, 982 + j * 80, 18, (108, 116, 84), angle=-20, alpha=225)
        shv.leaf_shape(d, bx + 18, 930, 30, (112, 120, 86), angle=8, alpha=225)
    # 竹杖芒鞋的行人
    shv.figure(d, 760, 1450, 230, tone=(74, 70, 60))
    d.line([(820, 1420), (884, 1000)], fill=(140, 118, 88, 245), width=8)
    # 蓑
    d.polygon([(726, 1220), (800, 1200), (812, 1300), (720, 1320)], fill=(186, 166, 122, 200))
    # 雨
    import random
    r = random.Random(63)
    for k in range(110):
        x = r.randint(-40, W); y = r.randint(500, 1560)
        d.line([(x, y), (x - 14, y + 46)], fill=(168, 178, 176, 130), width=3)
    # 山头斜照
    d.ellipse([1120, 560, 1260, 700], fill=(238, 196, 140, 120))
    d.ellipse([1080, 520, 1300, 740], fill=(238, 196, 140, 26))
    sp.caption(d, "定风波 · 莫听穿林打叶声", "〔宋〕苏轼",
               ["莫听穿林打叶声，何妨吟啸且徐行。", "竹杖芒鞋轻胜马，谁怕？一蓑烟雨任平生。",
                "也无风雨也无晴。"],
               ink=(42, 40, 34), sub=(90, 88, 78), rule=(146, 104, 52), note="一蓑烟雨任平生")
    sp.save(img, path)


def s64(path):
    """临江仙·夜饮东坡：夜江、倚杖者、紧闭的门、小舟。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((32, 34, 40))
    _grad(d, (36, 38, 44), (20, 22, 28))
    # 江
    d.polygon([(0, 1180), (W, 1150), (W, 1500), (0, 1530)], fill=(30, 40, 48, 255))
    for k in range(7):
        d.line([(0, 1200 + k * 44), (W, 1170 + k * 44)], fill=(58, 74, 82, 120), width=4)
    # 屋舍与门
    shv.house(d, 320, 1180, 400, 260, seed=7, tone=(64, 60, 54), lit=False)
    d.rectangle([236, 1040, 404, 1180], fill=(44, 42, 38, 255))
    # 倚杖的人
    shv.figure(d, 600, 1200, 220, tone=(30, 30, 34), staff=True)
    # 小舟
    d.polygon([(1080, 1300), (1220, 1296), (1204, 1322), (1092, 1324)], fill=(40, 38, 36, 255))
    d.line([(1150, 1296), (1150, 1230)], fill=(40, 38, 36, 255), width=4)
    # 月
    d.ellipse([980, 520, 1080, 620], fill=(228, 226, 208, 170))
    sp.caption(d, "临江仙 · 夜饮东坡醒复醉", "〔宋〕苏轼",
               ["夜饮东坡醒复醉，归来仿佛三更。", "敲门都不应，倚杖听江声。",
                "小舟从此逝，江海寄余生。"],
               ink=(228, 224, 206), sub=(178, 180, 170), rule=(190, 166, 114), note="江海寄余生")
    sp.save(img, path)


def s65(path):
    """江城子·记梦：孤坟短松冈、明月、小窗梳妆。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((220, 222, 216))
    _grad(d, (226, 226, 218), (196, 198, 194))
    # 松冈
    d.polygon([(0, 1160), (380, 1080), (860, 1120), (W, 1070), (W, 1420), (0, 1440)], fill=(186, 190, 172, 245))
    for k in range(5):
        shv.pine(d, 160 + k * 230, 1260, 220 + (k % 2) * 50, tone=(96, 106, 88))
    # 孤坟
    d.ellipse([520, 1240, 720, 1330], fill=(172, 164, 142, 245))
    d.rectangle([612, 1130, 656, 1250], fill=(150, 140, 118, 245))
    # 明月
    d.ellipse([980, 400, 1100, 520], fill=(240, 236, 218, 200))
    d.ellipse([956, 376, 1124, 544], fill=(240, 236, 218, 26))
    # 小轩窗与梳妆的人
    d.rectangle([150, 620, 470, 900], fill=(202, 196, 180, 255))
    d.rectangle([166, 636, 454, 884], fill=(216, 210, 194, 245))
    d.line([(310, 636), (310, 884)], fill=(198, 190, 174, 235), width=5)
    shv.figure(d, 250, 860, 170, tone=(120, 108, 92))
    # 泪：几点
    for (px, py) in [(560, 1000), (580, 1030), (600, 1060)]:
        d.ellipse([px, py, px + 5, py + 9], fill=(206, 212, 212, 180))
    sp.caption(d, "江城子 · 乙卯正月二十日夜记梦", "〔宋〕苏轼",
               ["十年生死两茫茫，不思量，自难忘。", "小轩窗，正梳妆。相顾无言，惟有泪千行。",
                "料得年年肠断处，明月夜，短松冈。"],
               ink=(42, 40, 34), sub=(90, 88, 78), rule=(146, 104, 52), note="明月夜 短松冈")
    sp.save(img, path)


def s66(path):
    """破阵子·壮词：挑灯看剑、连营号角、分炙、弓如霹雳、白发。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((34, 32, 34))
    _grad(d, (40, 36, 36), (22, 22, 24))
    # 连营：一排帐篷
    for k in range(6):
        cx = 180 + k * 180
        d.polygon([(cx - 90, 1320), (cx, 1180), (cx + 90, 1320)], fill=(70, 64, 56, 245))
        d.polygon([(cx - 90, 1320), (cx + 90, 1320), (cx + 84, 1336), (cx - 84, 1336)], fill=(56, 52, 46, 245))
        d.line([(cx, 1180), (cx, 1100)], fill=(86, 78, 66, 245), width=3)
        if k % 2 == 0:
            d.ellipse([cx - 6, 1300, cx + 6, 1312], fill=(214, 176, 116, 200))
    # 火光
    d.ellipse([600, 1420, 760, 1520], fill=(214, 152, 96, 140))
    # 剑与灯
    d.line([(300, 1440), (330, 1180)], fill=(178, 186, 190, 240), width=7)
    d.line([(292, 1456), (316, 1444)], fill=(120, 104, 84, 245), width=10)
    d.ellipse([264, 1160, 320, 1216], fill=(226, 186, 120, 190))
    # 弓如满月
    d.arc([860, 620, 1200, 960], 300, 60, fill=(120, 96, 70, 250), width=14)
    d.line([(1030, 634), (1030, 946)], fill=(150, 146, 136, 235), width=3)
    # 霹雳
    for k in range(3):
        d.line([(1040 + k * 26, 700 + k * 40), (1090 + k * 26, 740 + k * 40)], fill=(220, 212, 176, 120), width=4)
    sp.caption(d, "破阵子 · 为陈同甫赋壮词以寄之", "〔宋〕辛弃疾",
               ["醉里挑灯看剑，梦回吹角连营。", "马作的卢飞快，弓如霹雳弦惊。",
                "可怜白发生！"],
               ink=(230, 226, 206), sub=(180, 182, 170), rule=(196, 170, 116), note="可怜白发生")
    sp.save(img, path)


def s67(path):
    """南乡子·登京口北固亭：北固亭临江、长江滚滚、神州在望不见处。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 228, 220))
    _grad(d, (232, 230, 218), (206, 208, 200))
    # 远岸：神州方向的淡影
    d.polygon([(0, 700), (300, 670), (620, 710), (900, 680), (W, 700), (W, 760), (0, 760)],
              fill=(200, 204, 198, 200))
    # 长江
    d.polygon([(0, 800), (W, 780), (W, 1400), (0, 1430)], fill=(174, 190, 194, 245))
    for k in range(8):
        d.line([(0, 820 + k * 60), (W, 796 + k * 60)], fill=(206, 214, 212, 105), width=5)
    # 北固山与亭
    d.polygon([(700, 1000), (900, 760), (1120, 880), (1328, 820), (W, 1000), (W, 1200), (700, 1200)],
              fill=(176, 178, 156, 245))
    shv.pavilion(d, 960, 790, 300, 190, tone=(132, 122, 104))
    # 江上舟
    d.polygon([(400, 1080), (520, 1076), (508, 1100), (412, 1102)], fill=(78, 66, 50, 245))
    d.line([(460, 1076), (460, 1010)], fill=(76, 64, 48, 245), width=4)
    sp.caption(d, "南乡子 · 登京口北固亭有怀", "〔宋〕辛弃疾",
               ["何处望神州？满眼风光北固楼。", "千古兴亡多少事？悠悠。不尽长江滚滚流。",
                "生子当如孙仲谋。"],
               ink=(42, 40, 34), sub=(90, 88, 78), rule=(146, 104, 52), note="不尽长江滚滚流")
    sp.save(img, path)


def s68(path):
    """永遇乐·京口北固亭怀古：江山、残台、斜阳草树、祠前神鸦。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((226, 220, 202))
    _grad(d, (234, 222, 200), (200, 192, 172))
    # 江山
    d.polygon([(0, 860), (300, 760), (700, 840), (1020, 740), (W, 820), (W, 1100), (0, 1100)],
              fill=(178, 178, 156, 245))
    d.polygon([(0, 1090), (W, 1060), (W, 1320), (0, 1350)], fill=(184, 190, 174, 240))
    # 残台：舞榭歌台的台基
    d.rectangle([420, 1180, 760, 1240], fill=(150, 138, 118, 250))
    for k in range(3):
        d.line([(440 + k * 110, 1180), (440 + k * 110, 1080)], fill=(142, 130, 110, 245), width=10)
    d.polygon([(420, 1080), (760, 1080), (740, 1040), (440, 1040)], fill=(158, 146, 126, 245))
    # 斜阳草树
    d.ellipse([40, 560, 180, 700], fill=(236, 186, 126, 120))
    shv.pine(d, 980, 1240, 300, tone=(92, 100, 82))
    # 佛狸祠：小祠与神鸦
    shv.pavilion(d, 1160, 1420, 240, 160, tone=(140, 128, 110))
    for (bx, by) in [(1060, 1150), (1100, 1120), (1200, 1140)]:
        d.arc([bx - 18, by - 8, bx, by + 10], 200, 340, fill=(60, 56, 50, 235), width=4)
        d.arc([bx, by - 4, bx + 18, by + 14], 200, 340, fill=(60, 56, 50, 235), width=4)
    sp.caption(d, "永遇乐 · 京口北固亭怀古", "〔宋〕辛弃疾",
               ["千古江山，英雄无觅，孙仲谋处。", "斜阳草树，寻常巷陌，人道寄奴曾住。",
                "凭谁问：廉颇老矣，尚能饭否？"],
               ink=(42, 38, 32), sub=(90, 84, 74), rule=(146, 104, 52), note="气吞万里如虎")
    sp.save(img, path)


def s69(path):
    """水龙吟·登建康赏心亭：楚天清秋、远山、落日楼头、断鸿、拍栏。"""
    W, H = sp.W, sp.H
    img, d = sp.canvas((228, 226, 212))
    _grad(d, (236, 228, 208), (206, 204, 190))
    # 江天
    d.polygon([(0, 860), (W, 840), (W, 1200), (0, 1230)], fill=(178, 190, 192, 245))
    for k in range(5):
        d.line([(0, 880 + k * 60), (W, 856 + k * 60)], fill=(206, 214, 210, 100), width=5)
    # 远山如玉簪螺髻
    for k, (cx, cy, r) in enumerate([(300, 740, 90), (420, 720, 70), (520, 750, 60)]):
        d.polygon([(cx - r, 860), (cx, cy), (cx + r, 860)], fill=(150, 158, 152, 235))
    d.ellipse([640, 740, 760, 800], fill=(146, 154, 148, 235))
    # 城楼一角与栏杆
    d.rectangle([800, 900, 1328, 1000], fill=(150, 140, 120, 250))
    for k in range(9):
        d.line([(820 + k * 56, 900), (820 + k * 56, 840)], fill=(142, 132, 112, 245), width=8)
    d.line([(800, 840), (1328, 840)], fill=(160, 150, 130, 245), width=10)
    # 落日
    d.ellipse([1080, 520, 1220, 660], fill=(240, 194, 130, 130))
    # 断鸿
    d.arc([940, 620, 1000, 680], 200, 340, fill=(80, 74, 64, 230), width=6)
    d.arc([998, 626, 1058, 686], 200, 340, fill=(80, 74, 64, 230), width=6)
    # 拍栏的人与吴钩
    shv.figure(d, 900, 900, 200, tone=(48, 44, 40))
    d.line([(920, 880), (960, 760)], fill=(172, 180, 184, 235), width=6)
    sp.caption(d, "水龙吟 · 登建康赏心亭", "〔宋〕辛弃疾",
               ["楚天千里清秋，水随天去秋无际。", "落日楼头，断鸿声里，江南游子。",
                "把吴钩看了，栏杆拍遍，无人会，登临意。"],
               ink=(42, 40, 34), sub=(90, 88, 78), rule=(146, 104, 52), note="栏杆拍遍")
    sp.save(img, path)


# 弱项重绘：061/062/063/068/070/071/075/079（实现见 paint_fix.py）
try:
    from paint_fix import (s61 as _s61, s62 as _s62, s63 as _s63, s68 as _s68,
                           s70 as _s70, s71 as _s71, s75 as _s75, s79 as _s79)
    s61, s62, s63, s68, s70, s71, s75, s79 = _s61, _s62, _s63, _s68, _s70, _s71, _s75, _s79
except Exception as _e:
    print("paint_fix not loaded:", _e)


if __name__ == "__main__":
    which = sys.argv[1:] or ["001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "011", "012", "013", "014", "015", "016", "017", "018", "019", "020", "021", "022", "023", "024", "025", "026", "027", "028", "029", "030", "031", "032", "033", "034", "035", "036", "037", "038", "039", "040", "041", "042", "043", "044", "045", "046", "047", "048", "049", "050", "051", "052", "053", "054", "055", "056", "057", "058", "059", "060", "061", "062", "063", "064", "065", "066", "067", "068", "069", "070", "071", "072", "073", "074", "075", "076", "077", "078", "079", "080"]
    fns = {"001": s1, "002": s2, "003": s3, "004": s4, "005": s5, "006": s6, "007": s7, "008": s8, "009": s9, "010": s10, "011": s11, "012": s12, "013": s13, "014": s14, "015": s15, "016": s16, "017": s17, "018": s18, "019": s19, "020": s20, "021": s21, "022": s22, "023": s23, "024": s24, "025": s25, "026": s26, "027": s27, "028": s28, "029": s29, "030": s30, "031": s31, "032": s32, "033": s33, "034": s34, "035": s35, "036": s36, "037": s37, "038": s38, "039": s39, "040": s40, "041": s41, "042": s42, "043": s43, "044": s44, "045": s45, "046": s46, "047": s47, "048": s48, "049": s49, "050": s50, "051": s51, "052": s52, "053": s53, "054": s54, "055": s55, "056": s56, "057": s57, "058": s58, "059": s59, "060": s60, "061": s61, "062": s62, "063": s63, "064": s64, "065": s65, "066": s66, "067": s67, "068": s68, "069": s69, "070": s70, "071": s71, "072": s72, "073": s73, "074": s74, "075": s75, "076": s76, "077": s77, "078": s78, "079": s79, "080": s80}
    for w in which:
        p = os.path.join(OUT, f"第{w}课.png")
        fns[w](p)
        print("ok", p)
