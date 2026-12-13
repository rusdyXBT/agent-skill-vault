# Launch film 30s — shot-by-shot storyboard (detail)

Shots 01–07 of 13, each with timecode, function, visual, type, animation, audio, chrome state, anti-slop checks, and rationale. Shots 08–13 are in `launch-film-30s-storyboard-2.md`.

每一镜的格式：

```
SHOT NN · NAME
[TIMECODE]  |  FUNCTION
[VISUAL]     画面构图
[TYPE]       排版精确 spec
[ANIM]       每元素 in/out/easing/delay
[AUDIO]      music beat + SFX cue
[CHROME]     四角元素状态
[ANTI-SLOP]  通过的自检项
[WHY]        承接 + 推进
```

---

## SHOT 01 · "BLANK PAGE"

**[TIMECODE]** 00.00 — 01.50s (1.5s) `|` **FUNCTION** 开场。引观众进入。给「空」一个时间。

**[VISUAL]**

整个 1920×1080 是 Ivory paper #FAFAF6。**画面里什么都没有**。

唯一的存在：一层极淡的 paper texture（SVG 噪点 + 0.3% scale 极慢呼吸），几乎看不见，但赋予画面「这是一张真的纸」的潜意识。

构图：完全空。这是 Kenya Hara 意义上的「白」——不是「还没画」，是「内容本身」。

**[TYPE]** 无文本。

**[ANIM]**

- 0.00s · paper texture opacity 从 0 → 0.04（500ms linear）
- 0.50-1.50s · 整个画面 hold，无动作。让观众的眼睛适应这个白。
- 1.40-1.50s · 画面中央偏左（x=860, y=540）开始浮现一个 cursor 的位置（透明，下一镜才显形）

**[AUDIO]**

- BGM: room tone 进入 (300ms fade-in to -38dB)
- SFX: 无

**[CHROME]** A/B/C/D 全部隐藏；只有 Chrome E paper texture 在场。

**[ANTI-SLOP]**

- ✅ 没有 logo、没有「Loading...」、没有任何品牌前置
- ✅ 没有渐变、没有 effects
- ✅ 这一镜的「pause-and-look」signature：画面有质感（paper texture）但绝不抢戏

**[WHY]**

苹果 "Designed by Apple in California" 也是这样开场——给空白一个时间。它告诉观众「这部片需要你慢下来」。如果开场就堆 logo 和 chrome，观众的注意力被分散，后面 30 秒都收不回。

这 1.5 秒是这支片最重要的 1.5 秒之一。

---

## SHOT 02 · "THE CURSOR"

**[TIMECODE]** 01.50 — 03.00s (1.5s) `|` **FUNCTION** typewriter 诞生。第一个内容。

**[VISUAL]**

画面中央偏左（x=860, y=540），一个垂直的黑色 block（3px × 56px, Ink #1A1A1A）开始闪烁。这是 cursor。

闪烁两次（0.7s 一周期 × 2）后，cursor 后面开始逐字出现 `# markdown.md`，字体 JetBrains Mono 56px，颜色 Ink #1A1A1A，letter-spacing -0.01em。

每打一个字符，键盘 click 音响一次。打完最后一个字符（13 个字符总计），cursor 在 `.md` 之后继续闪烁 1 次。

**[TYPE]**

- Text: `# markdown.md`
- Font: JetBrains Mono 500 weight
- Size: 56px
- Color: Ink #1A1A1A
- Letter-spacing: -0.01em
- Position: horizontal center, y = 540（baseline，文字 vertical center 略低于此）

**[ANIM]**

- 01.50s · cursor block opacity 0 → 1 (200ms)
- 01.50-01.85s · cursor blink 第一次（off 200ms / on 200ms）
- 01.85-02.20s · cursor blink 第二次
- 02.20-02.85s · 13 个字符 staggered 出现，每个间隔 50ms（共 650ms 完成），每个字符各自 fade + 1px slide-down (180ms expoOut)
- 02.85-03.00s · cursor 在末尾再 blink 一次（最后一次，标志输入完成）

**[AUDIO]**

