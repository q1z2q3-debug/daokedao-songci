# -*- coding: utf-8 -*-
"""手绘矢量印字：「润泽」二字按孙文行书笔意逐笔生成（非字库、非真迹）。
毛笔笔画用可变宽度带（ribbon）算法成轮廓，起笔藏锋、收笔出锋，右侧微倾。
输出 assets/seal.svg（120×120 朱文方印，内白细边，字上下均分居中）。
"""
import math, os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RED = "#9e3b28"
INK = "#f6efdf"

# ---------- 笔画引擎 ----------
def _catmull(pts, n=14):
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t +
                       (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t +
                       (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out

def _sample_w(pts, ws, k):
    """按弧长把宽度样本插值成 k 个。"""
    lens = [0.0]
    for i in range(1, len(pts)):
        lens.append(lens[-1] + math.dist(pts[i - 1], pts[i]))
    total = lens[-1] or 1.0
    seg = [i / (len(ws) - 1) for i in range(len(ws))]
    out = []
    for i in range(k):
        t = i / (k - 1)
        for j in range(len(seg) - 1):
            if seg[j] <= t <= seg[j + 1]:
                f = (t - seg[j]) / max(1e-9, seg[j + 1] - seg[j])
                out.append(ws[j] * (1 - f) + ws[j + 1] * f)
                break
    return out

def stroke(pts, ws, skew=0.0, caps=True):
    """返回 (外轮廓 polygon, 两端圆头)。skew 为整体右倾量（顶部右移）。"""
    pts = _catmull([(x + skew * (1 - y / 100.0), y) for x, y in pts])
    ws = _sample_w(pts, ws, len(pts))
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        if i == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == len(pts) - 1:
            dx, dy = x - pts[-2][0], y - pts[-2][1]
        else:
            dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        n = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / n, dx / n
        h = ws[i] / 2.0
        left.append((x + nx * h, y + ny * h))
        right.append((x - nx * h, y - ny * h))
    poly = left + right[::-1]
    cap = [(pts[0][0], pts[0][1], ws[0] / 2), (pts[-1][0], pts[-1][1], ws[-1] / 2)] if caps else []
    return poly, cap

def to_path(poly):
    d = "M %.2f %.2f " % poly[0]
    for x, y in poly[1:]:
        d += "L %.2f %.2f " % (x, y)
    return d + "Z"

# ---------- 字形：每字在 100×100 格，y 向下 ----------
def zi_runze():
    S = []
    # 润：氵（点要饱满，第三笔提）
    S.append(stroke([(24, 17), (18, 29)], [12, 5], 3))
    S.append(stroke([(26, 39), (19, 51)], [11, 4], 3))
    S.append(stroke([(14, 65), (29, 57)], [4, 11], 3))
    # 润：门框（左竖、横折钩）
    S.append(stroke([(43, 14), (39, 50), (40, 86)], [13, 11, 6], 3))
    S.append(stroke([(43, 14), (79, 13), (83, 21), (83, 60), (81, 79), (70, 86)],
                    [12, 11, 11, 9, 7, 3], 3))
    # 润：闰内王
    S.append(stroke([(50, 33), (74, 32)], [9, 7], 3))
    S.append(stroke([(49, 53), (73, 52)], [8, 6], 3))
    S.append(stroke([(48, 73), (75, 72)], [9, 7], 3))
    S.append(stroke([(62, 32), (61, 78)], [8, 5], 3))
    Y = []
    # 泽：氵
    Y.append(stroke([(24, 19), (18, 31)], [12, 5], 3))
    Y.append(stroke([(26, 41), (19, 53)], [11, 4], 3))
    Y.append(stroke([(14, 67), (29, 59)], [4, 11], 3))
    # 泽：又（横撇＋捺）
    Y.append(stroke([(43, 21), (71, 19), (50, 47)], [12, 11, 4], 3))
    Y.append(stroke([(47, 30), (73, 50), (78, 58)], [6, 8, 3], 3))
    # 泽：二
    Y.append(stroke([(43, 62), (80, 61)], [9, 7], 3))
    Y.append(stroke([(46, 78), (79, 77)], [8, 5], 3))
    # 泽：丨
    Y.append(stroke([(63, 56), (62, 92)], [9, 4], 3))
    return S, Y

def seal_svg(size=120, pad=8):
    S, Y = zi_runze()
    inner = size - pad * 2                 # 印面
    m = inner * 0.085                      # 内白细边距
    box = inner - m * 2                    # 字区总高
    cell = (box - inner * 0.06) / 2        # 单字格
    gap = inner * 0.06
    x0 = pad + m
    y0 = pad + m
    k = cell / 100.0
    def place(poly, cx, cy):
        return [(x0 + cx + (px - 50) * k, y0 + cy + (py - 50) * k) for px, py in poly]
    paths, circles = [], []
    for poly, cap in S:
        cx = cell / 2
        paths.append(to_path(place(poly, cx, cell / 2)))
        circles += [place([(c[0], c[1])], cx, cell / 2)[0] + (c[2] * k,) for c in cap]
    for poly, cap in Y:
        cx = cell / 2
        paths.append(to_path(place(poly, cx, cell + gap + cell / 2)))
        circles += [place([(c[0], c[1])], cx, cell + gap + cell / 2)[0] + (c[2] * k,) for c in cap]
    body = "".join('<path d="%s"/>' % escape(d) for d in paths)
    body += "".join('<circle cx="%.2f" cy="%.2f" r="%.2f"/>' % c for c in circles)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <rect x="0" y="0" width="{size}" height="{size}" fill="{RED}"/>
  <rect x="{pad + m/2:.2f}" y="{pad + m/2:.2f}" width="{size - 2*pad - m:.2f}" height="{size - 2*pad - m:.2f}"
        fill="none" stroke="{INK}" stroke-width="{max(1.0, size*0.012):.2f}"/>
  <g fill="{INK}" stroke="none" shape-rendering="geometricPrecision">{body}</g>
</svg>
'''

def write(path=None, size=120):
    path = path or os.path.join(ROOT, "assets", "seal.svg")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(seal_svg(size))
    return path

if __name__ == "__main__":
    print(write())
