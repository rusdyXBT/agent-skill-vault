# Launch film 30s — storyboard, shots 08-13 (detail)

Shots 08–13 of 13, continuing `launch-film-30s-storyboard.md` (shots 01–07): the two NEW capabilities, convergence, slogan reveal, and sign-off. The climax is the slogan at 24.2–27.2s.

## SHOT 08 · "★ NEW · PRINT" (md → pdf)

**[TIMECODE]** 17.50 — 20.50s (3.0s) `|` **FUNCTION** CAPABILITY 05。**NEW**。md → 出版级 PDF。第一次「升级」标志亮起。

**[VISUAL]**

cross-dissolve 进入。这一镜的视觉强度**显著高于** SHOT 05-07——因为这是「新东西」，需要被记住。

视觉差异点：
1. **NEW 标签**：top-left 在 capability counter 旁边亮起一个 Terracotta 矩形框，内含「★ NEW」字符（JetBrains Mono Bold 13px, Terracotta, letter-spacing 0.22em，1.5px Terracotta border, 6px×12px padding）
2. **destination 不是单一卡片，是两张 PDF fan 出来**：A4 在后面（轻微 +5° 旋转），大32开（176×240mm，国内纸质书规格）在前面（轻微 -3° 旋转），形成「两个 page-size 都支持」的视觉
3. **每张 PDF 上有「印刷裁切标记」（crop marks）**——四角各一个 L 型小线，2px 粗，Smoke 色——这是真正印厂 PDF 的细节
4. arrow + label 配色全部用 Terracotta（不是 Ink），整体配色更暖

**两张 PDF 内容**：

PDF A（A4, 后面）：

```
┌──────────────────────────┐
│ ┌                      ┐ │  ← crop marks
│  A4 · 210×297mm           │  ← Mono Bold 10px Terracotta
│  ─── (Terracotta rule)    │
│  On Markdown              │  ← Newsreader 22px
│  ──────────────────       │
│  ▬▬▬▬▬▬▬▬▬▬▬             │  ← 7 lines mica bars
│  ▬▬▬▬▬▬▬▬▬▬▬▬            │
│  ...                      │
│                           │
│ └                      ┘ │  ← crop marks
└──────────────────────────┘
   360×460px, white card, +5° rotation
```

PDF B（大32开，前面）：

```
┌────────────────────┐
│ ┌                ┐ │  ← crop marks
│  大32开 · 176×240mm│  ← Mono Bold 10px Terracotta
│  ───                │
│  On Markdown        │  ← Newsreader 19px
│  ──────────         │
│  ▬▬▬▬▬▬▬▬▬▬        │  ← 6 lines mica bars
│  ...                │
│ └                ┘ │
└────────────────────┘
   290×410px, white card, -3° rotation
```

**[TYPE]**

- NEW 标签：Mono Bold 13px Terracotta, 0.22em letter-spacing, 1.5px Terracotta border
- arrow label「md → pdf」：Mono Bold 14px Terracotta, 0.14em
- PDF spec labels (A4 · 210×297mm 等)：Mono Bold 10px Terracotta, 0.2em
- chapter titles inside PDFs：Newsreader 600 weight, 19-22px, Ink

**[ANIM]**

- 17.50-17.80s · 前一镜 card 退场 + md 保持
- 17.70s · **NEW 标签亮起**（特殊处理：scale 0.8 → 1.1 → 1.0 over 400ms with overshoot easing；同时一道极弱 terracotta glow 短暂 pulse 然后消失）
- 17.80-18.10s · arrow + label 入场（这次用 Terracotta accent，强调「这是 NEW」）
- 18.20-18.60s · PDF B（前面那张）入场（400ms expoOut, scale 0.85 → 1 + 顺时针 -8° → -3°）
- 18.50-18.90s · PDF A（后面那张）紧随入场（400ms expoOut, scale 0.85 → 1 + 顺时针 0° → +5°，stagger delay 300ms）
- 18.90-19.70s · 两张 PDF 内部 cascade staggered 入场
- 19.70s · 4 个 crop marks（PDF B 的）依次出现（80ms cascade，给「印厂工艺」的细节签名）
- 19.70-20.50s · hold