- BGM: piano 第一音敲击 at 01.50s (-22dB)
- SFX: keyboard click × 13 (每字一次, -18dB, 30ms each)
- SFX: 最后一次 cursor blink 后 200ms 静默（给下一镜 morph 让位）

**[CHROME]** 仍隐藏。

**[ANTI-SLOP]**

- ✅ cursor 不是 sci-fi 闪烁（不是 0.1s 极快闪烁），是 macOS terminal cursor 节奏的真实模拟
- ✅ typing 不是「字符一次性出现」，是真的有节奏的打字
- ✅ font 是 JetBrains Mono，不是 Courier 或 Menlo 这种系统默认 mono
- ✅ pause-and-look signature：cursor 的 3px 宽度（不是 2px 或 4px）—— 一个非常精确的细节，懂行的人会注意到这是「真实 terminal 设计的」

**[WHY]**

这一镜是 setup 的核心：**markdown 不是一个名词，它是一个动作**——它是「敲击键盘把字符变成结构」这件事本身。

cursor 是写作的最小单位。从一个 cursor 开始，是「源代码」的诞生。

下一镜的 morph 就建立在这个观众已经接受「我们在写 markdown」的前提上。

---

## SHOT 03 · "THE TRANSFORMATION"

**[TIMECODE]** 03.00 — 05.00s (2.0s) `|` **FUNCTION** 揭示 hero。`# markdown.md` morph 成 hero `md.`

**[VISUAL]**

第 03.00 秒：`# markdown.md`（56px mono）开始向中央收拢、放大、变形。

**morph 过程**（详细解构）：

- 03.00-03.30s（300ms）：`# markdown.md` 的 `#` 和 `arkdown` 部分淡出（opacity 1 → 0），同时 `m` 和 `d.md` 的 `md` 部分留下。
- 03.30-04.10s（800ms）：留下的 `md` 从 mono 字体 morph 成 Newsreader serif，从 56px 放大到 480px，从 Ink 变成 Ink（不变色），位置不变（仍在画面中央）。
- 04.10-04.80s（700ms）：在 `md` 字符的右下角，一个 Terracotta 句点 `.` 浮现（fade-in + scale 0.6 → 1 + overshoot easing）。
- 04.80-05.00s（200ms）：句点正式 settle，hero 完整。下方 30px 出现一条 320px 宽的赤陶橙细线（terracotta accent rule, 2px thick），从中心向两端展开。

**结束帧**：`md.`（Newsreader 600 weight, 480px, Ink with Terracotta dot）+ 下方一条赤陶橙细线。画面其他全空。

**[TYPE]**

- Text: `md.`（`md` Ink, `.` Terracotta）
- Font: Newsreader 600 weight
- Size: 480px (display L)
- Letter-spacing: -0.04em
- Color: `m`+`d` Ink #1A1A1A, `.` Terracotta #C2410C
- 在 hero 中线（y = 540）水平垂直居中
- accent rule 下方 30px，width 320px（从 0 长成）

**[ANIM]**

- 03.00-03.30s · `#` `arkdown` `md`（中段）淡出 (opacity 1 → 0, expoOut)
- 03.30-04.10s · `md` morph：fontFamily 切换、fontSize 从 56 → 480、weight 从 500 → 600（800ms expoOut，注意 morph 不是 abrupt 切换，而是 ghost 残影叠加 + scale up + opacity 切换）
- 04.10-04.80s · `.` 入场 (700ms overshoot, scale 0.6 → 1)
- 04.80-05.00s · accent rule width 0 → 320px (300ms expoOut)

**[AUDIO]**

- BGM: piano 第二音 at 03.00s (-20dB), 第三音 at 04.20s (-18dB) — piano 累积
- SFX: 03.00-03.20s soft whoosh（morph 开始时, -16dB）
- SFX: 04.10s subtle bloom（句点出现的瞬间, -20dB）
- SFX: 04.80s short paper rustle（accent rule 展开, -22dB）

**[CHROME]**

