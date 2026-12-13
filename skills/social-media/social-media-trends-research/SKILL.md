<!-- Copied into Agent Skill Vault. Source: bundle Naskah (no original link recorded) | License: unknown unless stated in the skill itself. -->

---
name: social-media-trends-research
description: "Programmatic social media and marketing research using free tools: pytrends (Google Trends, geo Indonesia), Reddit public JSON (no API keys), and browser.search / wide-research as the Perplexity MCP replacement in Muse. Use when finding trending topics in a niche, tracking keyword velocity and volume, monitoring Reddit discussions, discovering what's going viral, or researching content opportunities before writing naskah for Indonesian short-video lanes. Zero-cost research stack with built-in rate limiting. Trends are used only to find topics and premises, never as proof of truth and never for posting."
---

# Social Media Trends Research

## Adaptasi script agent

Wajib dibaca dulu. Bagian ini mengikat dan menang atas isi hulu bila
bertentangan.

- **Sumber hulu:** `drshailesh88/integrated_content_os`, folder skill
  `skills/cardiology/social-media-trends-research/` (SKILL.md 985 baris,
  `scripts/trend_research.py`, `scripts/reddit_scraper.py`, diaudit penuh
  2026-12-11). Repo induk **tanpa lisensi** (tidak ada file LICENSE di
  root) — hanya folder skill ini yang diambil, jangan klaim lisensi yang
  tidak ada.
- **Hasil audit hulu (aman, 2026-12-11):** tidak ada instruksi tersembunyi,
  tidak ada kredensial/token/key, tidak ada exfiltrasi (satu-satunya
  panggilan keluar: Google Trends via pytrends dan endpoint JSON publik
  Reddit), tidak ada `curl`/`wget`/shell ke host tak dikenal. Skrip
  `scripts/perplexity_search.py` dirujuk hulu tetapi **tidak ada** di folder
  skill repo — rujukan itu dihapus di adaptasi ini. Pemeriksa keamanan
  pihak ketiga (snapshot 2026-12-04): Gen Agent Trust Hub Pass, Socket
  Pass, Snyk Warn — tidak ada temuan yang menghalangi instalasi.
- **Default Indonesia (bukan India):** semua contoh bawaan diubah —
  `geo='IN'` → `geo='ID'`, `hl='en-US'` → `hl='id-ID'`, `tz=330` (IST) →
  `tz=420` (WIB), `pn='india'` → `pn='indonesia'`. Contoh kata kunci
  kardiologi (`heart health`, `cardiology`, `cholesterol`) diganti contoh
  lane script agent; subreddit contoh diganti `indonesia`,
  `HorrorStories`, `todayilearned`.
- **Perplexity MCP TIDAK tersedia di Muse — jangan instal MCP, jangan
  pakai API key, jangan bypass.** Penggantinya: `browser.search` dan skill
  bawaan `wide-research` (lihat Tool 3). Semua template query Perplexity
  hulu dipakai lewat pengganti itu, dengan niche lane Indonesia.
- **pytrends opsional.** Bila `pytrends` belum terpasang, pakai
  `browser.search` / `wide-research` + Reddit JSON manual; skill tetap
  bisa dipakai tanpa menjalankan kode Python. Jangan pernah
  `pip install --break-system-packages`. Bila owner menyetujui instalasi
  library, pasang di venv (`python3 -m venv`, lalu `pip install pytrends
  requests`) atau via `uv` — tanpa key, tanpa bypass.
- **Catatan nama hulu "yars":** ringkasan hulu menyebut `yars` untuk
  Reddit, tetapi kode yang dikirim memakai `requests` ke endpoint JSON
  publik Reddit — yang dipakai adalah kode `requests` itu.
- **Rujukan skill hulu yang TIDAK terpasang di script agent diabaikan:**
  `content-marketing-social-listening`, `perplexity-search`,
  `cardiology-content-repurposer`, `authentic-voice`. Pengganti
  script agent ada di bagian "Integration with Writing Skills" di bawah.
