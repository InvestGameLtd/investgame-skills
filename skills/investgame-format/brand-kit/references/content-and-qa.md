# Content & QA

The judgement rules that travel with every InvestGame data deck. A slide can sit on perfect colours and typography and still fail if the words and numbers are sloppy - these rules keep the *analysis* on-brand, not just the pixels. Each one states the *why*, so you can apply it to a case this file didn't anticipate.

## Contents

- [Titles carry the insight](#titles-carry-the-insight)
- [One source of truth per figure](#one-source-of-truth-per-figure)
- [Layered uniqueness](#layered-uniqueness)
- [Acknowledge data gaps honestly](#acknowledge-data-gaps-honestly)
- [Cover minimalism](#cover-minimalism)
- [Source-line discipline](#source-line-discipline)
- [Typography hierarchy stays consistent](#typography-hierarchy-stays-consistent)
- [Verify load-bearing figures against the source](#verify-load-bearing-figures-against-the-source)
- [Third-party brand caution](#third-party-brand-caution)
- [House prose style](#house-prose-style)
- [Pre-export QA checklist](#pre-export-qa-checklist)

---

## Titles carry the insight

Make the title state the conclusion, not the subject. The reader should learn the finding from the title alone; the body just proves it.

- **Before:** "PC hardware overview"
- **After:** "PC gaming runs on budget laptops, not desktops"

The "before" tells the reader what the slide is *about* and makes them dig for the point. The "after" *is* the point. Under the title, a single conclusion line states the so-what - the one sentence the reader should leave with. Why this matters: a deck is skimmed, not read; if the title is a topic, the insight never lands.

## One source of truth per figure

Every number on a slide should resolve to one defensible value. When public sources disagree, average across them and show the range - never silently pick the one you like. Showing the range is honest and pre-empts the "but Newzoo says X" objection.

Label fiscal vs calendar years (**FY** vs **CY**) and state FX assumptions right next to any converted figure. Mixing FY and CY on one axis without labels is a real and common error: a reader compares a vendor's FY2024 against a market CY2024 and silently draws a wrong conclusion. The same applies to currency - a EUR figure converted to USD needs the rate and date inline, or the chart is unauditable.

## Layered uniqueness

The KPI row, table, bullets, and conclusion should each add something the others don't. None restates another. Why: duplication wastes the one screen you get, and a slide that says the same thing four ways signals thin analysis - there was only one idea, padded out. If the conclusion just re-reads the KPI tile, cut one of them or find a second layer of meaning.

## Acknowledge data gaps honestly

Where the public record is thin, say so. "Insufficient public data" beats an invented number every time. A fabricated figure is a credibility landmine: one reader who knows the real number discredits the whole deck. A stated gap, by contrast, reads as rigour and tells the reader exactly how far the analysis goes.

## Cover minimalism

The cover carries what the template's cover carries: on Dark Navy the kicker and date, the headline, a one-line subhead and the "Prepared for" block; on Warm White the logo and date, the headline and the source-basis note. No version stamps, no "v1.1", no working-draft notes. Why: a clean cover reads as finished and authoritative; version cruft reads as an internal draft that escaped. Keep iteration metadata in the filename, not on the page.

## Source-line discipline

Every data slide carries its sources. The skin decides the mechanism:

- **Warm White skin** - footnotes via `.footnotes` with `<sup class="fn">` reference marks tying each claim to its source.
- **Dark Navy skin** - a single source line at the foot of the slide.

A data slide with no source is unauditable and, in practice, untrusted. The source line is not decoration; it is the difference between an assertion and evidence.

## Typography hierarchy stays consistent

Keep the type scale identical across slides of the same kind - same title size, same KPI numeral size, same body size. Jumping sizes between similar slides is the single most common thing that makes a deck look amateur, because the eye reads inconsistency as a mistake. The role-by-role sizes and weights live in **typography.md** - match them rather than eyeballing per slide.

## Verify load-bearing figures against the source

When a number is load-bearing - a headline KPI, a "largest deal of the quarter", a count the whole argument rests on - check it against the original source (the filing, the provider's report, or the InvestGame database entry) rather than a cached aggregate or a secondary write-up, which drift and misattribute. If the slide's credibility hangs on the figure, confirm it at the source.

## Third-party brand caution

Do not call a named company a partner or customer of InvestGame unless InvestGame has confirmed it; for the user's own relationships, use the user's wording.

## House prose style

InvestGame house editorial rules for written copy. Apply them to InvestGame-branded decks, reports and one-pagers when the user has no house style of their own. The theme is "only produce useful information, cleanly", so drop meta-commentary and keep sentences readable.

- **No source attribution in the prose.** Never write "according to [source]" or "[source] reports" for an ordinary fact. Hyperlink the fact and let the link carry it. Name a source only for a rumour or unconfirmed item, or when who-said-it is itself the story. (This governs prose. The source-line discipline above still applies to chart and table footnotes.) The press digest is the exception: it attributes each claim inline, as its own contract requires.
- **Do not state a missing or undisclosed fact unless it is material.** Cut "no lead was named", "described only as", "terms were not disclosed". Consolidate to the useful info: "raised tens of millions of RMB", not "raised an undisclosed sum, described only as tens of millions of RMB". Standing exception: the house phrase "for an undisclosed sum" on a deal whose price a reader expects (M&A or a priced round). This governs flowing prose only: tables, totals and methodology lines still show n/d and keep every caveat that qualifies a total, ranking, average or count.
- **No semicolons and no em-dashes.** Start a new sentence instead. An en-dash in a pure number or date range ("16-20k", "1-24 May") is fine.
- **Short sentences, logical endings.** One main idea per sentence, then stop. Break long multi-clause sentences into two or three. A run-on reads heavy and technical.
- **Founding year only**, no month: "founded in 2023", not "founded in Apr'23". Product launches and deal dates keep `Mon'YY`.

## Pre-export QA checklist

Run this top to bottom before exporting any deck. It is copy-pasteable - paste it into the working notes and tick each line.

1. Canvas size matches the skin (Dark Navy 1456×820, Warm White 1280×720; PowerPoint 13.33×7.5 in).
2. One primary visual per slide - a KPI row OR a table OR a chart, never several competing.
3. Every title is an insight, not a topic; the conclusion line states the so-what.
4. Source lines / footnotes present on every data slide.
5. FY vs CY labelled, and every converted figure named as converted, with FX rate + date where you converted it yourself.
6. Only on-palette colours - no off-brand hex, no green-for-positive (positive is teal `#00928A`).
7. Correct logo variant for the background - white logotype (`ig-logotype-white.png` / `ig-logo.png`) on dark, navy wordmark (`ig-logo-navy.png`) on light. Never the white-wordmark file on a light page.
8. Every Chart.js chart calls `resize()` when its slide becomes visible (or it paints at 0px).
9. Numbers right-aligned, tabular, with consistent decimal places down a column.
10. Layered uniqueness holds - KPI ≠ table ≠ bullets ≠ conclusion; none restates another.
11. Spellcheck and proofread the full copy.
12. Render to PDF and eyeball every page - what looks fine in HTML can clip or reflow on export.