- 04.50s · Chrome B（version chip top-right）开始浮现 (fade-in 600ms)
  - 形态：`● HUASHU-MD-HTML · v2.0`
  - terracotta dot, mono text, Ink color
  - 进入位置：top: 78px, right: 80px
- 仍隐藏：Chrome A, C, D（A/D 在 Shot 04 入场，C 在 Shot 05）；E paper texture 在场

**[ANTI-SLOP]**

- ✅ morph 不是「淡出 + 淡入」的廉价 transition，是真正的字符变形（含 ghost 残影叠加）
- ✅ 句点是 hero 的「签名细节」（120% 做到的那个）：Terracotta 句点小如指甲，但是这部片的视觉锚点，**所有后面的镜头里这个句点都保留为 hero 标识**
- ✅ accent rule 不是装饰，是 hero 的 base line——它在 Shot 11 的 slogan 那里会再次出现，建立首尾呼应
- ✅ pause-and-look signature：480px Newsreader 'md' 的字距 -0.04em 让 m 和 d 之间几乎贴合但不接触，这是 Newsreader 这个字体在大字号时的招牌质感

**[WHY]**

这是 hero shot。后面 25 秒整部片的「主角」（`md.`）在此诞生。

morph 的设计哲学：**从 mono 到 serif，是从「我在打字」到「我在写作」的隐喻**。mono 是 typewriter，serif 是 publishing。md 同时是两者——它在键盘上敲，但它是 publishing 的源代码。

下一镜进入 ACT II，hero 已经站住了——它会被推到画面上方，让出空间给「物质化的产物」。

---

## SHOT 04 · "GATHERING" (any → md)

**[TIMECODE]** 05.00 — 08.50s (3.5s) `|` **FUNCTION** CAPABILITY 01 揭示。万物 → md。建立「md 是源」的世界观。

**[VISUAL]**

05.00s：hero `md.` 从画面中央（y=540）向上滑到 y=280（即 1/4 高度位置），同时缩小到 220px。

随后画面下半部（y=520 ~ y=900 区域）出现 6 张文件 cards，按顺序从画面外（下方 y=1140）飞入，沿一条隐形的抛物线轨迹向 md hero 收拢。

6 张 cards 的设计（**每张都是真实文件类型的迷你 demo，不是 fake bar lines**）：

```
.pdf   │ 双栏布局 + 页眉 "doc.pdf" + 页码 "— 12 —" + 几行真实排版的小文字
.docx  │ heading "On Markdown" + 副标 italic + 6 行段落 ascii
.pptx  │ 标题 "MD AS SOURCE" + 一个简化的 bar chart 占位
.xlsx  │ 6×4 的 spreadsheet 网格 + 一些数字
.epub  │ Apple Books 风的页面 + 章节标题 "Chapter 01"
.html  │ 一个浏览器 chrome（三个圆点 + URL bar "example.com"）+ 标题 + 段落
```

每张 card 尺寸 130×180px，白底 + Mica 边框 + 24°右上角 fold。

**飞行轨迹**：从下方 y=1140 出发，沿抛物线向 md hero 的「.」位置（约 x=960+50, y=280+90）汇聚。中段（在画面中部时）6 张 cards 排成扇形，每相邻两张间隔 220px。最终所有 6 张被 md 「吸收」（scale 1 → 0.5 + opacity 1 → 0，同时 position 收拢到一个点）。

吸收时机：从 05.60s 开始，每隔 0.18s 一张 launch。每张飞行 1.1s 后被吸收。最后一张 absorb 完成时间约 07.60s。

吸收完成后（07.60-08.20s），下方 60px 处出现 tagline：「万物 → md」（中文衬线，36px，Ink，italic）

08.20-08.50s · 整体 hold，准备进入 Shot 05。

**[TYPE]**

- hero `md.`：缩小到 220px（同 SHOT 03 字体规格）
- 6 cards 内部排版：JetBrains Mono 12-14px for labels, Newsreader 12-16px for content
- tagline「万物 → md」：Noto Serif SC 36px italic + 中间的 → 是 Newsreader italic + Terracotta
- 顶部 Chrome A 文字：JetBrains Mono 12px

