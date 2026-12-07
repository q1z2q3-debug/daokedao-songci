# -*- coding: utf-8 -*-
"""「一叶·润泽」标：取用户墨叶稿的形——一笔双锋立成叶，叶心小字，叶根一抹水痕。
输出 assets/mark.svg（透明底，墨色单色，可作 favicon 与页脚小标）。
"""
import os, math
from xml.sax.saxutils import escape
from seal_brush import stroke, to_path
from sealkit import Face

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = "#231f1c"

def leaf_shape():
    """叶：左缘、右缘、叶身淡墨、叶脉、叶尖聚锋、叶柄。"""
    left = [(50, 86), (36, 74), (30, 54), (33, 32), (43, 17), (53, 9)]
    right = [(50, 86), (63, 72), (71, 52), (69, 33), (61, 17), (55, 9)]
    S = []
    S.append(stroke(left, [2.2, 3.0, 3.2, 2.6, 1.6, 0.4]))
    S.append(stroke(right, [2.0, 2.8, 3.0, 2.4, 1.2, 0.3]))
    # 缘内飞白两道
    S.append(stroke([(42, 76), (36, 58), (38, 38), (46, 22)], [0.2, 0.8, 0.6, 0.1]))
    S.append(stroke([(60, 74), (66, 56), (64, 38), (57, 22)], [0.2, 0.7, 0.5, 0.1]))
    # 叶脉：自根向尖三缕，随叶形收敛
    for bx, tx, w in ((47, 49, 0.55), (51, 52, 0.75), (55, 55, 0.5)):
        S.append(stroke([(bx, 82), (bx + 1, 62), (bx + 2, 44), (tx, 26)], [0.15, w, w, 0.1]))
    # 叶尖聚锋：两笔交叠
    S.append(stroke([(53, 22), (55, 10)], [2.4, 0.3]))
    S.append(stroke([(50, 24), (53, 11)], [1.2, 0.2]))
    # 叶柄
    S.append(stroke([(50, 88), (49.5, 94), (49, 99)], [1.6, 0.9, 0.2]))
    return S

def mark_svg(size=120, with_text=False, simple=False):
    S = leaf_shape()
    left = [(50, 86), (36, 74), (30, 54), (33, 32), (43, 17), (53, 9)]
    right = [(50, 86), (63, 72), (71, 52), (69, 33), (61, 17), (55, 9)]
    body_pts = left + right[::-1]
    paths, col = ['WASH'], []
    if simple:
        S = [S[-1]]
    for poly, cap in S:
        paths.append(to_path(poly))
        col += [(c[0], c[1], c[2]) for c in cap]
    wash = to_path(body_pts)
    body = ('<path d="%s" opacity="0.95"/>' if simple else '<path d="%s" opacity="0.13"/>') % escape(wash)
    body += "".join('<path d="%s"/>' % escape(d) for d in paths if d != 'WASH')
    body += "".join('<circle cx="%.2f" cy="%.2f" r="%.2f"/>' % c for c in col)
    txt = ''
    if with_text:
        face = Face(os.path.join(ROOT, "assets", "fonts", "MaShanZheng-Regular.ttf"))
        for ch, cy, sz in (("润", 45.5, 8.0), ("泽", 55.5, 8.0)):
            r = face.sk(ch)
            if not r:
                continue
            d, bb, _ = r
            k = sz / max(bb[2] - bb[0], bb[3] - bb[1])
            gx, gy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            txt += (f'<path d="{escape(d)}" opacity="0.5" transform="translate({52 - gx*k:.2f},{cy + gy*k:.2f}) '
                    f'scale({k:.4f},{-k:.4f})"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="26 4 48 96">
  <g fill="{INK}" stroke="none" shape-rendering="geometricPrecision" opacity="0.9">{body}</g>
  {txt}
</svg>
'''

if __name__ == "__main__":
    for name, kw in (("mark.svg", {}), ("mark_favicon.svg", {"simple": True})):
        p = os.path.join(ROOT, "assets", name)
        open(p, "w", encoding="utf-8").write(mark_svg(**kw))
        print(p)
