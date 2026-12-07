# -*- coding: utf-8 -*-
"""宋词卷 · 书法栏：按宋人尚意书风，竖排右起写一首词。

产物：图/书法-第NNN课.png（供页面内嵌）
说明：笔画由开源书法字体所书，不是名家手迹，页内须标明「程序所书」。
"""
import os, re, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_XING = os.path.join(ROOT, "assets", "fonts", "ZhiMangXing-Regular.ttf")   # 志莽行书
FONT_KAI = "/usr/share/fonts/truetype/arphic/ukai.ttc"
PAPER = (243, 236, 220)
INK = (32, 28, 26)
SEAL = (166, 54, 44)
GRID = (198, 186, 164)


def f(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.truetype(FONT_KAI, size)


def has_glyph(font, ch):
    try:
        m = font.getmask(ch)
        return m.getbbox() is not None
    except Exception:
        return False


def draw_col(d, x, y0, text, fx, fk, size, gap):
    """一列竖排：字底对齐同一基线网格。"""
    for i, ch in enumerate(text):
        ft = fx if has_glyph(fx, ch) else fk
        w = d.textlength(ch, font=ft)
        d.text((x - w / 2, y0 + i * gap), ch, font=ft, fill=INK)


def compose(title, lines, out, size=96, gap=112, top=170, colmax=12):
    clauses = [c for c in re.split(r"[，。？！；]", "".join(lines)) if c.strip()]
    cols, cur = [], ""
    for c in clauses:
        if cur and len(cur) + len(c) > colmax:
            cols.append(cur)
            cur = c
        else:
            cur += c
    if cur:
        cols.append(cur)
    n = len(cols)
    colw = 132
    margin_l = 214
    margin_r = 190
    W = margin_l + n * colw + margin_r
    maxch = max(len(c) for c in cols)
    H = top + maxch * gap + 230
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # 纸纹：极浅的横向纤维
    import random
    random.seed(hash(title) % 9999)
    for k in range(H // 3):
        y = k * 3
        d.line([(0, y), (W, y)], fill=(238, 231, 214))

    fx, fk = f(FONT_XING, size), f(FONT_KAI, size)
    # 乌丝栏：只画竖线
    for i in range(n + 1):
        x = margin_l + i * colw
        d.line([(x, top - 40), (x, top + maxch * gap + 40)], fill=GRID, width=1)

    # 正文：右起
    for i, c in enumerate(cols):
        idx = n - 1 - i
        x = margin_l + idx * colw + colw / 2
        draw_col(d, x, top, c, fx, fk, size, gap)

    # 词牌与落款（左）
    fs = f(FONT_KAI, 30)
    head = title.split("·")[0]
    d.text((26, top + 8), head, font=f(FONT_KAI, 42), fill=INK)
    note = "润泽 书 · 道可道之宋词"
    for i, ch in enumerate(note):
        d.text((W - margin_r + 60, top + 40 + i * 34), ch, font=fs, fill=(80, 72, 62))

    # 朱印
    sx, sy, ss = margin_l - 96, H - 150, 64
    d.rectangle([sx, sy, sx + ss, sy + ss], fill=SEAL)
    d.rectangle([sx + 6, sy + 6, sx + ss - 6, sy + ss - 6], outline=PAPER, width=2)
    d.text((sx + 12, sy + 14), "润", font=f(FONT_KAI, 30), fill=PAPER)
    d.text((sx + 12, sy + 40), "泽", font=f(FONT_KAI, 24), fill=PAPER)

    img.save(out)
    return out


if __name__ == "__main__":
    import importlib.util
    spec = importlib.util.spec_from_file_location("d1", os.path.join(ROOT, "scripts", "data_001_012.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    which = sys.argv[1:] or ["001", "002", "003"]
    for d in m.LESSONS:
        no = f"{d['no']:03d}"
        if no not in which:
            continue
        p = os.path.join(ROOT, "图", f"书法-第{no}课.png")
        compose(d["title"], d["lines"], p)
        print("ok", p)