**[ANIM]**

- 05.00-05.30s · hero md 缩放 + 上移（300ms expoOut）
- 05.30s · Chrome A capability counter 入场（CAPABILITY · 01 显示，第一个 dot 实心）
- 05.60-07.60s · 6 张 cards 依次发射（每张 launch delay = 5.60 + i × 0.18s, 飞行 1.1s，absorb at launch+1.1）
- 07.60-08.20s · tagline「万物 → md」入场（fade-in 400ms + slight y slide 12px → 0）
- 08.20-08.50s · hold

**[AUDIO]**

- BGM: piano arpeggio L2 进入 at 05.00s（-26dB → -20dB 渐入）
- SFX: file card whoosh × 6（每张 launch 时一次，每次 200ms，-20dB）
- SFX: absorb / ink drop（最后一张 card 被吸收时，-16dB）
- SFX: paper rustle（tagline 入场时，-22dB）

**[CHROME]**

- A（top-left capability counter）: ON, 显示 `CAPABILITY · 01`, 第一个 dot 实心
- B（version chip）: ON, 持续显示
- C（timeline ticker）: OFF (会在 SHOT 05 入场)
- D（watermark）: ON（本镜入场，持续到结尾）
- E（paper texture）: ON

**[ANTI-SLOP]**

- ✅ 6 张 cards 不是 emoji 也不是图标，是**有内部内容的迷你 demo**——每张都 readable
- ✅ 飞行轨迹是抛物线（重力感），不是直线（电脑感）
- ✅ 收拢时是「吸收」（scale + position 同时收）不是「叠加」
- ✅ 没有给 md 字符任何 glow 或 particle effects（不需要解释「md 在吸收」，观众自己看得懂）
- ✅ pause-and-look signature：每一张 card 在飞行中段 pause 看，都能读出来「这是个 PDF / 这是个 DOCX」——这就是 120% 做到的细节
- ✅ tagline 用「→」而不是「to」或「至」，是 markdown 自己的字符

**[WHY]**

这是 ACT II 的开门镜。如果观众看完这 3.5 秒没意识到「噢，md 是源」，后面的镜头就白做了。

3.5 秒里有 3 个 micro-narrative beats：
1. hero 让位（md 上移）—— 暗示「我让位给我的产物们」
2. 6 个产物现身 —— 揭示「我能收的东西」
3. 全部归位回 md —— 「但他们最终都是 md」

下一镜进入 md → html 的正向流动——观众已经接受「md 是源」，现在 ready to see「md 怎么变」。

---

## SHOT 05 · "FIRST FLOWER · HTML" (md → html)

**[TIMECODE]** 08.50 — 11.50s (3.0s) `|` **FUNCTION** CAPABILITY 02。第一次正向输出。建立 ScenePipeline 模式（后续 5 镜共用此结构）。

**[VISUAL]**

08.50s：hero `md.` 从中心上方位置滑到画面左侧（x=480, y=540），尺寸保持 220px。

同时画面右侧 (x=1400, y=540) 出现一个 destination card：模拟「Tufte CSS 风的 essay html」。

destination card 设计（**真实可读的内容，不是 bar lines**）：

```
┌─────────────────────────────────┐
│                                  │
│  On Markdown                     │  ← Newsreader 600, 32px, Ink
│  AN ESSAY · 2026                 │  ← Mono 11px, 0.18em, Smoke
│  ▬▬▬                             │  ← Terracotta rule 60×3px
│                                  │
│  md is the source of truth.      │  ← Newsreader 400, 18px, line-height 1.7
│  Anything else is product.       │
│  We write once. Publish six      │
│  ways. The river forks; the      │
│  spring stays the same.          │
│                                  │
│  ─ huashu, 2026.05.11            │  ← italic 14px, Smoke
│                                  │
│  article.html · TUFTE THEME      │  ← Mono 10px, 0.18em, Smoke (bottom)
└─────────────────────────────────┘
   宽 480px × 高 560px
   白底 + Mica border + 24° 角折
```

