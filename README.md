# 润泽说 道可道之宋词

> 蒙学读本。正编八十课，分十五辑；唐五代八首另册单行（附册）。一课一首，儿童版与家长版对读。
> 作者：润泽（润泽博士）· 在线读：<https://q1z2q3-debug.github.io/daokedao-songci/>

## 是什么

给三到十一岁孩子的宋词读本。词是长短句，孩子读它的第一难不是字，是**断**：何处一句、何处一片、何处换韵。这一卷不画谱，只留三样东西——

- **词牌小识**：每课一张词牌卡，定格字数、句式、别名、宫调（无据写「失考」，不臆补）；
- **过片小隔**：上下片之间以「下片」暗标分隔，读的时候真停一下；
- **书法栏**：儿童版最后，按宋代尚意书风竖排写全词，乌丝栏、朱印；出图为矢量 SVG，缩放不糊。

其余沿用唐诗卷：一课一首、对读两版、逐字注音（带调号）、字源三字、主图、点读音频。书法栏的笔画由开源行书字体（志莽行书）所书，页内注明「非名家手迹」，不作伪迹看；印样 assets/seal.svg 一份（敬峰中山王篆，OFL），书法、favicon、页脚共用。

## 体例

- 课程版式：**正文注音**（逐字拼音＋调号，多音字校正）／**儿童版**（主图、这首词在说什么、做三件事、认三个字、书法栏）／**家长版**（为什么这一首、结构何以成篇、作者详解、四问）／**词牌卡**。
- 长调不节选。九十五字的《水调歌头》全词入页，宁可长，不砍句。
- 作者存疑者（如《满江红》）页内标「旧题」，不冒充定论。
- 朗诵轨：每课一条「报题（词牌名）＋全篇＋轻底乐」；附册八首同制，随附册页单挂。

## 结构

```
book/       母本：选目、体例文件
scripts/    data_*.py（课数据，唯一内容源）
            build_songci.py（课页装配器，含音频注入与旧版清理）
            build_fulu.py（附册页生成器，八首原文＋朗诵轨）
            build_toc.py（目录页）
            paint_songci.py（主图 s1–s80）
            paint_fix.py（八课重绘版与共用画具：rock/foam/leafclump/tent/wall_crenel 等；
                          horse_brush/rider_brush 为简笔人马笔法，背腹颈头尾皆以锥度笔写出，
                          由 paint_songci.py 末尾 try-import 覆盖同名函数）
            calligraphy_svg.py（书法栏出矢量）、sealkit.py（印样与字形路径）
            embed_fonts.py（字体子集化，须与 build_songci 交替跑）
            scenepaint.py（分层作画引擎）、shapes.py（竹/柳/屋/亭/城/桥/人）
docs/       站点（GitHub Pages，main:/docs）：index.html、lessonNNN.html、mulu.html、fulu.html、
            img/（主图 jpg 与书法 svg）、audio/（v<VER> 朗诵轨）
图/         主图 PNG 源件（1328×1776）与整页样张
音频/       吟诵成片（第NNN课-*-朗诵.mp3、附NN-*-朗诵.mp3）与四件底乐
```

## 安卓离线包

`dist/apk-songci/` 为出包工程（aapt2 → javac → d8 → zipalign → apksigner，不经 gradle），资产由 `scripts/build_apk_assets.py songci` 从 `docs/` 灌入。

```bash
python3 scripts/build_apk_assets.py songci
cd dist/apk-songci && PATH=/home/user/apkbuild/jdk17/bin:$PATH JAVA_HOME=/home/user/apkbuild/jdk17 ./build_apk.sh
apksigner sign --ks /home/user/keys/runze-release.keystore --ks-key-alias runze ... --out ../../dist/daokedao-songci-v<VER>.apk build/aligned.apk
cp dist/daokedao-songci-v<VER>.apk docs/dl/ && (cd docs/dl && sha256sum *.apk > SHA256SUMS.txt)
```

包 43.5 MB，versionCode 11005，正式证书（SHA-256 `22579C20…`）。

## 命令

```bash
python3 scripts/paint_songci.py 061 062          # 出主图 PNG（改过的课走 paint_fix）
python3 scripts/calligraphy_svg.py 061           # 出书法栏 SVG
python3 scripts/build_fulu.py                    # 附册页（须先于 embed_fonts）
python3 scripts/build_songci.py                  # 课页与索引
python3 scripts/embed_fonts.py                   # 字体子集（从 docs/*.html 取字）
python3 scripts/build_fulu.py && python3 scripts/build_songci.py   # 再跑一遍收口
```

**三步铁律**：`build_songci → embed_fonts → build_songci`；附册存在后为 `build_fulu → build_songci → embed_fonts → build_fulu → build_songci`。漏了这一步，新页字形回退、字号不一。

改内容只改 `scripts/data_*.py`，再跑构建；不要直接改 `docs/*.html`，下次构建会丢。

## 进度

- 正编八十课全成，分十五辑（天真 12、四时 8、离思 11、田园 6、醉语 7、花木 4、城郭 5、深院 2、长亭 4、秋声 3、湖山 3、梦天 1、风云 9、黍离 4、清音 1）。
- 附册八首（唐五代）单行于 `docs/fulu.html`，不入正编。
- 朗诵轨八十八条（八十课＋附册八首）全部成片，随版本名 `v<VER>` 发布。
- 主图八课返工（061/062/063/068/070/071/075/079）已入库，画具集中于 `scripts/paint_fix.py`；因体例为 1328×1776 位图，与礼记卷 760×540 SVG 义理图不同，不并入 `runze-daokedao-yili-fig` 技能，就留在本库 scripts/ 内随库走。

## 口径

- 002「亡赖」为「无赖」之异写，页面存原文，朗读按通行音；039「银釭」之「釭」读 gāng（与「缸」同音），非误读。
- 词作一律全篇，长调不节选；异文从《全宋词》，校记随页。

## 许可

正文 CC BY-NC-SA 4.0；`scripts/` MIT。底本《全宋词》（唐圭璋编）。