**[AUDIO]**

- BGM: percussion pulse L4 加入 at 18.00s (-32dB)（极弱 sub-kick 4/4 节奏建立）
- **SFX: chime: NEW (05) at 17.70s（double chime + soft glow + reverb tail, -14dB）** ← 这是整支片最重要的 SFX cue 之一
- SFX: paper rustle × 2（每张 PDF 入场时，-22dB each）
- SFX: subtle "ink stamp" at 19.70s（crop marks 出现时, -22dB）

**[CHROME]**

- A: `CAPABILITY · 05`, 第五个 dot 实心
- A 旁边新增 NEW 标签
- B: ON, 此时 version chip 旁的橙点同步 pulse（强调「v2.0 新增」）
- C: 进度点 ● 滑到「md→pdf」位置, 这个位置的文字字号加大 0.5px 强调
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ NEW 标签不是 emoji 不是 sticker——是 typographic mark（mono + 0.22em + ★ + border）
- ✅ 两张 PDF 不是「叠在一起」的廉价 stacking，是 fan + 旋转（暗示「打开看」的物理动作）
- ✅ crop marks 是真正印厂术语的视觉表达，pause 时能看到「啊这是 print-ready」
- ✅ 不靠 glow/particle 强调「NEW」——只有标签亮起瞬间一道极弱 glow pulse 后消失，其余靠 typography 和 SFX 自己说话
- ✅ pause-and-look signature：PDF B 顶部的「大32开 · 176×240mm」中英混排，是花叔生态对国内纸质书规格的尊重

**[WHY]**

这是 ACT II 高潮镜之一。两件事必须同时发生：
1. 观众必须 immediate 意识到「这是新功能」
2. 必须用视觉细节说明「这不是凑数的 wkhtmltopdf 包装，是真正出版级」

NEW 标签 + crop marks + 两张 PDF fan + 完整的 A4 / 大32开规格说明——四件事一起做到上面两件。

下一镜的 epub 是双 NEW 镜头里的第二个，节奏感、情绪强度要比这一镜再上一档。

---

## SHOT 09 · "★ NEW · EBOOK" (md → epub)

**[TIMECODE]** 20.50 — 22.50s (2.0s) `|` **FUNCTION** CAPABILITY 06。**NEW**。md → 标准 EPUB3。第二个新功能。最后一个 capability。

**[VISUAL]**

cross-dissolve 进入。这一镜的镜头时长**比前面短**（只 2.0s 而不是 3.0s）——因为我们已经建立了「NEW + destination」的模式，第二次出现观众秒懂，节奏可以加速。

destination card 设计：**Apple Books 风的 EPUB reader frame**（强调「这本书已经在阅读器里了」的现实感）。

```
   ╔════════════════════════════════════╗
   ║ ● ● ●                              ║  ← window chrome (Apple Books)
   ╠════════════════════════════════════╣
   ║                                    ║
   ║  HUASHU · ORANGE BOOK              ║  ← Mono Bold 10px Terracotta 0.22em
   ║                                    ║
   ║                                    ║
   ║  On                                ║  ← Newsreader 700, 30px, Ivory paper
   ║  Markdown                          ║     (on Charred bg)
   ║                                    ║
   ║  ───                               ║  ← Terracotta rule 40×2px
   ║                                    ║
   ║  an essay · 花叔                   ║  ← italic 14px Smoke on Charred
   ║                                    ║
   ╠════════════════════════════════════╣
   ║ Apple Books · 1 of 24    EPUB 3   ║  ← Mono 10px Smoke 0.14em
   ╚════════════════════════════════════╝
   460×470px, ivory paper outer + Charred inner book cover area
   2px Ink border, 22px border-radius (modern app frame)
```