md 字符与 destination card 之间用一条 terracotta 细线连接，从 md 的 dot 出发，向右生长 380px，箭头 head 触达 card 左边界。线上方 30px 处显示 label「md → html」（JetBrains Mono 14px Terracotta，letter-spacing 0.14em）。

09.80s 时：Chrome C（timeline ticker）首次入场，固定在 y=1000 处。

**[TYPE]**

- 见 visual description 内嵌
- label「md → html」字号 14px， Mono Bold，Terracotta，letter-spacing 0.14em
- destination card 顶部 chapter title 是 Newsreader 600, 32px, Ink
- destination card 底部小印 mono 10px Smoke 0.18em

**[ANIM]**

- 08.50-08.80s · hero md 从 center-top 滑到 left-mid（300ms expoOut）
- 08.80-09.10s · arrow line 从 md.dot 起点向右生长（300ms expoOut, 0 → 380px）
- 09.10s · arrow head 浮现（200ms overshoot）
- 09.20-09.40s · label「md → html」入场（fade-in + 8px y slide-down, 300ms expoOut）
- 09.40-10.10s · destination card 整体入场（700ms expoOut, scale 0.85 → 1 + opacity 0 → 1）
- 10.10-10.80s · destination card 内部 staggered 入场：title (400ms delay 0) → 副标 metadata (delay 200ms) → terracotta rule (delay 400ms) → 6 行正文 (each delay 60ms cascade) → 签名 (delay 1000ms) → bottom mono (delay 1100ms)
- 10.80-11.50s · hold + 微观呼吸 (整体 scale 1 → 1.005 → 1, 600ms ease-in-out infinite, 但本镜只播放半个周期)

**[AUDIO]**

- BGM: cello drone L3 入场 at 09.00s (-30dB → -24dB)
- SFX: chime: capability 02 at 09.00s (-18dB)
- SFX: paper rustle（card 入场时, -22dB）
- SFX: micro ticks（每行文字 staggered 入场时, -26dB each）

**[CHROME]**

- A: 推进到 `CAPABILITY · 02`, 第二个 dot 实心
- B: ON
- **C: 首次入场** at 09.80s，`any→md  ━━━━●━━━━━  md→html  ─  html→md  ─  md→docx  ─  md→pdf  ─  md→epub`，进度点 ● 位于第二格上方
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ destination card 的「On Markdown」essay 内容是真的可读的英文哲学小段，不是 Lorem ipsum
- ✅ 「article.html · TUFTE THEME」这个小印是「pause 时能读出来的细节签名」
- ✅ 没用任何 glow 或 particle 来「强调」md → html 的转换——靠 typography 和构图自己讲清楚
- ✅ arrow line 不是 dashed 或 dotted（避免「网页教程」感），是 1.5px 实线 Terracotta
- ✅ pause-and-look signature：destination card 顶部的「AN ESSAY · 2026」副标用了 Newsreader 的 small caps OpenType feature，0.18em 字距——是这一镜的 120% 细节

**[WHY]**

这是 ScenePipeline 模式的首次建立。后续 5 个 capability shots 都会按这个结构推进：
1. md 在左、destination 在右
2. arrow + label 在中间
3. destination card 内部 staggered 入场（每个 card 都有 6-8 个文字层级）
4. card 内容是真实可读的，不是 fake bar lines

观众看到第二次（SHOT 06）就会理解这个模式，看到第六次（SHOT 09）会有「啊，又来一次，但这次是 NEW」的感觉——这正是 ACT II 的节奏设计。

---

## SHOT 06 · "REVERSE FLOW · MD" (html → md)

**[TIMECODE]** 11.50 — 14.50s (3.0s) `|` **FUNCTION** CAPABILITY 03。反向归档：html → md。建立「双向流」概念。

**[VISUAL]**

cross-dissolve 进入。前一镜的 destination card 在 11.50-11.80s 内缩小退场到右下角，新的 destination card（这次显示 markdown 源代码）从右侧入场。

新的 destination card 设计：**深底 markdown source 视图**（与 SHOT 05 的浅底 html 形成视觉对比）。