- **Aturan INTI menang mutlak** (`AGENT-NASKAH-INTI__2.md`):
  tren dipakai **hanya untuk mencari topik/premis naskah, BUKAN untuk
  memposting** — script agent tidak posting sendiri. Tren viral **bukan
  bukti kebenaran**: klaim LS/KH/FU tetap wajib sumber berperingkat A/B,
  C tidak dipakai; hadits dhaif/maudhu' dilarang; jangan mengarang
  ayat/hadits/kutipan; wajah nabi/tokoh suci tidak pernah ditampilkan.
  Topik hasil tren wajib dicek ke ledger anti-dobel (kunci-topik, 90 hari)
  sebelum ditulis; hook 3 detik, caption maks 400 karakter, hashtag maks
  5, durasi per lane (LS 120, KH 125, SH 110, TC/TK/FU 150 kata/menit).
  Jangan meniru naskah/karakter kreator lain hanya karena sedang tren;
  tren dipakai sebagai sinyal minat audiens, lalu premis ditulis orisinal
  per lane (pakai `premise-workshop`, `idea-generation`,
  `last30days-skill`, `breakout-detector`).
- **Lane yang memakai skill ini:** terutama riset topik/premis —
  FU Example Lane (fakta yang sedang dicari orang), SH Example Lane (tema
  horor yang sedang ramai), LS/KH (pertanyaan keislaman yang sedang
  dicari — sumber tetap A/B), TC/TK (format/lelucon yang sedang tren,
  tanpa meniru kreator lain).

## Overview

Programmatic trend research using three free tools:

- **pytrends**: Google Trends data (velocity, volume, related queries)
- **Reddit via public JSON endpoints**: Reddit scraping without API keys
- **browser.search / wide-research (Muse)**: Twitter/X, TikTok, and Web
  trends — the replacement for Perplexity MCP, which is not available in
  Muse (see Tool 3)

This skill provides executable code for trend research. Use alongside
`last30days-skill`, `social-media-research`, and `breakout-detector` for
strategy and `wide-research` for deep queries.

## Quick Setup

```bash
# Install dependencies (one-time, inside a venv — never --break-system-packages)
python3 -m venv ~/.venv-trends
source ~/.venv-trends/bin/activate
pip install pytrends requests
```

No API keys required. Reddit scraping uses public .json endpoints.

---

## Tool 1: pytrends (Google Trends)

### What It Provides

- Real-time trending searches by country
- Interest over time for keywords
- Related queries (rising = velocity indicators)
- Interest by region
- Related topics

### Basic Usage

```python
from pytrends.request import TrendReq
import time

# Initialize (no API key needed)
pytrends = TrendReq(hl='id-ID', tz=420)  # tz=420 for Indonesia (WIB)

# Get real-time trending searches
trending = pytrends.trending_searches(pn='indonesia')

print(trending.head(20))
```

### Research Your Niche Keywords

```python
from pytrends.request import TrendReq
import time

pytrends = TrendReq(hl='id-ID', tz=420)

# Define your niche keywords (max 5 per request)
keywords = ['kisah nabi', 'cerita horor Indonesia', 'fakta unik']

# Build payload
pytrends.build_payload(keywords, timeframe='now 7-d', geo='ID')

# Get interest over time
interest = pytrends.interest_over_time()

print(interest)

# CRITICAL: Wait between requests to avoid rate limiting
time.sleep(3)

# Get related queries (THIS IS GOLD - shows rising topics)
related = pytrends.related_queries()

for kw in keywords:
    print(f"\n=== Rising queries for '{kw}' ===")
    rising = related[kw]['rising']
    if rising is not None:
        print(rising.head(10))
```

### Find Viral/Breakout Topics

```python
from pytrends.request import TrendReq
import time

pytrends = TrendReq(hl='id-ID', tz=420)

def find_breakout_topics(keyword, geo=''):
    """Find topics with explosive growth (potential viral content)"""
    pytrends.build_payload([keyword], timeframe='today 3-m', geo=geo)
    time.sleep(3)  # Rate limiting

    related = pytrends.related_queries()
    rising = related[keyword]['rising']

    if rising is not None:
        # Filter for breakout topics (marked as "Breakout" or very high %)
        breakouts = rising[rising['value'] >= 1000]  # 1000%+ growth
        return breakouts
    return None

# Example usage
breakouts = find_breakout_topics('cerita horor Indonesia', geo='ID')
print(breakouts)
```

### Rate Limiting Rules for pytrends

```python
import time

# SAFE: 1 request per 3-5 seconds for casual use
time.sleep(5)

# BULK RESEARCH: 1 request per 60 seconds
time.sleep(60)

# If you get rate limited (429 error): Wait 60-120 seconds, then continue
# If persistent issues: Wait 4-6 hours before resuming
```

### Useful Timeframes

