# -*- coding: utf-8 -*-
"""宋词卷 · 书法栏（矢量 SVG）：竖排右起，乌丝栏，印为共用印样。

- 一列≤12字，长调每行七列回行，避免整篇缩成一条细长条；
- 笔画取自开源书法字体（志莽行书，缺字回退马善政毛笔楷），是字体笔画，不是名家手迹；
- 印用 assets/seal.svg 同一份矢量印样（sealkit.seal_svg）。

输出：图/书法-第NNN课.svg、docs/img/shufaNNN.svg
"""
import os, re, sys, importlib.util
from sealkit import Face, F_XING, F_KAI, seal_svg

def _mark_inner():
    """取标（叶）的矢量内容，供书法栏名下载用。"""
    p = os.path.join(ROOT, 'assets', 'mark.svg')
    svg = open(p, encoding='utf-8').read()
    return svg[svg.index('>') + 1: svg.rindex('</svg>')]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = "#231f1c"
PAPER = "#f3ecdc"
GRID = "#c9bba2"

SIZE, GAP, COLW = 92, 106, 128
TOP, ML, MR = 168, 214, 190
ROW_GAP = 96
COLS_PER_ROW = 7


def build(title, lines, out, colmax=12):
    f_x, f_k = Face(F_XING), Face(F_KAI)
    clauses = [c for c in re.split(r"[，。？！；]", "".join(lines)) if c.strip()]
    cols, cur = [], ""
    for c in clauses:
        if cur and len(cur) + len(c) > colmax:
            cols.append(cur); cur = c
        else:
            cur += c
    if cur:
        cols.append(cur)

    rows = [cols[i:i + COLS_PER_ROW] for i in range(0, len(cols), COLS_PER_ROW)]
    ncol = max(len(r) for r in rows)
    W = ML + ncol * COLW + MR
    rowh = [max(len(c) for c in r) * GAP + TOP + 96 for r in rows]
    H = sum(rowh) + ROW_GAP * (len(rows) - 1) + 90

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="{title} 行书写本">',
        f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
    ]
    for y in range(0, H, 26):
        parts.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#efe6d4" stroke-width="1"/>')

    def place(ch, cx, cy, box, fill=INK, faces=None):
        r = None
        for ff in (faces or (f_x, f_k)):
            r = ff.sk(ch)
            if r:
                break
        if not r:
            return False
        d, bb, adv = r
        k = box / max(bb[2] - bb[0], bb[3] - bb[1])
        gx, gy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
        # 字体坐标 y 向上，SVG y 向下，故用负的纵向缩放
        parts.append(f'<path d="{d}" fill="{fill}" transform="translate({cx - gx * k:.2f},{cy + gy * k:.2f}) '
                     f'scale({k:.4f},{-k:.4f})"/>')
        return True

    ytop = 0
    for ri, r in enumerate(rows):
        maxch = max(len(c) for c in r)
        y1, y2 = ytop + TOP - 44, ytop + TOP + maxch * GAP + 40
        for i in range(ncol + 1):
            x = ML + i * COLW
            parts.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{GRID}" stroke-width="1"/>')
        for i, c in enumerate(r):
            idx = ncol - 1 - i
            cx = ML + idx * COLW + COLW / 2
            for j, ch in enumerate(c):
                place(ch, cx, ytop + TOP + j * GAP + SIZE / 2, SIZE)
        ytop += rowh[ri] + ROW_GAP

    # 词头（首行左上）
    hx, hy = 44, TOP - 96
    for ch in title.split("·")[0]:
        place(ch, hx, hy, 40, faces=(f_k, f_x))
        hx += 46

    # 落款与共用印（首行左，名下载印）
    note = "润泽 书 · 道可道之宋词"
    nx, ny0 = 74, TOP + 70
    for i, ch in enumerate(note):
        place(ch, nx, ny0 + i * 34, 26, fill="#5d5347", faces=(f_k,))
    seal_w = 94
    parts.append(f'<g transform="translate({74 - 50 * seal_w/100:.2f},{ny0 + len(note) * 34 + 16}) scale({seal_w/100:.4f})">{_mark_inner()}</g>')

    parts.append("</svg>")
    svg = "\n".join(parts)
    open(out, "w", encoding="utf-8").write(svg)
    return out, (W, H)


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("d1", os.path.join(ROOT, "scripts", "data_001_012.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    which = sys.argv[1:] or ["001", "002", "003"]
    for d in m.LESSONS:
        no = f"{d['no']:03d}"
        if no not in which:
            continue
        for dst in (os.path.join(ROOT, "图", f"书法-第{no}课.svg"),
                    os.path.join(ROOT, "docs", "img", f"shufa{no}.svg")):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            p, wh = build(d["title"], d["lines"], dst)
            print("ok", os.path.basename(p), wh, f"{os.path.getsize(p)//1024}KB")