**关键视觉差异**：
- 整体 frame 是「macOS app 窗口」感（三个圆点 + 圆角 22px）
- 中间是「打开的电子书」cover area（Charred 底 + 出版社品位的 typography）
- 底部是「Apple Books · 1 of 24」reader chrome
- 整张 card 给人「我在 Apple Books 里读这本书」的现实感

**[TYPE]**

- HUASHU · ORANGE BOOK：Mono Bold 10px, Terracotta, 0.22em
- book title (On Markdown)：Newsreader 700, 30px, Ivory (on Charred bg), line-height 1.0
- terracotta rule：40×2px
- author italic：Noto Serif SC italic 14px, Smoke
- Apple Books chrome：Mono 10px, Smoke, 0.14em

**[ANIM]**

- 20.50-20.80s · 前一镜 PDF 退场 + md 保持
- 20.70s · NEW 标签**保持亮起**（这次不重新弹出，因为已经在 SHOT 08 建立了——直接显示「★ NEW」即可）
- 20.80-21.10s · arrow + label「md → epub」入场（Terracotta accent，同 SHOT 08）
- 21.20-21.80s · EPUB destination card 整体入场（600ms expoOut, scale 0.88 → 1）
- 21.30-22.00s · 内部 staggered：window chrome dots (delay 0) → 顶部 brand label (delay 200ms) → book title 「On」(delay 400ms) → 「Markdown」(delay 480ms) → rule (delay 700ms) → author italic (delay 850ms) → bottom chrome (delay 1000ms)
- 22.00-22.50s · hold + 准备 transition 到 ACT III

**[AUDIO]**

- BGM: percussion 持续，但 at 22.00s 整体 BGM swell +3dB（为 SHOT 10 的 convergence build-up）
- **SFX: chime: NEW (06) at 20.70s（double chime + soft glow，比 SHOT 08 高半个音, -14dB）**——半音差让两个 NEW 镜头形成 musical relationship
- SFX: window chrome subtle "click" at 21.20s（macOS 窗口出现感, -24dB）
- SFX: page turn rustle at 21.40s

**[CHROME]**

- A: `CAPABILITY · 06`, 第六个 dot 实心（**全部实心 — 6/6**）
- A 旁边 NEW 标签持续
- B: 版本 chip 的橙点 pulse 加强（amplitude × 1.5）
- C: 进度点 ● 抵达最右端「md→epub」位置
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ 不画 Kindle 或 Apple Books 的真 logo（避免 IP 风险）；用 macOS 窗口 chrome 暗示「阅读器」即可
- ✅ 没用 e-ink 灰色滤镜（避免 Kindle slop）
- ✅ 「Apple Books · 1 of 24」chrome 是真实出版数据感（24 章节，第 1 章）
- ✅ pause-and-look signature：书名 「On / Markdown」**断行**——Newsreader 在 30px 大字号下的换行设计，致敬 Penguin Classics 封面排版

**[WHY]**

这一镜是 ACT II 的收尾。两件事必须完成：
1. 6 个 capability 全部展示完毕（counter 6/6 实心）
2. 情绪开始向 ACT III 的高潮 build-up

镜头长度从 3.0 → 2.0s 是刻意的——节奏在加速，观众感知到「我们要到顶峰了」。

---

## SHOT 10 · "THE CONVERGENCE"

**[TIMECODE]** 22.50 — 24.00s (1.5s) `|` **FUNCTION** ACT II → ACT III 的过渡。所有元素归位。准备 slogan。

**[VISUAL]**

22.50s：所有之前的 destination card 已退场。Chrome A/C 开始 fade out（capability counter 已 6/6 完成，使命达成）。

画面中央，md 字符从左侧位置（x=480）滑回正中（x=960），同时尺寸从 220px → 300px。

md 周围的 6 个 capability label（any→md / md→html / html→md / md→docx / md→pdf / md→epub）从远处（圆周 r=380px）逐个浮现，环绕 md 字符成圆形，每 60° 一个，按顺时针顺序排列（顶部从「any→md」开始）。这些 label 是 Mono Bold 14px Smoke（非 active）+ Terracotta（actually new）的 mix。

整体效果：**md 字符是太阳，6 个 capability 是行星。**

