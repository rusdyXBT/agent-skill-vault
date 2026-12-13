# Verification guide

Read this during steps 3–7: how to verify each claim type, how to find originals, which context checks catch the most errors, and what each verdict looks like in practice. Examples are invented; publishers named as "<publisher>" are placeholders.

## By claim type

| Claim type | Verify against | Typical failure |
|---|---|---|
| Statistic from a survey | The survey report: question wording, sample, region, year, method | The figure answers a different question, or covers a narrower group |
| Market size or forecast | The analyst's own release or report summary | A forecast quoted as a current fact; the year or currency dropped |
| Platform behaviour ("Google ignores…", "LinkedIn limits…") | The platform's documentation, help centre or official blog | A rumour or a test result stated as policy; an old policy |
| Product capability (your own) | Current docs, pricing page, release notes, approved proof | A roadmap item or beta described as available; a sibling product's feature |
| Competitor fact | The competitor's own current pages; archive copy for past states | Old pricing, a renamed plan, a feature they removed |
| Customer result | The published case study, or the customer's written approval | A number from a sales call never cleared for publication |
| Quote | Transcript, recording, the person's own post or book | Paraphrase presented as a quote; real words with the context reversed |
| Person and title | The person's or employer's own page | An old job title |
| Date, version, launch | Changelog, press release, filing | Announcement date confused with availability date |
| Superlative ("first", "only", "#1", "leading") | A source that makes the same comparison, with its scope | No source at all; a ranking from a paid list |
| Definition or technical fact | Standards body, official documentation, a recognised textbook | A simplified definition that's wrong at the edges |
| Legal or regulatory statement | The regulator's or statute's own text | Wrong jurisdiction; superseded rule. Always flag for legal review |
| Causal claim ("X increases Y") | The study's design | A correlation reported as cause |

## Finding the original

1. Search the exact figure in quotes with a topic word: `"67%" "B2B buyers" survey`.
2. Add likely publishers or report names; many surveys have a named annual report.
3. On the secondary page, look for the footnote, the "source" line under a chart, or the first link near the figure.
4. On the original, read the methodology section before the headline. Note sample size, who was asked, when, and the exact question.
5. If the original is a PDF behind a form, the publisher's press release often states the headline figures and is an acceptable original for those figures.
6. If the page has changed since the draft cited it, an archived copy (the Internet Archive) shows what it said then. Cite the current version if the figure still holds; otherwise mark outdated.
7. When the trail ends at a page with no source, stop. The claim is "not supported" until someone produces the original.

## Context checks

Compare the draft's sentence with the source's passage on each point:

- **Number**: exact, rounded, or different? Rounding toward the draft's argument is a reword.
- **Unit and base**: percent versus percentage points; monthly versus annual; per user versus per account.
- **Year**: the survey year, not the article year.
- **Place**: global, one country, one region.
- **Population**: all buyers or enterprise IT leaders; all sites or the top 1,000.
- **Definition**: what counted as "uses AI", "converted", "active".
- **Modifiers**: "up to", "as many as", "in some cases", "among respondents who…". Dropping one is a reword.
- **Cause**: did the study show cause, or only that two things move together?
- **Sample size**: a headline figure from 40 respondents should say so, or not carry a big claim.

## Recomputing

- Percentage change = (new − old) ÷ old. "Grew from 20% to 30%" is a 10-point rise or a 50% increase, not "30% growth".
- "3x more" is ambiguous (300% of, or 300% more than). Use the source's own wording or the raw numbers.
- Averages: check whether the source reports a mean or a median.
- Totals across sources: never add figures from different studies.

## Verdicts in practice

**Supported**

> Draft: "<publisher>'s <year> survey of 1,200 US marketers found 41% had cut paid social budgets."
> Source passage: "41% of respondents reported reducing paid social spend" (n = 1,200, US, fielded <month year>).
> Verdict: supported.

**Reword**

> Draft: "Half of buyers now start their research with an AI assistant."
> Source: 47% of surveyed software buyers at companies with 500+ employees, in the UK and US.
> Fix: "In <publisher>'s survey of software buyers at larger UK and US companies, 47% said they start research with an AI assistant."

**Outdated**

> Draft: "<Competitor>'s starter plan costs $49 a month."
> Source: the pricing page shows $59 as of the check date; an archived copy shows $49 a year earlier.
> Fix: "<Competitor>'s starter plan costs $59 a month (as of <date>)", or remove the price.

**Not supported**

> Draft: "According to <analyst firm>, 73.2% of companies will adopt AI agents by <year>."
> Search: no report from that firm contains the figure; it appears on four blogs with no source.
> Fix: cut, or replace with a figure from a report you can open, stated in that report's terms.

**Contradicted**

> Draft: "Google confirmed that llms.txt files improve rankings."
> Source: Google's documentation says no special files are needed for its AI features.
> Fix: cut the claim; if the topic matters, state what the documentation says, with the link.

**Needs confirmation**

> Draft: "Customers cut reporting time by 10 hours a week."
> Source: none public. Owner: the customer marketing lead. Question: which study or customer, and is it cleared for publication?

## Fixes that are not allowed

- Finding a different figure that happens to fit the sentence, from a weaker source.
- Keeping the number and changing the attribution to a source that doesn't contain it.
- Softening a contradicted claim into a hedge ("some say llms.txt may help rankings").
- Citing an AI assistant's answer as the source.

## Report hygiene

- One row per claim, even when several share a source.
- Write the passage in the source's words, 25 words at most, inside quotation marks.
- Record the date you checked each page.
- Keep the old and new values when a fix changes a number or source.
