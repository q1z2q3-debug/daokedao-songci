# -*- coding: utf-8 -*-
"""生成 docs/fulu.html：附册 · 唐五代八首，含朗诵播放条。可重复运行。"""
import glob as _glob, os, shutil as _sh

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

POEMS = [
    ("忆江南", "江南好", "白居易", "唐",
     "江南好，风景旧曾谙。日出江花红胜火，春来江水绿如蓝。能不忆江南？",
     "江南的好，是记忆里的一片颜色：江花红得胜过火，江水绿得像蓝草。一句问收住，把怀念留在问里。"),
    ("渔歌子", "西塞山前白鹭飞", "张志和", "唐",
     "西塞山前白鹭飞，桃花流水鳜鱼肥。青箬笠，绿蓑衣，斜风细雨不须归。",
     "箬笠蓑衣，斜风细雨，人不想回去。这首词第一次把渔父写成不回家的人。"),
    ("菩萨蛮", "平林漠漠烟如织", "旧题李白", "唐",
     "平林漠漠烟如织，寒山一带伤心碧。暝色入高楼，有人楼上愁。　玉阶空伫立，宿鸟归飞急。何处是归程？长亭更短亭。",
     "烟如织、山伤心碧，景先替人发愁。末句一问，归程被数成一亭又一亭，路就长起来了。"),
    ("菩萨蛮", "人人尽说江南好", "韦庄", "唐",
     "人人尽说江南好，游人只合江南老。春水碧于天，画船听雨眠。　垆边人似月，皓腕凝霜雪。未老莫还乡，还乡须断肠。",
     "人人说江南好，他却说「未老莫还乡」。好得越真，越不敢回。这是把甜话写成苦话。"),
    ("摊破浣溪沙", "菡萏香销翠叶残", "李璟", "五代",
     "菡萏香销翠叶残，西风愁起绿波间。还与韶光共憔悴，不堪看。　细雨梦回鸡塞远，小楼吹彻玉笙寒。多少泪珠何限恨，倚阑干。",
     "荷香散了、叶也残了，人和韶光一起憔悴。下片一个「寒」字，把玉笙吹成凉意。"),
    ("虞美人", "春花秋月何时了", "李煜", "五代",
     "春花秋月何时了，往事知多少。小楼昨夜又东风，故国不堪回首月明中。　雕栏玉砌应犹在，只是朱颜改。问君能有几多愁，恰似一江春水向东流。",
     "开头就问「何时了」，是活得太长。末句把愁写成一江水，从此愁有了形状。"),
    ("相见欢", "无言独上西楼", "李煜", "五代",
     "无言独上西楼，月如钩。寂寞梧桐深院锁清秋。　剪不断，理还乱，是离愁。别是一般滋味在心头。",
     "「锁」字把秋关在院里。剪不断、理还乱的，不是丝，是离愁。"),
    ("浪淘沙令", "帘外雨潺潺", "李煜", "五代",
     "帘外雨潺潺，春意阑珊。罗衾不耐五更寒。梦里不知身是客，一晌贪欢。　独自莫凭栏，无限江山。别时容易见时难。流水落花春去也，天上人间。",
     "梦里还当自己是主人，醒来才知道是客。末句八个字，把一切都放到天上人间之外。"),
]

CSS = """<style>
.fulu{max-width:760px;margin:0 auto;padding:34px 22px 96px}
.fulu h1{font-size:clamp(21px,4.2vw,27px);letter-spacing:.18em;margin:18px 0 6px}
.subt{text-align:center;color:#6b6358;font-size:13px;letter-spacing:.14em;margin-bottom:6px}
.rule{width:64px;height:2px;background:#9b2d20;margin:16px auto 30px}
.ci{border-top:1px solid #e0d9ca;padding:26px 0 6px}
.ci h2{font-family:"RunzeKai",serif;font-size:19px;font-weight:400;letter-spacing:.16em;margin:0 0 6px;color:#2a2b28}
.ci h2 em{font-style:normal;color:#9b2d20;margin:0 6px}
.no{font-family:"RunzePinyin",serif;color:#9d9488;font-size:12px;letter-spacing:.1em;margin-right:10px}
.by{color:#7a7268;font-size:12.5px;letter-spacing:.1em;margin-bottom:12px}
.by span{color:#9a9388}
.ln{font-family:"RunzeKai",serif;font-size:21px;line-height:2.1;letter-spacing:.06em;margin:0 0 4px;color:#22231f}
.note{font-size:13.5px;line-height:1.95;color:#5d574c;margin:14px 0 0;padding-left:12px;border-left:2px solid #ddd2be}
.audwrap{display:flex;align-items:center;gap:14px;height:46px;padding:0 16px;border-radius:23px;
background:#f2f1ee;border:1px solid #e3ddd0;margin:16px 0 2px}
.audbtn{flex:0 0 30px;width:30px;height:30px;border:0;border-radius:15px;background:#a6362c;
display:flex;align-items:center;justify-content:center;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
.audbtn svg{width:12px;height:12px;fill:#fdfaf4;display:block}
.audbtn:active{transform:scale(.94)}
.audbar{position:relative;flex:1 1 auto;height:4px;border-radius:2px;background:#ddd6c7;cursor:pointer}
.audbar i{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:2px;background:#a6362c}
.audbar::after{content:"";position:absolute;left:0;right:0;top:-10px;bottom:-10px}
.audtime{flex:0 0 auto;font:13px/1 -apple-system,"PingFang SC",sans-serif;color:#6b6459;
font-variant-numeric:tabular-nums}
.audiorow audio{display:none}
.audlab{display:none}
.foot{margin-top:40px;padding-top:16px;border-top:1px solid #e0d9ca;color:#8a8277;font-size:12px;letter-spacing:.1em;display:flex;justify-content:space-between;align-items:center}
.foot img{width:22px;height:22px;opacity:.5}
</style>"""