但这一镜不需要让观众停留太久——这是过渡镜。

23.80-24.00s：6 个 capability label 同时 fade out（200ms），md 字符继续保持在中央，缩小到 180px，准备让位给 slogan。

**[TYPE]**

- 6 个 capability label：JetBrains Mono Bold 14px, letter-spacing 0.16em
  - 前 4 个（any→md / md→html / html→md / md→docx）：Smoke
  - 后 2 个（md→pdf / md→epub）：Terracotta

**[ANIM]**

- 22.50-22.80s · 上一镜 EPUB card 退场，Chrome A/C fade out（300ms linear）
- 22.50-23.00s · md 字符滑回中央 + 放大（500ms expoOut）
- 22.80-23.40s · 6 个 capability label 从 md 周围浮现（每个 60° 位置，r=380px，stagger 80ms each, fade-in 300ms + 微 outward slide 20px）
- 23.40-23.80s · hold（6 个 label 在 md 周围 settle）
- 23.80-24.00s · 6 个 label 同时 fade out（200ms linear），md 字符缩小到 180px（200ms expoOut）

**[AUDIO]**

- BGM: at 23.00s, all-layer swell 开始（L1+L2+L3+L4 → +4dB）
- BGM: at 23.50s, percussion 短暂停顿 1 拍（给 sudden silence 的张力）
- SFX: 6 个 capability label 入场时极弱「click」（-30dB each, staggered）
- SFX: 23.50s 开始 ascending sweep（build-up 到 24.00s）

**[CHROME]**

- A: fade out at 22.50s（counter 已 6/6，使命完成）
- B: ON, 但开始为 ACT III 准备过渡（保持位置不变，但内部 spacing 略微 tighten）
- C: fade out at 22.50s
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ 6 个 capability label 不是「围着 md 转一圈」（避免「行星 spinner」的 cyber slop）；是「在固定位置 settle，然后一起 fade」（更克制）
- ✅ Chrome A/C 在使命完成后体面退场（不是「永远在画面上」），这是「为下一幕让位」的好习惯
- ✅ pause-and-look signature：23.40s 时 6 个 label 同时在画面上，按顺时针顺序读，是这部片唯一的「全 capability 全景」一帧——观众如果暂停在此处，能完整看到 6 条管道——这是 marketing 截图的最佳 frame

**[WHY]**

这是一座桥。

ACT II 结束在 22.50s（NEW (06) 刚做完），但 slogan 还需要在 24.00s 才入场——中间这 1.5s 不能是「空白等待」，必须有 narrative motion。

「convergence」的概念：6 条管道做完后，所有 capability 收拢回 md 这个源头。这正是这支片整个故事的 essence——**所有的流，最终都回到源**。

下一镜，让位给 slogan。md 字符缩小到 180px，准备成为 slogan 的「品牌印章」。

---

## SHOT 11 · "ONE SOURCE."

**[TIMECODE]** 24.00 — 26.50s (2.5s) `|` **FUNCTION** ACT III peak first half。slogan 上行入场。情绪 climax。

**[VISUAL]**

md 字符已缩小到 180px，停留在画面中央（y=540）。

24.00s：md 字符**继续向画面 top-left 滑动**到 (x=128, y=88)，缩小到 56px——成为「品牌印章」固定在左上角。这是品牌的归位。

24.20s：画面中央偏上（y=460）开始浮现 hero slogan top line：

```
ONE SOURCE.
```

字体：Newsreader 700, **168px**, letter-spacing -0.03em, line-height 0.95, Ink #1A1A1A
位置：水平居中（x=960），y=460（character baseline）

入场方式：**staggered letter reveal**——10 个字符（O-N-E-space-S-O-U-R-C-E-.）按 30ms stagger 依次入场，每个字符 fade + 12px y slide-down + scale 0.92 → 1.0（260ms expoOut each）。

26.00s：在 slogan 下方 30px 出现一条短 Terracotta rule（320×3px），从中央向两端展开（300ms expoOut）。