| Timeframe | Use Case |
|-----------|----------|
| `'now 1-H'` | Last hour (real-time spikes) |
| `'now 4-H'` | Last 4 hours |
| `'now 1-d'` | Last 24 hours |
| `'now 7-d'` | Last 7 days (best for trends) |
| `'today 1-m'` | Last 30 days |
| `'today 3-m'` | Last 90 days (velocity analysis) |
| `'today 12-m'` | Last year (seasonal patterns) |

---

## Tool 2: Reddit (No API Keys - Public JSON Endpoints)

### What It Provides

- Search Reddit for any keyword
- Get hot/top/rising posts from subreddits
- Post engagement data (upvotes, comments)
- No authentication required

### Basic Usage

```python
import requests
import time

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

# Search Reddit for your niche
url = "https://www.reddit.com/search.json?q=kisah+nabi&limit=10&sort=relevance&t=week"
response = requests.get(url, headers=headers, timeout=10)
data = response.json()

# Display results
for child in data.get('data', {}).get('children', []):
    post = child.get('data', {})
    print(f"Title: {post.get('title')}")
    print(f"Subreddit: r/{post.get('subreddit')}")
    print(f"Score: {post.get('score')}")
    print("---")
```

### Get Hot Posts from Specific Subreddits

```python
import requests
import time

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

# Define subreddits relevant to your niche (adapt to the lane)
subreddits = ['indonesia', 'HorrorStories', 'todayilearned']

for sub in subreddits:
    print(f"\n=== Hot in r/{sub} ===")
    try:
        url = f"https://www.reddit.com/r/{sub}/hot.json?limit=10"
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()

        for child in data.get('data', {}).get('children', [])[:5]:
            post = child.get('data', {})
            print(f"- [{post.get('score')}] {post.get('title')[:60]}...")
    except Exception as e:
        print(f"Error: {e}")

    time.sleep(3)  # Rate limiting between requests
```

### Using the Bundled Reddit Scraper

A helper class is included in `scripts/reddit_scraper.py`:

```python
from scripts.reddit_scraper import SimpleRedditScraper

scraper = SimpleRedditScraper()

# Search
results = scraper.search("fakta unik", limit=20)
for post in results['posts']:
    print(f"[{post['score']}] r/{post['subreddit']}: {post['title']}")

# Get subreddit hot posts
results = scraper.get_subreddit("indonesia", sort="hot", limit=10)
for post in results['posts']:
    print(f"[{post['score']}] {post['title']}")
```

### Rate Limiting Rules for Reddit

```python
import time

# SAFE: 1 request per 2-3 seconds
time.sleep(3)

# If you get 429 errors: Wait 5-10 minutes
# Never do more than 60 requests per hour
```

---

## Tool 3: Pengganti Perplexity MCP — browser.search / wide-research (Muse)

Perplexity MCP **TIDAK tersedia di Muse**. Jangan instal MCP Perplexity,
jangan pakai API key Perplexity, jangan pakai `scripts/perplexity_search.py`
(file itu tidak ada di folder skill hulu). Gunakan skill bawaan Muse untuk
platform yang tidak bisa di-scrape langsung:

- **`browser.search`** — pencarian web cepat untuk tren Twitter/X,
  TikTok, YouTube, dan web umum minggu ini.
- **Skill bawaan `wide-research`** — riset mendalam lintas sumber untuk
  pertanyaan tren yang butuh banyak sumber sekaligus.

Pakai template query hulu di bawah lewat pengganti itu, dengan
`[NICHE LANE]` diganti niche lane Indonesia (mis. "kisah nabi",
"cerita horor Indonesia", "fakta unik", "animasi komedi Indonesia").

### Query Templates for Trend Research

**Twitter/X Trends:**

```
"What are the most discussed [YOUR NICHE] topics on Twitter/X this week?
Include specific examples of viral tweets and their engagement."
```

**TikTok Trends (Indonesia):**

```
"What [YOUR NICHE] content is trending on TikTok right now?
Include hashtags, view counts, and content formats that are working."
```

**YouTube Trends:**

```
"What [YOUR NICHE] videos are getting the most views on YouTube this week?
Include channel names, view counts, and video topics."
```

**LinkedIn Professional:**

```
"What [YOUR NICHE] topics are professionals discussing on LinkedIn this week?
Include examples of high-engagement posts."
```

**General Viral Content:**

```
"What [YOUR NICHE] content has gone viral across social media in the past 7 days?
Include platform, format, and why it resonated."
```

### Using browser.search / wide-research for Trend Research

If a trend question needs live web data in Muse:

```text
1. browser.search with the template query above (niche = lane, region = Indonesia).
2. For a deeper dive, run wide-research with the same question and a 7-day window.
3. Cross-check the answer against pytrends rising queries and Reddit
   before treating it as a real trend — one platform alone is not proof.
```

