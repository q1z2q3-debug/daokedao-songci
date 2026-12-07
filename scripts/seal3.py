# -*- coding: utf-8 -*-
"""「润泽」印样三版：右旁取毛笔楷字形，左侧三点水化作水流。
v1 水脉（一笔河流）／v2 河纹（三道横波）／v3 篆流（竖S波磔）
"""
import os
from xml.sax.saxutils import escape
from sealkit import Face
from seal_brush import stroke, to_path, RED, INK

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F_KAI = os.path.join(ROOT, "assets", "fonts", "MaShanZheng-Regular.ttf")

def water(style):
    S = []
    if style == "meander":
        S.append(stroke([(26, 10), (19, 24), (26, 38), (19, 52), (26, 66), (19, 80), (25, 90)],
                        [7, 10, 9, 11, 9, 10, 4]))
        S.append(stroke([(29, 30), (34, 24)], [5, 1]))
        S.append(stroke([(29, 58), (34, 52)], [5, 1]))
        S.append(stroke([(29, 84), (33, 80)], [4, 1]))
    elif style == "bands":
        for y, w in ((24, 7), (50, 8), (76, 7)):
            S.append(stroke([(5, y + 1), (16, y - 3), (26, y), (36, y - 2)],
                            [1, w, w * 0.8, 1], caps=False))
    else:
        S.append(stroke([(24, 10), (20, 24), (25, 40), (20, 56), (25, 72), (22, 90)],
                        [6, 9, 8, 9, 8, 5]))
        for y in (24, 48, 72):
            S.append(stroke([(25, y), (32, y - 5), (36, y - 3)], [6, 5, 2]))
    return S

COMP = {  # 右旁组件：字 → 目标框 (x0,y0,x1,y1)，100 格坐标（y 向下）
    "润": [("门", (42, 12, 96, 92)), ("王", (60, 36, 82, 76))],
    "泽": [("又", (46, 14, 84, 44)), ("干", (48, 52, 84, 94))],
}

def place(d, bb, rect):
    x0, y0, x1, y1 = rect
    gw, gh = bb[2] - bb[0], bb[3] - bb[1]
    k = min((x1 - x0) / gw, (y1 - y0) / gh)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    gx, gy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    return (d, k, cx - gx * k, cy + gy * k)

def build(style, size=120, pad=8):
    face = Face(F_KAI)
    inner = size - pad * 2
    m = inner * 0.065
    gap = inner * 0.05
    cell = (inner - 2 * m - gap) / 2
    k0 = cell / 100.0
    def X(px, x0): return x0 + px * k0
    def Y(py, y0): return y0 + py * k0

    parts, col = [], []
    yA = pad + m
    for idx, ch in enumerate(("润", "泽")):
        cy0 = yA + idx * (cell + gap)
        cx0 = pad + m
        for poly, cap in water(style):
            parts.append(to_path([(X(px, cx0), Y(py, cy0)) for px, py in poly]))
            col += [(X(c[0], cx0), Y(c[1], cy0), c[2] * k0) for c in cap]
        for gch, rect in COMP[ch]:
            r = face.sk(gch)
            if not r:
                continue
            d, bb, _ = r
            dd, k, tx, ty = place(d, bb, rect)
            parts.append(("GLYPH", dd, k * k0, X(tx, cx0), Y(ty, cy0)))

    body = ""
    for p in parts:
        if isinstance(p, tuple):
            _, d, s, tx, ty = p
            body += f'<path d="{escape(d)}" transform="translate({tx:.2f},{ty:.2f}) scale({s:.4f},{-s:.4f})"/>'
        else:
            body += f'<path d="{escape(p)}"/>'
    body += "".join('<circle cx="%.2f" cy="%.2f" r="%.2f"/>' % c for c in col)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <rect width="{size}" height="{size}" fill="{RED}"/>
  <rect x="{pad + m/2:.2f}" y="{pad + m/2:.2f}" width="{size - 2*pad - m:.2f}" height="{size - 2*pad - m:.2f}"
        fill="none" stroke="{INK}" stroke-width="{max(1.0, size*0.012):.2f}"/>
  <g fill="{INK}" stroke="none" shape-rendering="geometricPrecision">{body}</g>
</svg>
'''

if __name__ == "__main__":
    for name, style in (("v1", "meander"), ("v2", "bands"), ("v3", "scal")):
        p = os.path.join(ROOT, "assets", f"seal_{name}.svg")
        open(p, "w", encoding="utf-8").write(build(style))
        print(p)
