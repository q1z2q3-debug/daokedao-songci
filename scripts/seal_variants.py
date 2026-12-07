# -*- coding: utf-8 -*-
"""「润泽」印样三版：三点水化作水流，右旁以意象构形。
v1 水脉（行书）／v2 河图（界格）／v3 篆意（圆转）
"""
import os, math
from xml.sax.saxutils import escape
from seal_brush import stroke, to_path, RED, INK

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

W = 9  # 主笔画基宽

def water(style):
    """左侧三点水。x 6..34，y 12..90。"""
    S = []
    if style == "meander":              # 一笔连成的河，三起三伏
        S.append(stroke([(26, 12), (20, 24), (26, 36), (20, 50), (26, 62), (20, 74), (25, 88)],
                        [9, 11, 10, 12, 10, 12, 6]))
        S.append(stroke([(31, 34), (35, 29)], [4, 1]))      # 水花
        S.append(stroke([(31, 64), (35, 59)], [4, 1]))
    elif style == "bands":              # 三道水纹，横看如河面
        for y, x0, x1, w in ((20, 8, 33, 7), (46, 7, 34, 8), (72, 8, 33, 7)):
            S.append(stroke([(x0, y), ((x0 + x1) / 2, y - 3), (x1, y + 2)], [3, w, 2]))
        S.append(stroke([(30, 20), (31, 78)], [2, 2]))      # 水脉贯下
    else:                               # sealS 圆转篆意
        S.append(stroke([(24, 12), (20, 26), (24, 42), (20, 58), (24, 74), (21, 88)],
                        [7, 9, 8, 9, 8, 6]))
        for y in (26, 50, 74):                              # 波磔
            S.append(stroke([(24, y), (31, y - 4), (34, y - 2)], [5, 4, 2]))
    return S

def you_run(style):
    """润之右：门＋王。"""
    S = []
    if style == "brush":
        S.append(stroke([(44, 14), (40, 50), (41, 86)], [W + 3, W + 1, 6]))
        S.append(stroke([(44, 14), (80, 13), (84, 21), (84, 60), (82, 79), (71, 86)],
                        [W + 2, W + 1, W + 1, 8, 6, 3]))
        for y in (33, 53, 72):
            S.append(stroke([(50, y), (74, y - 1)], [7, 6]))
        S.append(stroke([(62, 31), (62, 77)], [7, 5]))
    elif style == "grid":               # 界格：门作方框，王作三道玉梁
        S.append(stroke([(43, 16), (42, 84)], [6, 6]))
        S.append(stroke([(43, 16), (87, 16)], [6, 6]))
        S.append(stroke([(87, 16), (87, 84)], [6, 4]))
        for y in (34, 54, 74):
            S.append(stroke([(52, y), (78, y)], [5, 5]))
        S.append(stroke([(65, 32), (65, 76)], [5, 5]))
    else:                               # round：拱门＋圆转王
        S.append(stroke([(45, 86), (42, 40), (46, 16), (66, 12), (82, 18), (85, 42), (84, 86)],
                        [6, 9, 8, 8, 8, 8, 5]))
        for y in (40, 58, 74):
            S.append(stroke([(53, y), (74, y - 2)], [7, 6]))
        S.append(stroke([(64, 36), (63, 80)], [7, 5]))
    return S

def you_ze(style):
    """泽之右：又＋二＋丨。"""
    S = []
    if style == "brush":
        S.append(stroke([(44, 20), (72, 18), (51, 46)], [W + 2, W + 1, 4]))
        S.append(stroke([(48, 30), (74, 50), (79, 58)], [6, 8, 3]))
        S.append(stroke([(44, 62), (81, 61)], [8, 6]))
        S.append(stroke([(47, 78), (80, 77)], [7, 5]))
        S.append(stroke([(64, 56), (63, 92)], [8, 4]))
    elif style == "grid":               # 交叉梁＋两道横梁＋中枢
        S.append(stroke([(45, 18), (80, 18)], [5, 5]))
        S.append(stroke([(80, 18), (54, 46)], [5, 5]))
        S.append(stroke([(48, 28), (79, 54)], [5, 5]))
        S.append(stroke([(45, 64), (81, 64)], [5, 5]))
        S.append(stroke([(47, 80), (79, 80)], [5, 5]))
        S.append(stroke([(63, 54), (63, 92)], [5, 4]))
    else:
        S.append(stroke([(46, 20), (72, 18), (50, 44)], [8, 8, 4]))
        S.append(stroke([(50, 28), (76, 48), (80, 56)], [5, 7, 3]))
        S.append(stroke([(45, 62), (79, 61)], [7, 5]))
        S.append(stroke([(47, 77), (79, 76)], [6, 4]))
        S.append(stroke([(62, 56), (61, 90)], [8, 3]))
    return S

def build(style_w, style_r, size=120, pad=8):
    S = water(style_w) + you_run(style_r)
    Y = water(style_w) + you_ze(style_r)
    inner = size - pad * 2
    m = inner * 0.065
    gap = inner * 0.05
    cell = (inner - m * 2 - gap) / 2
    x0, y0 = pad + m, pad + m
    k = cell / 96.0
    paths, circles = [], []
    for char_polys, cy in ((S, y0 + cell / 2), (Y, y0 + cell + gap + cell / 2)):
        for poly, cap in char_polys:
            paths.append(to_path([(x0 + (px - 50) * k + cell / 2, cy + (py - 50) * k) for px, py in poly]))
            circles += [(x0 + (c[0] - 50) * k + cell / 2, cy + (c[1] - 50) * k, c[2] * k) for c in cap]
    body = "".join('<path d="%s"/>' % escape(d) for d in paths)
    body += "".join('<circle cx="%.2f" cy="%.2f" r="%.2f"/>' % c for c in circles)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <rect width="{size}" height="{size}" fill="{RED}"/>
  <rect x="{pad + m/2:.2f}" y="{pad + m/2:.2f}" width="{size - 2*pad - m:.2f}" height="{size - 2*pad - m:.2f}"
        fill="none" stroke="{INK}" stroke-width="{max(1.0, size*0.012):.2f}"/>
  <g fill="{INK}" stroke="none" shape-rendering="geometricPrecision">{body}</g>
</svg>
'''

VARIANTS = {
    "v1": ("meander", "brush", "水脉·行书"),
    "v2": ("bands", "grid", "河图·界格"),
    "v3": ("sealS", "round", "篆意·圆转"),
}

if __name__ == "__main__":
    for k, (w, r, _) in VARIANTS.items():
        p = os.path.join(ROOT, "assets", f"seal_{k}.svg")
        with open(p, "w", encoding="utf-8") as f:
            f.write(build(w, r))
        print(p)