---

## Combined Research Workflow

### Complete Trend Research Function

```python
from pytrends.request import TrendReq
import requests
import time
import json
from datetime import datetime

class TrendResearcher:
    def __init__(self):
        self.pytrends = TrendReq(hl='id-ID', tz=420)
        self.reddit_headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def _reddit_request(self, url):
        """Make a Reddit API request."""
        try:
            response = requests.get(url, headers=self.reddit_headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            return {'error': str(e)}

    def research_niche(self, keywords, subreddits=None, geo='ID'):
        """
        Complete trend research for a niche.

        Args:
            keywords: List of keywords (max 5)
            subreddits: List of subreddit names to monitor
            geo: Geographic region code

        Returns:
            Dictionary with all research data
        """
        results = {
            'timestamp': datetime.now().isoformat(),
            'keywords': keywords,
            'google_trends': {},
            'reddit': {},
            'recommendations': []
        }

        # 1. Google Trends - Interest Over Time
        print("📊 Fetching Google Trends data...")
        try:
            self.pytrends.build_payload(keywords[:5], timeframe='now 7-d', geo=geo)
            results['google_trends']['interest'] = self.pytrends.interest_over_time().to_dict()
            time.sleep(5)

            # Related queries (rising topics)
            related = self.pytrends.related_queries()
            results['google_trends']['rising_queries'] = {}
            for kw in keywords[:5]:
                rising = related[kw]['rising']
                if rising is not None:
                    results['google_trends']['rising_queries'][kw] = rising.head(10).to_dict()
            time.sleep(5)
        except Exception as e:
            results['google_trends']['error'] = str(e)

        # 2. Reddit Research
        print("👽 Fetching Reddit discussions...")
        if subreddits:
            for sub in subreddits[:5]:
                try:
                    url = f"https://www.reddit.com/r/{sub}/hot.json?limit=10"
                    data = self._reddit_request(url)
                    posts = []
                    for child in data.get('data', {}).get('children', [])[:5]:
                        post = child.get('data', {})
                        posts.append({
                            'title': post.get('title', ''),
                            'score': post.get('score', 0),
                            'comments': post.get('num_comments', 0)
                        })
                    results['reddit'][sub] = posts
                    time.sleep(3)
                except Exception as e:
                    results['reddit'][sub] = {'error': str(e)}

        # 3. Keyword search on Reddit
        print("🔍 Searching Reddit for keywords...")
        for kw in keywords[:3]:
            try:
                url = f"https://www.reddit.com/search.json?q={kw}&limit=10&sort=relevance&t=week"
                data = self._reddit_request(url)
                posts = []
                for child in data.get('data', {}).get('children', [])[:5]:
                    post = child.get('data', {})
                    posts.append({
                        'title': post.get('title', ''),
                        'subreddit': post.get('subreddit', ''),
                        'score': post.get('score', 0),
                        'comments': post.get('num_comments', 0)
                    })
                results['reddit'][f'search_{kw}'] = posts
                time.sleep(3)
            except Exception as e:
                results['reddit'][f'search_{kw}'] = {'error': str(e)}

        # 4. Generate recommendations
        results['recommendations'] = self._generate_recommendations(results)

        return results

    def _generate_recommendations(self, data):
        """Generate content recommendations from research data"""
        recommendations = []

        # From rising queries
        rising = data.get('google_trends', {}).get('rising_queries', {})
        for kw, queries in rising.items():
            if isinstance(queries, dict) and 'query' in queries:
                for query in list(queries['query'].values())[:3]:
                    recommendations.append({
                        'source': 'Google Trends',
                        'topic': query,
                        'reason': f"Rising search term related to '{kw}'"
                    })

        # From Reddit hot posts
        for sub, posts in data.get('reddit', {}).items():
            if isinstance(posts, list):
                for post in posts[:2]:
                    if post.get('score', 0) > 50:
                        recommendations.append({
                            'source': f'Reddit r/{sub}',
                            'topic': post.get('title', ''),
                            'reason': f"High engagement ({post.get('score')} upvotes)"
                        })

        return recommendations

# Usage Example
if __name__ == "__main__":
    researcher = TrendResearcher()

    results = researcher.research_niche(
        keywords=['kisah nabi', 'cerita horor Indonesia', 'fakta unik'],
        subreddits=['indonesia', 'HorrorStories', 'todayilearned'],
        geo='ID'
    )

    # Save results
    with open('trend_research.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)

    # Print recommendations
    print("\n🎯 CONTENT RECOMMENDATIONS:")
    for rec in results['recommendations']:
        print(f"- [{rec['source']}] {rec['topic']}")
        print(f"  Why: {rec['reason']}")
```