26.50s：进入下一镜。

**[TYPE]**

- ONE SOURCE.：Newsreader 700, 168px, Ink, letter-spacing -0.03em, line-height 0.95
- terracotta rule: 320×3px, centered, accent

**[ANIM]**

- 24.00-24.30s · md 字符滑到 top-left（300ms expoOut，size 180 → 56）
- 24.20s · ONE SOURCE. 第一个字符 'O' 入场（260ms expoOut）
- 24.23s · 'N' 入场
- 24.26s · 'E' 入场
- 24.29s · space（无视觉，但 layout 占位）
- 24.32s · 'S'
- 24.35s · 'O'
- 24.38s · 'U'
- 24.41s · 'R'
- 24.44s · 'C'
- 24.47s · 'E'
- 24.50s · '.'（句点）
- 24.20-25.00s · 整个 ONE SOURCE. 完成（10 字符 × 30ms stagger + 260ms each = total ~560ms）
- 25.00-26.00s · hold（让观众读「ONE SOURCE.」）
- 26.00-26.30s · Terracotta rule 出现（300ms expoOut from 0 → 320px）
- 26.30-26.50s · hold

**[AUDIO]**

- BGM: 22.00s 开始的 swell 在 24.50s 达到 peak（最响 -6dB）
- BGM: 整组弦乐进入（L5），cello + violin + viola 三层叠加
- **SFX: impact (slogan ONE) at 24.20s — deep bass impact + short reverb tail (-8dB)** ← 这是这支片最强的 SFX cue
- SFX: 极轻的 pen-on-paper stroke at 26.00s（rule 出现时, -22dB）

**[CHROME]**

- A: OFF (已退场)
- B: ON, 但**重要变化**：version chip 此时 cross-dissolve 成新形态——在右上角的同位置，但 chip 的尺寸略大，字号 18px（由 13px 放大），更突出。同时 Terracotta dot 的 pulse amplitude × 2（强调「v2.0 升级时刻」）
- C: OFF (已退场)
- D: ON
- E: ON

**新增 chrome**：
- md 字符（top-left, 56px, Newsreader 600 + Terracotta dot）正式入驻 corner，成为品牌印章

**[ANTI-SLOP]**

- ✅ slogan 不是「整词 fade-in」（廉价），是 letter-by-letter stagger（电影级）
- ✅ 单字符的 stagger 时间 30ms 是经过计算的——足够看到 cascade，但不会拖慢节奏（如果 60ms 就会显慢）
- ✅ 字号 168px 是经过 layout 验证的——再大会撞 SIX FORMS.（SHOT 12），再小则气势不够
- ✅ pause-and-look signature：「ONE SOURCE.」末尾的「.」是 Terracotta（不是 Ink），呼应 hero md 字符的 Terracotta dot——首尾品牌签名一致

**[WHY]**

这是 emotional climax 的第一半。

「ONE SOURCE.」是这部片的 thesis。如果观众看完整支片只记住一句话，就是这一句。

让 md 字符在此刻退到 top-left 是策略性的——slogan 是主角，md 是品牌印章。两者不抢戏。

下一镜，SIX FORMS. 落下，thesis 完整。

---

## SHOT 12 · "SIX FORMS."

**[TIMECODE]** 26.50 — 29.00s (2.5s) `|` **FUNCTION** ACT III peak second half。slogan 下行 + capability map 完整呈现。整支片的 emotional resolution。

**[VISUAL]**

26.50s：ONE SOURCE. 仍在画面上方位置（y=460）。

画面下半部分（y=720）开始入场 hero slogan bottom line：

```
SIX FORMS.
```

字体：Newsreader 700, 168px, letter-spacing -0.03em, line-height 0.95, **Terracotta #C2410C**
位置：水平居中（x=960），y=720（character baseline）

入场方式：与 SHOT 11 镜像——staggered letter reveal，9 个字符 + 1 个 .（共 10），每个 30ms stagger（与 SHOT 11 相同）。

