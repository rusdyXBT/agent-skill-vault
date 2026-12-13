# TikTok Trend Skills

TikTok only: trend analysis + Indonesia statistics + content skills.
Kept separate from [Learn From Mistakes](learn-from-mistakes.md).
Every skill below is copied in full into [`skills/`](skills/) in this
repo — not just linked. Free sources first; paid/API-gated skills are
listed at the bottom and deliberately not copied.

## Free data sources

1. **TikTok Creative Center** — official, free, Indonesia region.
   https://ads.tiktok.com/business/creativecenter
   Trending hashtags with post/view counts and 7/30/90-day curves;
   trending Indonesia videos (views, engagement, 6-second views).
   Logged out only the top rows show; a free TikTok login opens more.
2. **Tokchart** — fastest-rising sounds on TikTok Indonesia, updated
   daily, free top 10.
3. **Google Trends** — Indonesia keyword interest rising or falling, free.

Note on APIs: TikTok's official Research API is free but restricted to
approved academic/non-profit researchers in eligible regions (Indonesia
is not eligible; creators/commercial users are rejected). The Display
API only reads accounts that authorize your app. So free trend research
runs through Creative Center + Tokchart, not an API.

## Free TikTok skills (copied into this repo)

1. [tiktok-marketing](skills/tiktok-marketing/SKILL.md) — trend + viral strategy; data gathered by web research. (license not clearly stated at source, elophanto/elophanto)
2. [tiktok-growth](skills/tiktok-growth/SKILL.md) — grow the account from its own numbers, not generic benchmarks. (MIT, social-media-skills/skills)
3. [tiktok-captions](skills/tiktok-captions/SKILL.md) — scripts, SEO captions, 9:16 safe-zone layouts, hooks. (MIT, kostja94/marketing-skills)
4. [tiktok-script](skills/tiktok-script/SKILL.md) — first-3-seconds hook + short-video structure. (MIT, social-media-skills/skills)
5. [content-repurposer-sms](skills/content-repurposer-sms/SKILL.md) — one video into several cuts/formats without starting from zero. (MIT, blacktwist/social-media-skills)
6. [social-content](skills/social-content/SKILL.md) — general organic social content strategy (upstream name: `social`). (MIT, coreyhaines31/marketingskills)

## Deep analysis: how the layers fit (13 Dec 2026)

Checked directly on skills.sh/GitHub. Free TikTok skills exist, but
almost everything with real data (scrapers/APIs) is paid. Free =
strategy guidance + the official free data sources above.

### Layer 1 — Trend (what is rising)
Creative Center (Indonesia) + Tokchart + Google Trends, with
tiktok-marketing as the companion skill. Required output: rising
hashtags, rising sounds, example videos, momentum.

### Layer 2 — Hook + script (why people stop scrolling)
tiktok-script: hook in the first 3 seconds, one idea per video.
Team rules: hook in the first frame and first caption line, no cold
open, never promise what the video does not pay off.

### Layer 3 — Caption + hashtags
tiktok-captions: captions TikTok search can read. Team rules: max 5
hashtags, different per video, never uniform, never just #fyp.

### Layer 4 — Growth from your own numbers
tiktok-growth: read the account's own numbers. Measure views, retention,
shares, saves, follows per video. Repeat winning formats; drop losing
formats and record why.

### Layer 5 — Repurposing
content-repurposer-sms + social-content: stretch one video into several
formats; general social strategy across platforms.

### Weekly rhythm
1. Monday: analyze 7-day Indonesia trends (Creative Center + Tokchart).
2. Pick at most 3 trends that fit your lane; discard the rest.
3. Build hook + script from the chosen trends; caption differs per video.
4. Post, then at week end read your own numbers: repeat winning formats,
   record why losing formats lost (learn from mistakes).

## How to analyze Indonesia trends (free, in order)

1. Open Creative Center, set region **Indonesia**, period 7 days.
2. Note rising hashtags: name, posts, views, curve up or down.
3. Check trending Indonesia videos: hook, format, duration, sound.
4. Check Tokchart: fastest-rising sounds today.
5. Match to your own lane: trends that do not fit are discarded, never forced.
6. Report: trend, numbers, momentum (rising/peak/falling), example video,
   one way to use it in your lane. Numbers without a source are banned.

## Deliberately NOT included (paid)

- discovering-viral-tiktok-content-trends, tt-audience-insights,
  tiktok-research: need an Apify token; free only as starting credit.
- social-trend-research, Crawlora tiktok-research, scrapesocial-tiktok:
  need a paid API key.
- tiktok-scraper / tiktok-api on skills.sh: paid scraper/API routes.
- apify-trend-analysis, apify-content-analytics,
  analyzing-competitor-tiktok-content-strategy, transcript-intelligence,
  audience-research: strong data, paid tokens/APIs.

## MUST BE APPLIED AND USED

- TikTok trend analysis must use the free sources above, never invented numbers.
- Do not install paid TikTok skills without owner approval.