---

## Quick Reference Commands

### Daily Trend Check (5 minutes)

```python
from pytrends.request import TrendReq
import requests
import time

# Quick Google Trends check
pytrends = TrendReq(hl='id-ID', tz=420)
pytrends.build_payload(['your keyword'], timeframe='now 1-d')
print(pytrends.related_queries()['your keyword']['rising'])

time.sleep(5)

# Quick Reddit check
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
url = "https://www.reddit.com/search.json?q=your+keyword&limit=10&t=day"
response = requests.get(url, headers=headers, timeout=10)
data = response.json()
for child in data.get('data', {}).get('children', [])[:5]:
    post = child.get('data', {})
    print(f"[{post.get('score')}] {post.get('title')}")
```

### Weekly Deep Dive

```python
# Use the TrendResearcher class above with:
# - 5 core keywords
# - 5 relevant subreddits
# - 90-day timeframe for velocity analysis

# Then use browser.search / wide-research for:
# - Twitter trends in your niche
# - TikTok viral content
# - YouTube trending videos
# - LinkedIn discussions
```

---

## Integration with Writing Skills

After research, pass findings to your writing skills:

```
1. Run trend research (this skill)
2. Identify top 3-5 opportunities
3. Check each candidate against the ledger (kunci-topik anti-dobel, 90 days)
   and the lane's character bible before writing anything
4. Use premise-workshop + idea-generation to turn a trend into an
   original premise (never copy another creator's script or character)
5. Use last30days-skill + social-media-research + breakout-detector
   for strategy and confirmation across platforms
6. Write the naskah with the lane's writing skills, then QC + preflight
   per AGENT-NASKAH-INTI__2.md (sources A/B, hook 3 detik, TTS-ready,
   caption max 400 karakter, hashtag max 5)
```

Trend → premise mapping per lane (examples, not a fixed list):

| Lane | What to look for in trends |
|------|----------------------------|
| LS Example Lane | Questions about kisah nabi/sahabat and Islamic stories people are searching for — sources stay A/B |
| KH Example Lane | Dakwah/doa/hadith topics being searched — hadith must be sahih/hasan with checkable source |
| SH Example Lane | Horror themes, urban legends, and folklore angles gaining interest in Indonesia |
| FU Example Lane | Facts and "why/how" questions with rising searches — verify with two independent sources |
| TC Example Lane / TK Example Lane | Comedy formats and everyday-absurd angles trending — original premise, family-safe |

---

## Troubleshooting

### pytrends Issues

| Error | Solution |
|-------|----------|
| 429 Too Many Requests | Wait 60 seconds, then increase sleep time |
| Empty results | Check if keyword has search volume |
| Connection error | Check internet, retry in 5 minutes |

### Reddit Issues

| Error | Solution |
|-------|----------|
| 429 Rate Limited | Wait 10 minutes |
| Subreddit not found | Check subreddit name spelling |
| Empty results | Subreddit may be private or quarantined |
| Connection timeout | Increase timeout, check internet |

---

## Best Practices

1. **Always use rate limiting**: Sleep between requests
2. **Research in batches**: Do weekly deep dives, not constant polling
3. **Save results**: Cache research data locally
4. **Cross-reference**: Validate trends across multiple platforms
5. **Act fast**: Viral windows are short (24-72 hours)
6. **Trend is a signal, not a source**: a rising query never proves a
   fact, a hadith's authenticity, or a story's truth — verify per INTI
   before any claim enters a naskah

---

## Platform Coverage Summary

| Platform | Tool | Cost | Risk |
|----------|------|------|------|
| Google Trends | pytrends | Free | Very Low |
| Reddit | requests (public JSON) | Free | Low |
| Twitter/X | browser.search / wide-research | Free | None |
| TikTok | browser.search / wide-research | Free | None |
| YouTube | browser.search / wide-research | Free | None |
| LinkedIn | browser.search / wide-research | Free | None |

---

## Bundled Resources

- `scripts/trend_research.py`: Main CLI tool for complete trend research
  (defaults adapted: `--geo ID`, `--country indonesia`, `hl='id-ID'`,
  `tz=420`)
- `scripts/reddit_scraper.py`: Simple Reddit scraper class (no API keys)