入场细节：每个字符是 fade + 12px y **slide-up**（而不是 SHOT 11 的 slide-down，方向对称）+ scale 0.92 → 1.0（260ms expoOut each）。

27.20s：SIX FORMS. 完成，整个 slogan 双行 typography 完整。

27.20-27.80s：在 SIX FORMS. 下方 30px 处，出现 6 个 capability pills，依次入场：

```
[any→md] [md→html] [html→md] [md→docx] [md→pdf ★NEW] [md→epub ★NEW]
```

每个 pill：
- 字体：JetBrains Mono Bold 14px, letter-spacing 0.16em
- 大小：10px×18px padding, 1.5px border
- 前 4 个：Ink text + Ink border + transparent background
- 后 2 个（NEW）：Terracotta text + Terracotta border + Mist (#F2EDE4) background + 右上角 -8/-10px 处 Terra Hot 「NEW」mini badge

每个 pill 间距 14px。整组水平居中（x=960），y=820。

入场：从左到右 staggered，每个 80ms delay，fade-in + 4px y slide-up (300ms expoOut)。

27.80-28.30s：副标行入场（y=890）：

```
md 是源代码，万物是产物。
```

字体：Noto Serif SC italic 26px, Ink, letter-spacing 0.04em
水平居中。

入场：fade-in + 8px y slide-up (400ms expoOut)。

28.30-29.00s：整体 hold。这是这部片最静态的一帧——所有元素到位，让观众"读完它"。

**[TYPE]**

- SIX FORMS.：Newsreader 700, 168px, Terracotta, letter-spacing -0.03em, line-height 0.95
- pills：JetBrains Mono Bold 14px, letter-spacing 0.16em, 1.5px border
- 副标：Noto Serif SC italic 26px, Ink, letter-spacing 0.04em

**[ANIM]**

- 26.50-27.20s · SIX FORMS. 字符 stagger（同 SHOT 11 镜像）
- 27.20-27.30s · short hold
- 27.30-27.80s · 6 pills cascade（相邻 delay 80ms，首尾相隔 400ms，每 pill 300ms）
- 27.80-28.30s · 副标入场（400ms）
- 28.30-29.00s · 整体 hold

**[AUDIO]**

- BGM: 26.50s peak swell 持续，至 27.20s 达到全片最响（-4dB）
- BGM: 27.20s 后 BGM 开始 sustain（不再增强，但保持 peak intensity）
- **SFX: impact (slogan SIX) at 26.50s — deep bass impact，比 ONE 镜的 impact 稍重半音 (-7dB)**
- SFX: 6 个 pills 入场时 staggered metallic clicks（每个 -24dB, 50ms）
- SFX: 27.80s 极轻 pen flourish（副标入场）

**[CHROME]**

- B: ON, version chip 持续
- D: ON, watermark 持续
- E: ON
- md 印章 (top-left): ON

**[ANTI-SLOP]**

- ✅ ONE SOURCE. 是 Ink, SIX FORMS. 是 Terracotta——分别代表「源」和「物」的色彩对比，不是装饰用色
- ✅ 6 pills 中 NEW 那两个 background 是 Mist #F2EDE4，不是「橙色填充」——克制
- ✅ NEW mini badge 在 pill 的右上角 -8/-10px 突出位置，但只有 9px 字号——细节签名的标准位置
- ✅ 副标用「，」中文逗号 + 句号「。」——是中文排版的尊重
- ✅ 这一帧（28.30s）是这支片的「marketing 用最完整一帧」——可以截图作为 thumbnail / X 海报 / 公众号封面图，所有信息都在一帧里：slogan + 6 capability + 副标 + 品牌印章 + version

**[WHY]**

这是 resolution 镜。

如果 SHOT 11 是 thesis（ONE SOURCE.），SHOT 12 就是 antithesis + synthesis（SIX FORMS. 加上完整 capability map）。

观众在这一帧 27.50s 时，应该一边听着弦乐 peak，一边视觉上 fully absorbed by typography——这是这部片最值得的 5 秒。

下一镜是收尾，让弦乐 decay，让 md 印章独自闪耀。

---

## SHOT 13 · "SIGN-OFF"

**[TIMECODE]** 29.00 — 30.00s (1.0s) `|` **FUNCTION** 结尾。让所有 slogan 元素退场，留下 md 印章独自闪耀。品牌印记。

**[VISUAL]**

29.00s：SIX FORMS. + 6 pills + 副标开始 hold-in-place。

29.20-29.60s：ONE SOURCE. + SIX FORMS. + 6 pills + 副标缓慢 fade out（每个 400ms linear，**不要 stagger**，是同步淡出——形成「画面在沉淀」的感觉）。

29.40s：top-left 的 md 印章字符从 56px 缓慢放大到 88px，同时位置从 (128, 88) 滑向画面中央 (960, 540)——这是 md 的「最后回归」。

29.40-29.80s：md 字符在画面中央 settle，size 88px, color Ink + Terracotta dot。

29.80-30.00s：md 字符下方 30px 出现一条短 Terracotta rule（120×2px，比 SHOT 03 短，更精致），从 0 长成。

30.00s：所有元素到位。最后一帧是：

```
                                                                  ● HUASHU-MD-HTML · v2.0
                                                                                              (top-right chrome)


                                            md.                   ← Newsreader 600, 88px, Ink + Terracotta dot
                                          ───                     ← Terracotta rule, 120×2px

                                                                                CREATED BY HUASHU-DESIGN
                                                                                              (bottom-right watermark)
```

整个画面只有 4 个可见元素：md 印章、accent rule、top-right chrome、bottom-right watermark（外加 paper texture）。所有其他全空。

**[TYPE]**

- md.：Newsreader 600, 88px, Ink + Terracotta dot
- accent rule: 120×2px Terracotta

**[ANIM]**

- 29.00-29.20s · 上一镜 hold（让观众完整吸收）
- 29.20-29.60s · ONE SOURCE. + SIX FORMS. + 6 pills + 副标同步 fade out（400ms linear, 同步）
- 29.40-29.80s · md 印章放大 + 滑到中央（400ms expoOut, size 56 → 88, position (128,88) → (960,540)）
- 29.80-30.00s · accent rule 展开（200ms expoOut, 0 → 120px）
- 30.00s · final hold（如果有 loop，loop 回 00.00s）

**[AUDIO]**

- BGM: 29.00s 开始 decay 进入 L6（全部 layers 渐弱）
- BGM: 29.40s 弦乐 fade，留下 piano + reverb tail
- BGM: 30.00s, 一切归于 silence + room tone
- **SFX: final stamp / sign-off at 29.40s（ink stamp + soft reverb, -14dB）**——md 落到中央时
- SFX: 极轻 paper rustle at 29.80s（accent rule 入场）

**[CHROME]**

- B: ON, 持续
- D: ON, 持续
- E: ON, 持续
- 其他全部 OFF

**[ANTI-SLOP]**

- ✅ 不用「Thank you」「Made with love」之类 sign-off 文字（廉价）
- ✅ 不用 logo 大放大（不需要）
- ✅ md 印章是这支片整个故事的真正主角，最后让它独自留在画面中央，是 resolution 的最简形式
- ✅ pause-and-look signature：最后一帧的 md. 在 88px Newsreader 字体下，Terracotta dot 是整个画面的视觉焦点——观众的眼睛会自然停留在这个 dot 上，然后看到下方的 accent rule，再到 top-right 的 version chip。这条「视线动线」是 visual hierarchy 设计的成功
- ✅ silence 在最后 0.2s 给画面留 breathing room

**[WHY]**

整部片始于一个空白页面，终于一个 md 印章 + 一抹赤陶橙。

这是首尾呼应（visual rhyme）：
- 0.0s：blank ivory page（空）
- 30.0s：ivory page + md（满）

观众从「空」走到「满」，但「满」其实只是一个 `md.` 字符——这就是「source-of-truth」的视觉宣言：**一切源于一个简单的 md。**

如果整部片让观众记住一帧，我希望是这一帧。