JS = """<script>
(function(){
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
      if(!isFinite(a.duration)) return;
      var r=bar.getBoundingClientRect();
      a.currentTime=Math.max(0,Math.min(1,(e.clientX-r.left)/r.width))*a.duration;
      refresh();
    });
    refresh();
  });
})();
</script>"""


def ver():
    try:
        v = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip().replace(".", "")
    except Exception:
        v = "0"
    return v.lstrip("0") or "0"


def audio_for(i):
    hits = sorted(_glob.glob(os.path.join(ROOT, "音频", f"附{i:02d}-*-朗诵.mp3")))
    if not hits:
        return ""
    os.makedirs(os.path.join(ROOT, "docs", "audio"), exist_ok=True)
    name = f"fulu{i:02d}-v{ver()}.mp3"
    _sh.copyfile(hits[0], os.path.join(ROOT, "docs", "audio", name))
    for old in _glob.glob(os.path.join(ROOT, "docs", "audio", f"fulu{i:02d}-v*.mp3")):
        if os.path.basename(old) != name:
            os.remove(old)
    return f"""  <div class="audiorow">
    <div class="audwrap">
      <button class="audbtn" type="button" aria-label="播放"><svg viewBox="0 0 12 12"><path d="M2 1.2v9.6L10.4 6z"/></svg></button>
      <div class="audbar"><i></i></div>
      <span class="audtime">--:--</span>
    </div>
    <audio preload="metadata" src="audio/{name}"></audio>
  </div>
"""


def main():
    arts = []
    for i, (pai, ti, au, dyn, text, note) in enumerate(POEMS, 1):
        body = []
        for run in text.split("　"):
            body.append(f'  <p class="ln">{run}</p>')
        arts.append(
            '  <article class="ci">\n'
            f'  <h2><span class="no">{i:02d}</span>{pai}<em>·</em>{ti}</h2>\n'
            f'  <div class="by">{au}　<span>{dyn}</span></div>\n'
            + "\n".join(body) + "\n"
            + audio_for(i)
            + f'  <p class="note">{note}</p>\n'
            '  </article>\n'
        )

    html = ('<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>润泽说 道可道之词 · 附册 · 唐五代八首</title>\n'
            '<link rel="stylesheet" href="base.css">\n'
            '<link rel="icon" href="seal.svg" type="image/svg+xml">\n'
            + CSS + '</head><body>\n<div class="fulu">\n'
            '<p class="subt">润泽说 道可道之词</p>\n'
            '<h1>附册 · 唐五代八首</h1>\n'
            '<p class="subt">曲调之源，不在正编八十课之内</p>\n'
            '<div class="rule"></div>\n'
            + "".join(arts)
            + '<div class="foot"><span>润泽说 道可道<img class="sealmark" src="seal.svg" alt="润泽印"></span>'
              '<span>附册八首 · 完 · <a href="mulu.html" style="color:#9b2d20">目录</a>　·　'
              '<a href="index.html" style="color:#9b2d20">首页</a></span></div>\n'
              '</div>\n' + JS + '\n</body></html>\n')
    open(os.path.join(ROOT, "docs", "fulu.html"), "w", encoding="utf-8").write(html)
    print("fulu.html ok", len(POEMS), "首")


if __name__ == "__main__":
    main()