```
┌─────────────────────────────────┐
│                                  │  ← 背景 Charred #2A2620
│  # On Markdown                   │  ← Terracotta, mono 14px
│                                  │
│  An essay · 2026                 │  ← Smoke, mono 14px
│                                  │
│  > md is the source.             │  ← italic Smoke, mono 14px
│  > Anything else is **product**. │     `**product**` 高亮 mica + bold
│                                  │
│  - 1 source                      │  ← mono 14px Smoke
│  - 6 forms                       │
│  - ∞ outputs                     │
│                                  │
│  essay.md · CLEAN MARKDOWN       │  ← bottom Mono 10px Smoke
└─────────────────────────────────┘
   480×560px, Charred 底, 顶部 24° 角折是 Cinder
```

arrow direction 反向：从右侧 destination card 向左 md 字符方向（短 Terracotta 线 + 箭头 head 指向左）。label 改为「html → md」。

**关键差异点**（和 SHOT 05 形成 visual rhyme）：
- destination 在右、md 在左（同 SHOT 05）
- 但 arrow direction 反向（visual: 我们在归档/拉回来）
- card 是深底（视觉对比，强调这是 source）

**[TYPE]**

- 全卡片内部都是 JetBrains Mono 14px
- markdown 语法元素配色：`#` 标题 Terracotta，`>` 引用 italic Smoke，`**bold**` Mica + bold，列表 dash Smoke
- bottom mono 10px Smoke

**[ANIM]**

- 11.50-11.80s · 上一镜 card 退场（缩 → 右下角, fade out）+ md 字符保持
- 11.80-12.10s · arrow line 反向生长（这次从右向左, 300ms expoOut）
- 12.10s · arrow head（指向左）浮现
- 12.20-12.40s · label「html → md」入场
- 12.40-13.10s · 新 destination card 入场（同 SHOT 05 入场逻辑）
- 13.10-13.80s · markdown 内部 6 行 staggered 入场（每行 100ms delay）
  - 特殊 micro-detail：每一行入场时模拟 typewriter——line 的 character-by-character cascade reveal（让观众感觉到「这是 markdown 被「写出来」的过程」）
- 13.80-14.50s · hold

**[AUDIO]**

- BGM: 持续 L1+L2+L3 layers
- SFX: chime: capability 03 at 12.00s (-18dB)
- SFX: paper rustle (12.40s)
- SFX: 每行入场时极弱 keyboard click ticker（-26dB each, 100ms apart）

**[CHROME]**

- A: 推进到 `CAPABILITY · 03`，第三个 dot 实心
- B: ON
- C: 进度点 ● 滑到「html→md」位置
- D: ON
- E: ON

**[ANTI-SLOP]**

- ✅ 这是整支片唯一整张深底的 destination card（Shot 09 的封面区也是 Charred，但有阅读器 frame 包裹）——刻意制造视觉对比，让观众知道「这是 source code」，不是「又来一个 destination」
- ✅ markdown 内部的 syntax highlighting 用的颜色不是 cyber 配色（不是 VS Code Dark+ 那种），是出版社配色（Terracotta + Smoke + Mica）
- ✅ 「essay.md · CLEAN MARKDOWN」底部小印 → pause-and-look signature
- ✅ 反向 arrow 不是「U-turn 曲线」，是直线 + 反向箭头——保持结构一致性

**[WHY]**

这一镜的真正作用不是「秀 capability 03」，是**告诉观众这条管道是双向的**。

如果整支片 6 个 capability 都是从 md 向外辐射，观众会以为「md 只是出去」。第 3 个 capability 让流动反向，建立「md 是一切的中枢」的世界观。

这是为什么 capability 顺序我选了 02 (md→html) → 03 (html→md) → 04 (md→docx) ——故意把反向 capability 卡在第 3 位，最大化「双向流」的认知 surprise。

---

## SHOT 07 · "PUBLISHER GRADE · DOCX" (md → docx)

**[TIMECODE]** 14.50 — 17.50s (3.0s) `|` **FUNCTION** CAPABILITY 04。出版社品位 docx。建立「md 不只是给程序员的」论点。

