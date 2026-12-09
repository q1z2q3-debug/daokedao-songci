# -*- coding: utf-8 -*-
"""《润泽说 道可道之宋词》课页装配器。

数据：scripts/data_*.py，每个模块暴露 LESSONS = [dict, ...]。
产物：docs/lessonNNN.html、docs/index.html、docs/fig/线谱-NNN.svg（同时内联进页面）。

体例与《道可道之唐诗》一致：base.css 是骨架，theme.css 是版式层。
"""
import os, shutil, re, glob, importlib.util, json
from pypinyin import lazy_pinyin, Style

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
sys_path = os.path.join(ROOT, "scripts")
import sys
sys.path.insert(0, sys_path)
from pinyin_tone_score import build as build_score  # noqa

BOOK = "润泽说 道可道之宋词 · 蒙学"
CN = "〇一二三四五六七八九"


def cn_num(n, width=3):
    s = "".join(CN[int(c)] for c in str(n))
    return "〇" * (width - len(s)) + s


def load_lessons():
    out = []
    for f in sorted(glob.glob(os.path.join(sys_path, "data_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        out.extend(m.LESSONS)
    out.sort(key=lambda d: d["no"])
    return out


def pinyin_of(no, text):
    """按句取拼音（带调号）：先整句取，借上下文定多音；再用 PYFIX 逐字校正。"""
    from pypinyin import lazy_pinyin, Style
    chs = [c for c in text if not re.match(r"[，。？！；、　 ·]", c)]
    pys = lazy_pinyin(text, style=Style.TONE)
    if len(pys) != len(chs):
        pys = [lazy_pinyin(c, style=Style.TONE)[0] if lazy_pinyin(c) else "" for c in chs]
    out = []
    for c, py in zip(chs, pys):
        fix = PYFIX.get((no, c))
        out.append((c, fix[0] if fix else py))
    return out


def poem_with_pinyin(d):
    """儿童版正文：一行拼音、一行汉字，逐字对齐。"""
    html = []
    for c in clauses_of(d["lines"]):
        if c == "":
            html.append('<div class="pianbr"><i>下　片</i></div>')
            continue
        pairs = pinyin_of(d["no"], c)
        n = max(1, len(pairs))
        fs = min(15, max(9, 330 / n * 0.62))
        cells = "".join(
            f'<span class="pc"><i class="py">{py}</i><b class="hz">{ch}</b></span>'
            for ch, py in pairs)
        html.append(f'<div class="pl" style="--fs:{fs:.1f}px">{cells}</div>')
    return "\n".join(html)


def clauses_of(lines):
    """按句读切成「一句一谱」：一行不超七字，谱面才不挤。"""
    out = []
    for line in lines:
        for c in re.findall(r"[^，。？！；]+[，。？！；]?", line):
            c = c.strip()
            if c:
                out.append(c)
    return out


# 多音字校订：键为（课号, 字），值为（拼音, 调号）。每课只改第一次出现。
PYFIX = {
    (13, "长"): ("cháng", 2),
    (14, "却"): ("què", 4),
    (14, "教"): ("jiào", 4),
    (14, "干"): ("gān", 1),
    (15, "长"): ("cháng", 2),
    (18, "却"): ("què", 4),
    (20, "衰"): ("shuāi", 1),
    (21, "少"): ("shào", 4),
    (21, "发"): ("fà", 4),
    (22, "参"): ("cēn", 1),
    (22, "差"): ("cī", 1),
    (22, "重"): ("chóng", 2),
    (22, "骑"): ("jì", 4),
    (23, "干"): ("gān", 1),
    (26, "勒"): ("lè", 4),
    (27, "强"): ("qiǎng", 3),
    (27, "乐"): ("lè", 4),
    (28, "都"): ("dū", 1),
    (29, "长"): ("cháng", 2),
    (31, "勒"): ("lè", 4),
    (31, "发"): ("fà", 4),
    (32, "着"): ("zhuó", 2),
    (32, "发"): ("fà", 4),
    (34, "都"): ("dū", 1),
    (34, "重"): ("chóng", 2),
    (35, "调"): ("tiáo", 2),
    (36, "少"): ("shào", 4),
    (37, "著"): ("zhuó", 2),
    (70, "长"): ("cháng", 2),
    (70, "少"): ("shào", 4),
    (74, "薄"): ("bó", 2),
    (75, "似"): ("sì", 4),
    (76, "为"): ("wéi", 2),
    (77, "都"): ("dū", 1),
    (77, "着"): ("zhuó", 2),
    (80, "长"): ("cháng", 2),
    (70, "发"): ("fà", 4),
    (71, "长"): ("cháng", 2),
    (71, "为"): ("wéi", 2),
    (71, "干"): ("gān", 1),
    (73, "重"): ("chóng", 2),
    (73, "著"): ("zhuó", 2),
    (73, "和"): ("hé", 2),
    (76, "兴"): ("xīng", 1),
    (77, "教"): ("jiào", 4),
    (78, "那"): ("nǎ", 3),
    (78, "重"): ("chóng", 2),
    (78, "发"): ("fà", 4),
    (79, "著"): ("zhuó", 2),
    (79, "担"): ("dān", 1),
    (61, "发"): ("fà", 4),
    (61, "还"): ("huán", 2),
    (62, "少"): ("shào", 4),
    (64, "长"): ("cháng", 2),
    (65, "还"): ("huán", 2),
    (66, "发"): ("fà", 4),
    (67, "长"): ("cháng", 2),
    (67, "少"): ("shào", 4),
    (69, "看"): ("liǎo", 3),
    (52, "长"): ("cháng", 2),
    (54, "挑"): ("tiǎo", 3),
    (55, "省"): ("xǐng", 3),
    (55, "重"): ("chóng", 2),
    (56, "中"): ("zhòng", 4),
    (57, "干"): ("gān", 1),
    (57, "长"): ("cháng", 2),
    (58, "调"): ("tiáo", 2),
    (59, "重"): ("chóng", 2),
    (59, "省"): ("xǐng", 3),
    (42, "朝"): ("zhāo", 1),
    (43, "重"): ("chóng", 2),
    (46, "了"): ("liǎo", 3),
    (47, "殷"): ("yīn", 1),
    (9, "曲"): ("qǔ", 3),
    (9, "似"): ("sì", 4),
    (8, "长"): ("cháng", 2),
    (6, "缲"): ("sāo", 1),
    (6, "长"): ("cháng", 2),
    (5, "薄"): ("bó", 2),
    (4, "应"): ("yīng", 1),
    (1, "兴"): ("xìng", 4),
    (2, "亡"): ("wú", 2),
    (2, "剥"): ("bāo", 1),
    (2, "发"): ("fà", 4),
    (3, "长"): ("cháng", 2),
    (3, "似"): ("sì", 4),
    (1, "宿"): ("sù", 4),
    (8, "亡"): ("wú", 2),
    (8, "剥"): ("bāo", 1),
    (11, "还"): ("huán", 2),
    (12, "闼"): ("tà", 4),
    (13, "陂"): ("bēi", 1),
    (14, "楝"): ("liàn", 4),
    (19, "散"): ("sǎn", 3),
    (22, "着"): ("zháo", 2),
    (23, "稚"): ("zhì", 4),
    (25, "豚"): ("tún", 2),
    (27, "箨"): ("tuò", 4),
    (29, "聿"): ("yù", 4),
    (30, "挑"): ("tiǎo", 3),
    (34, "见"): ("xiàn", 4),
    (35, "校"): ("jiào", 4),
    (38, "为"): ("wèi", 4),
    (43, "崦"): ("yān", 1),
    (43, "饷"): ("xiǎng", 3),
    (44, "袅"): ("niǎo", 3),
    (46, "簌"): ("sù", 4),
    (46, "缲"): ("qiāo", 1),
    (47, "纤"): ("xiān", 1),
    (49, "阙"): ("què", 4),
    (49, "胜"): ("shēng", 1),
    (49, "绮"): ("qǐ", 3),
    (50, "看"): ("kān", 1),
    (56, "降"): ("xiáng", 2),
    (62, "折"): ("zhé", 2),
    (63, "那"): ("nǎ", 3),
    (64, "啭"): ("zhuàn", 4),
    (64, "蔷"): ("qiáng", 2),
    (1, "处"): ("chù", 4),
    (3, "中"): ("zhōng", 1),
    (4, "长"): ("cháng", 2),
    (5, "长"): ("cháng", 2),
    (11, "重"): ("chóng", 2),
    (12, "长"): ("cháng", 2),
    (35, "长"): ("cháng", 2),
    (37, "重"): ("chóng", 2),
    (46, "长"): ("cháng", 2),
    (48, "长"): ("cháng", 2),
    (49, "长"): ("cháng", 2),
    (50, "长"): ("cháng", 2),
    # —— 宋词卷 ——
    (1, "兴"): ("xìng", 4),
    (2, "亡"): ("wú", 2),
    (2, "剥"): ("bāo", 1),
    (2, "发"): ("fà", 4),
    (2, "媪"): ("ǎo", 3),
    (3, "阙"): ("què", 4),
    (3, "绮"): ("qǐ", 3),
    (3, "乘"): ("chéng", 2),
    (3, "转"): ("zhuǎn", 3),
    (3, "胜"): ("shèng", 4),
}


def _plain(py):
    """PYFIX 里的拼音可能带调号，统一还原成不带调的字母（ü 记作 v）。"""
    import unicodedata
    out = []
    for ch in py:
        if ch == "ü":
            out.append("v")
            continue
        d = unicodedata.normalize("NFD", ch)
        out.append(d[0])
    return "".join(out)


def phrases_of(lines, no=None):
    """把诗句切成「一行一谱」的字块，带拼音与调号。"""
    rows = []
    for line in lines:
        # 去掉标点，但保留「，。？！」作为断句的停顿（不占格）
        text = re.sub(r"[，。？！、；：“”‘’《》（）·]", "", line)
        py = lazy_pinyin(text, style=Style.TONE3, neutral_tone_with_five=False)
        row = []
        for ch, p in zip(text, py):
            tone = 0
            m = re.search(r"([1-5])$", p)
            if m:
                tone = int(m.group(1))
                tone = 0 if tone == 5 else tone
                p = p[: -1]
            fix = PYFIX.get((no, ch))
            if fix:
                p, tone = _plain(fix[0]), fix[1]
            row.append((ch, p, tone))
        # 「无处」的处读 chù
        for i in range(1, len(row)):
            if row[i][0] == "处" and row[i - 1][0] == "无":
                row[i] = ("处", "chu", 4)
        # 一、不 的变调：后字四声则读二声（一径 yí jìng、不入 bú rù）
        for i, (ch, p, tone) in enumerate(row[:-1]):
            nxt = row[i + 1][2]
            if ch == "一" and tone == 1 and nxt == 4:
                row[i] = (ch, "yi", 2)
            elif ch == "不" and tone == 4 and nxt == 4:
                row[i] = (ch, "bu", 2)
        rows.append(row)
    return rows


HEAD = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="seal.svg" type="image/svg+xml">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="theme.css">
<style>.poem{{line-height:2.05}}.poem div{{margin:3px 0}}
/* 自绘朗诵播放条：不依赖原生控件，手机 WebView 里也点得动 */
.audwrap{{display:flex;align-items:center;gap:14px;height:46px;padding:0 16px;border-radius:23px;
background:#f2f1ee;border:1px solid #e3ddd0}}
.audbtn{{flex:0 0 30px;width:30px;height:30px;border:0;border-radius:15px;background:#a6362c;
display:flex;align-items:center;justify-content:center;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent}}
.audbtn svg{{width:12px;height:12px;fill:#fdfaf4;display:block}}
.audbtn:active{{transform:scale(.94)}}
.audbar{{position:relative;flex:1 1 auto;height:4px;border-radius:2px;background:#ddd6c7;cursor:pointer}}
.audbar i{{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:2px;background:#a6362c}}
.audbar::after{{content:"";position:absolute;left:0;right:0;top:-10px;bottom:-10px}}
.audtime{{flex:0 0 auto;font:13px/1 -apple-system,"PingFang SC",sans-serif;color:#6b6459;
font-variant-numeric:tabular-nums}}
.audiorow audio{{display:none}}
.cik{{display:flex;align-items:baseline;gap:12px;margin:8px 0 2px;flex-wrap:wrap}}
.cik b{{font-size:19px;letter-spacing:.18em;color:#a6362c;font-weight:600}}
.cik span{{font-size:13px;color:#6b6459;letter-spacing:.04em}}
.pianbr{{height:30px;display:flex;align-items:center;gap:10px;color:#a89e8c;font-size:12px;letter-spacing:.2em}}
.pianbr i{{font-style:normal;border-top:1px solid #d8d0c0;flex:1 1 auto}}
.pianbr::before{{content:"";border-top:1px solid #d8d0c0;width:18px}}
.citable td.k{{width:5.2em;color:#a6362c;letter-spacing:.06em}}
.pl{{display:flex;justify-content:center;gap:0;margin:0 0 9px}}
.pc{{display:inline-flex;flex-direction:column;align-items:center;flex:0 0 auto;padding:0 2px;min-width:1.05em}}
.py{{font-style:normal;font-size:var(--fs,13px);line-height:1.3;color:#5b5049;letter-spacing:.01em;white-space:nowrap;margin-bottom:2px;
font-family:"RunzePinyin","Andika","DejaVu Serif",Georgia,serif}}
.hz{{font-size:27px;line-height:1.15;letter-spacing:.04em;
font-family:"RunzeKai","Kaiti SC","STKaiti","AR PL UKai CN",KaiTi,serif}}
.zpy{{display:block;font-size:12px;color:#6b4b30;letter-spacing:.01em;font-family:"DejaVu Serif","Gentium Plus",Georgia,serif}}
.shufa{{margin:14px 0 6px}}
.shufa img{{width:100%;height:auto;border:1px solid #e3ddd0;border-radius:4px;display:block}}
.sealmark{{height:22px;width:auto;vertical-align:-4px;margin-left:6px;opacity:.85}}
.shufa figcaption{{margin-top:8px;font-size:12px;color:#8b8377;letter-spacing:.02em;line-height:1.7}}
</style>
</head>"""

TABS = """<div class="tabs">
  <button data-v="kid" class="on">儿童版</button>
  <button data-v="parent">家长版</button>
  <button data-v="both">对读</button>
  <button data-v="print" onclick="window.print()">打印</button>
</div>"""

JS = """<script>
(function(){
  var b=document.body;
  document.querySelectorAll('.tabs button').forEach(function(btn){
    btn.addEventListener('click',function(){
      var v=btn.dataset.v; if(v==='print') return;
      b.className='v-'+v;
      document.querySelectorAll('.tabs button').forEach(function(x){x.classList.remove('on')});
      btn.classList.add('on');
      window.scrollTo({top:0,behavior:'smooth'});
    });
  });

  // 自绘播放条
  var pad=function(n){return n<10?'0'+n:''+n};
  var mmss=function(t){if(!isFinite(t)||t<0)t=0;return Math.floor(t/60)+':'+pad(Math.floor(t%60))};
  document.querySelectorAll('.audiorow').forEach(function(row){
    var a=row.querySelector('audio'), btn=row.querySelector('.audbtn'),
        bar=row.querySelector('.audbar'), fill=row.querySelector('.audbar i'),
        time=row.querySelector('.audtime'), icon=btn.querySelector('svg');
    var PLAY='<path d="M2 1.2v9.6L10.4 6z"/>', PAUSE='<path d="M1.6 1.2h3.1v9.6H1.6zM7.3 1.2h3.1v9.6H7.3z"/>';
    var setIcon=function(p){icon.innerHTML=p};
    var refresh=function(){
      if(a.duration&&isFinite(a.duration)) time.textContent=mmss(a.currentTime)+' / '+mmss(a.duration);
      fill.style.width=(a.duration? (a.currentTime/a.duration*100):0)+'%';
    };
    btn.addEventListener('click',function(e){
      e.preventDefault();
      document.querySelectorAll('audio').forEach(function(x){if(x!==a){x.pause()}});
      if(a.paused){a.play().catch(function(){time.textContent='点播放'})}else{a.pause()}
    });
    a.addEventListener('play',function(){setIcon(PAUSE)});
    a.addEventListener('pause',function(){setIcon(PLAY)});
    a.addEventListener('ended',function(){setIcon(PLAY);a.currentTime=0;refresh()});
    a.addEventListener('timeupdate',refresh);
    a.addEventListener('loadedmetadata',function(){refresh()});
    bar.addEventListener('click',function(e){
      if(!a.duration) return;
      var r=bar.getBoundingClientRect();
      a.currentTime=(e.clientX-r.left)/r.width*a.duration;
      refresh();
    });
  });
})();
</script>"""


def lesson_page(d, svg):
    no = d["no"]
    tag_html = "".join(f'<span class="tag">{t}</span>' for t in d["tags"])
    poem_lines = poem_with_pinyin(d)

    what = "\n".join(f"  <p>{p}</p>" for p in d["kid"]["what"])
    steps = "\n".join(f'    <li><b>{a}</b>{b}</li>' for a, b in d["kid"]["steps"])
    zis = "\n".join(
        f'    <div class="zibox"><span class="zpy">{pinyin_of(d["no"], c)[0][1]}</span>'
        f'<span class="z">{c}</span><span class="s">{s}</span></div>'
        for c, s in d["kid"]["zi"])
    why = "\n".join(f"  <p>{p}</p>" for p in d["par"]["why"])
    struct = "\n".join(
        f'  <tr><td class="k">{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in d["par"]["struct"])
    zuo = "\n".join(f"  <p>{p}</p>" for p in d["par"]["zuozhe"])
    qs = "\n".join(f"  <li>{q}<span class=\"ans\">要点：{a}</span></li>" for q, a in d["par"]["questions"])
    hero = ""
    _p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "img", f"lesson{no:03d}.jpg")
    if os.path.exists(_p):
        hero = (f'<figure class="hero"><img src="img/lesson{no:03d}.jpg" alt="{d["title"]}" loading="lazy">'
                f'<figcaption>图 · {d["title"]}　（{d["author"]}）</figcaption></figure>\n')
    card = d.get("card") or {}
    chtml = ""
    if card:
        rows = "".join(f'<tr><td class="k">{k}</td><td>{v}</td></tr>' for k, v in card.items())
        chtml = ('  <h2>词牌小识 · ' + d.get("ci_pai", "") + '</h2>\n  <table class="citable">\n'
                 + rows + '\n  </table>\n')
    tili = ""
    if d["par"].get("note"):
        tili = (f'  <h2>给家长的一句</h2>\n  <div class="gloss">{d["par"]["note"]}</div>')

    import glob as _glob, shutil as _sh
    _root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    _hits = sorted(_glob.glob(os.path.join(_root, "音频", f"第{no:03d}课-*-朗诵.mp3")))
    has_audio = bool(_hits)
    audio_src = ""
    if has_audio:
        os.makedirs(os.path.join(_root, "docs", "audio"), exist_ok=True)
        try:
            _ver = open(os.path.join(_root, "VERSION"), encoding="utf-8").read().strip().replace(".", "")
            _ver = _ver.lstrip("0") or "0"
        except Exception:
            _ver = "0"
        _name = f"lesson{no:03d}-v{_ver}.mp3"
        _sh.copyfile(_hits[0], os.path.join(_root, "docs", "audio", _name))
        # 只留当前版本，旧版同名文件清掉，免得仓库里堆一摞
        for _old in _glob.glob(os.path.join(_root, "docs", "audio", f"lesson{no:03d}-v*.mp3")):
            if os.path.basename(_old) != _name:
                os.remove(_old)
        audio_src = f"audio/{_name}"
    audio_block = (f"""  <div class="audiorow"><div class="audlab">朗 诵 · 报题起头，一句一顿，一气读下来</div>
    <div class="audwrap">
      <button class="audbtn" type="button" aria-label="播放"><svg viewBox="0 0 12 12"><path d="M2 1.2v9.6L10.4 6z"/></svg></button>
      <div class="audbar"><i></i></div>
      <span class="audtime">--:--</span>
    </div>
    <audio preload="metadata" src="{audio_src}"></audio></div>
""" if has_audio else "")

    return f"""{HEAD.format(title=f'第{no:03d}课 {d["title"]} · 儿童版／家长版 · 润泽说 道可道之宋词',
                        desc=f'{d["title"]}，{d["author"]}。儿童版拼音声调线谱与田字格，家长版讲义与作者详解。')}
<body class="v-kid"><div class="page">

<div class="top"><span>{BOOK}</span><span>第{cn_num(no)}课</span></div>
<h1 style="font-size:min(33px, calc(320px / {max(len(d["title"]),3)}));letter-spacing:{'0.06em' if len(d['title'])>8 else '0.14em'}">{("　" if len(d["title"])<=3 else "").join(d["title"])}</h1>
<div class="byline">宋 · {d["author"]}　｜　{d.get("ci_pai","")}</div>
<div class="cik"><b>{d.get("ci_pai","")}</b><span>{d.get("ci_ti","小令")}　·　{d.get("pian","单片")}　·　{d.get("rhyme_note","")}</span></div>
<div class="tags">{tag_html}</div>

{TABS}

{hero}
<div class="wrap2">

<!-- ================= 儿童版 ================= -->
<section class="v-kid kid">
  <div class="kk">儿 童 版</div>
  <div class="poem">{poem_lines}</div>
{audio_block}
  <h2>这首诗在说什么</h2>
{what}
  <h2>现在做三件事</h2>
  <ul class="steps">
{steps}
  </ul>
  <h2>认三个字</h2>
  <div class="zirow">
{zis}
  </div>
  <h2>书法 · 宋人尚意</h2>
  <figure class="shufa">
    <img src="img/shufa{no:03d}.svg" alt="{d["title"]} 行书写本" loading="lazy">
    <figcaption>行书 · 依宋代尚意书风写此词，矢量笔画取自开源书法字体，非名家手迹</figcaption>
  </figure>
</section>

<!-- ================= 家长版 ================= -->
<section class="v-parent par">
  <div class="pp">家 长 版 · 讲 义</div>
{chtml}
  <h2>为什么第{d["no_cn"]}首是它</h2>
{why}
  <h2>结构</h2>
  <table>
    <thead><tr><th>句</th><th>写什么</th><th>怎么用</th></tr></thead>
    <tbody>
{struct}
    </tbody>
  </table>
  <h2>作者详解</h2>
{zuo}
  <h2>四问与答案要点</h2>
  <ol>
{qs}
  </ol>
{tili}
</section>

</div>

<footer><span>{BOOK} · 第{no:03d}课<img class="sealmark" src="seal.svg" alt="润泽印"></span><span>一课一首 · 儿童版与家长版对读</span></footer>
</div>
{JS}
</body></html>
"""


def pack_rows(clause_rows, rhymes=None, breaks=(), maxlen=12):
    """词的长短句按「一行不超九字」合并成谱行：句间留一格空，过片处另起一行。"""
    rows, rids, brk = [], [], []
    cur, curlen, currid = [], 0, 0
    def flush():
        nonlocal cur, curlen, currid
        if cur:
            rows.append(cur)
            rids.append(currid)
        cur, curlen = [], 0
    for i, row in enumerate(clause_rows):
        if i in breaks and cur:
            flush()
            brk.append(len(rows))
        if rhymes is not None:
            currid = rhymes[i] if rhymes else 0
        n = len(row)
        if cur and curlen + 1 + n > maxlen:
            flush()
        if cur:
            cur.append(("　", "", 0))
            curlen += 1
        cur.extend(row)
        curlen += n
    flush()
    return rows, rids, brk


def build_lesson(d):
    clauses = clauses_of(d["lines"])
    open(os.path.join(DOCS, f'lesson{d["no"]:03d}.html'), "w", encoding="utf-8").write(lesson_page(d, ""))
    return None


def apk_block():
    """首页下载块：包与 SUMS 都在 docs/dl 时才出；APK 灌资产时按标记剥除。"""
    import os
    ver = open(os.path.join(os.path.dirname(DOCS), "VERSION"), encoding="utf-8").read().strip()
    name = f"daokedao-songci-v{ver}.apk"
    path = os.path.join(DOCS, "dl", name)
    if not os.path.exists(path):
        return ""
    mb = os.path.getsize(path) / 1048576
    return (f'<!-- apk-dl:start -->\n<div class="apkdl"><p><b>安卓离线包</b>'
            f'　<a href="dl/{name}">{name}</a>　{mb:.1f} MB　'
            f'<a href="dl/SHA256SUMS.txt">SHA256</a></p>'
            f'<p class="small">零权限，断网可读：八十课、附册八首、八十八段朗诵与全部主图都在包内。</p></div>\n'
            f'<!-- apk-dl:end -->')


def index_page(lessons):
    secs = {}
    for d in lessons:
        secs.setdefault(d["sec"], []).append(d)
    blocks = []
    for sec, items in secs.items():
        cards = "\n".join(
            f'    <a class="card" href="lesson{d["no"]:03d}.html" data-band="{d["band_key"]}">'
            f'<span class="n">{d["no"]:03d}</span><span class="t">{d["title"]}</span>'
            f'<span class="d">{d["author"]} · {d.get("ci_pai", d["genre"])}</span></a>'
            for d in items)
        blocks.append(f'  <div class="sec">\n  <h2>{sec}（<span class="cnt">{len(items)}</span> 首）</h2>\n'
                      f'  <div class="lessons">\n{cards}\n  </div>\n  </div>')
    body = "\n".join(blocks)
    total = len(lessons)
    apk = apk_block()
    html = f"""{HEAD.format(title="润泽说 道可道之宋词 · 蒙学读本", desc="宋词八十课：一课一首，行书书法栏、家长版讲义与词牌小识。")}
<body><div class="page">
<div class="top"><span>{BOOK}</span><span>宋词八十课 · 全</span></div>
<h1>宋　词</h1>
<div class="sub">润 泽 说 · 道 可 道 · 蒙 学 读 本</div>

<div class="lead">
<p>宋人把日子写成了词：一场雨后的池塘、一钩淡月下的长亭、一次雪夜里的出猎。这一卷八十课，分十五辑，从「天真」起、经「四时」「离思」「田园」「醉语」「花木」「城郭」「深院」「长亭」「秋声」「湖山」「梦天」「风云」「黍离」，收于「清音」；一课一首，只收孩子念一遍就能看见画面的。唐五代八首另册单行，曲调之源不在正编之内。</p>
<p>每课三层：一张拼音声调线谱（五条横线是五度高低，红线是字调走向，线长音长），接拼音与田字格，读、唱、写共用一条视线；儿童版说这首诗在说什么、做三件事、认三个字；家长版讲这一首为什么在这里、结构怎么搭、作者是谁、四问怎么答。</p>
</div>

<div class="meta chips">
  <span class="chip-label">按年龄看</span>
  <button class="chip on" data-band="all">全部 · {total} 首</button>
  <button class="chip" data-band="chu">初段 3–6 岁</button>
  <button class="chip" data-band="zhong">中段 6–8 岁</button>
  <button class="chip" data-band="gao">高段 8–11 岁</button>
</div>
<style>@media(max-width:560px){{.page thead{{display:none}}.page table td:first-child{{white-space:normal}}}}</style>
<p class="small" id="filterNote"></p>

{body}

<h2>怎么用这一卷</h2>
<table>
  <tr><th>次序</th><th>做什么</th><th>要点</th></tr>
  <tr><td class="k">一</td><td>先听三遍</td><td>不看字，只听调；平声拖长，仄声收住。</td></tr>
  <tr><td class="k">二</td><td>照线谱念</td><td>手指点着一格一格走，一字一顿，句末换气。</td></tr>
  <tr><td class="k">三</td><td>描三个字</td><td>只描三个，描完就停，留一点没描完的想头。</td></tr>
  <tr><td class="k">四</td><td>问四句</td><td>家长版四问，孩子答不上来就换一句问。</td></tr>
</table>

{apk}
<footer><span>{BOOK}<img class="sealmark" src="seal.svg" alt="润泽印"></span><span>全卷八十课 · 完 · <a href="mulu.html" style="color:#9b2d20">目录</a>　·　<a href="fulu.html" style="color:#9b2d20">附册：唐五代八首</a></span></footer>
</div>
<script>
(function(){{
  var cards=[].slice.call(document.querySelectorAll('a.card'));
  var note=document.getElementById('filterNote');
  function apply(band){{
    var n=0;
    cards.forEach(function(c){{
      var ok = band==='all' || c.dataset.band===band;
      c.style.display = ok?'':'none';
      if(ok) n++;
    }});
    note.textContent = band==='all' ? '' : ('以下 '+n+' 首');
    document.querySelectorAll('.sec').forEach(function(sec){{
      var vis=[].slice.call(sec.querySelectorAll('a.card')).filter(function(c){{return c.style.display!=='none'}}).length;
      var cnt=sec.querySelector('.cnt'); if(cnt) cnt.textContent=vis;
      sec.style.display = vis? '' : 'none';
    }});
  }}
  document.querySelectorAll('button.chip').forEach(function(b){{
    b.addEventListener('click',function(){{
      document.querySelectorAll('button.chip').forEach(function(x){{x.classList.remove('on')}});
      b.classList.add('on'); apply(b.dataset.band);
      if(b.dataset.band!=='all') document.querySelector('.lessons').scrollIntoView({{behavior:'smooth',block:'start'}});
    }});
  }});
  var h=location.hash.replace('#','');
  if(h){{var m={{chu:'chu',zhong:'zhong',gao:'gao'}}[h]; if(m){{var btn=document.querySelector('button.chip[data-band="'+m+'"]'); if(btn) btn.click();}}}}
}})();
</script>
</body></html>
"""
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(html)


def main():
    sd = os.path.join(ROOT, "assets", "mark.svg")
    if os.path.exists(sd):
        shutil.copy(sd, os.path.join(DOCS, "seal.svg"))
    lessons = load_lessons()
    for d in lessons:
        d["no_cn"] = f'{d["no"]:03d}'
        if "band_key" not in d:
            d["band_key"] = "chu" if d.get("band", "").startswith("初") else (
                "zhong" if d.get("band", "").startswith("中") else "gao")
        build_lesson(d)
        print("ok", d["no"], d["title"])
    index_page(lessons)
    print("index:", len(lessons), "课")


if __name__ == "__main__":
    main()