**[VISUAL]**

回到浅底，回到「md 在左、destination 在右」。

destination card 设计：**出版社级 docx 章节首页**（高密度信息，但完全克制）。

```
┌─────────────────────────────────┐
│                       ON MARKDOWN│  ← page header, right-aligned, Newsreader italic 9px, Smoke
│  CHAPTER · 01                    │  ← Terracotta mono 11px bold 0.22em
│                                  │
│  On Markdown                     │  ← Newsreader 700, 36px, Ink, lh 1.1
│  A short essay on source-of-truth│  ← Newsreader italic 14px, Smoke
│  thinking                        │
│                                  │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━     │  ← Terracotta full-width rule 3px
│                                  │
│  ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬       │  ← 10 lines of mica bar paragraphs
│  ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬           │     (varied widths 76-95%)
│  ...                             │
│                                  │
│                — 1 —             │  ← page number, centered, mono 10px Smoke
└─────────────────────────────────┘
   480×580px, white card, Mica border, 24° corner fold
```

**特别细节**：
- 顶部右上角的「page header」（书名 italic 灰色 mono）是真实出版社 docx 的细节签名
- 「CHAPTER · 01」前缀让观众一眼意识到「这是一本书的一页，不是一篇文章」
- terracotta full-width rule（不是细线，而是 3px 粗 rule）是出版社章节首页的招牌
- 底部 page number「— 1 —」前后的破折号是 Newsreader 的 em-dash，不是 hyphen

**[TYPE]**

- page header: Newsreader italic 9px, Smoke, letter-spacing 0.14em
- CHAPTER · 01: JetBrains Mono Bold 11px, Terracotta, letter-spacing 0.22em
- main title: Newsreader 700, 36px, Ink, line-height 1.05
- subtitle: Newsreader italic 14px, Smoke
- terracotta rule: 3px thick, full card width
- bar paragraphs: Mica color #E6E1D6, height 6px
- page number: JetBrains Mono 10px, Smoke, letter-spacing 0.18em

**[ANIM]**

- 14.50-14.80s · 前一镜 card 退场 + md 保持
- 14.80-15.10s · arrow line 正向生长
- 15.10s · arrow head, label「md → docx」入场
- 15.30-16.10s · destination card 整体入场
- 16.10-17.00s · 内部 stagger：page header (delay 0) → CHAPTER 标 (delay 100ms) → title (delay 300ms) → subtitle (delay 500ms) → rule (delay 700ms) → 10 行段落 cascade (delay 850ms + 60ms cascade) → page number (delay 1600ms)
- 17.00-17.50s · hold

**[AUDIO]**

- BGM: 持续；at 15.00s BGM 整体 swell +2dB（暗示我们在向高潮推进）
- SFX: chime: capability 04 at 15.00s (-18dB)
- SFX: paper rustle (15.30s)

**[CHROME]**

- A: `CAPABILITY · 04`, 第四个 dot 实心
- B/C/D/E: ON

**[ANTI-SLOP]**

- ✅ 不写「这是一本书的内页 mockup」的解释字（让排版自己说话）
- ✅ bar paragraphs 用 Mica（#E6E1D6）这种极淡灰色，不是黑色——给「这是排版样式预览，不是真内容」的诚实信号
- ✅ pause-and-look signature：顶部 right-aligned page header italic——99% 的观众不会看，1% 的设计师看到会知道「这家做了功课」
- ✅ 这一镜是 6 个 capability 里色彩最饱和的（Terracotta 占了 page rule + chapter label + 顶部右 chrome counter）——刚好在故事弧的中段，符合「向高潮 build-up」的曲线

**[WHY]**

CAPABILITY 04 是承上启下的关键一镜：
- 它确认了「md 不只是 web 用」——它能做出版社级别的 docx
- 它建立了「印刷品」的视觉语境，为 SHOT 08（pdf）和 SHOT 09（epub）做准备

观众看完这一镜，对「md → 印刷品」这条链条 ready。接下来两镜的 NEW 标签就有了承接。
