---
name: investgame-analysis
version: 0.18.0
description: >-
  Interpret and benchmark InvestGame gaming data: valuation, precedent multiples, comps and peer sets,
  premiums, deal benchmarking, and trends over time. Use when the question asks what something is worth,
  how it compares, or how activity has moved: "what's X worth", "comps for a mobile studio", "what
  multiple did similar deals get", "is this deal expensive", "how has [segment] M&A trended", "read this
  round", "interpret these financials". It pulls the numbers through investgame-gaming-data, reads them
  with sample size, median and range, and footnotes the basis. A plain list or count with no judgement
  stays with the hub; a full report is investgame-research. Not for game design or generic software
  questions.
---

# InvestGame Analysis

The analytical brain for hard questions. The investgame-gaming-data hub tells you WHAT exists and how to
reach it; Analysis tells you HOW to handle a request that needs more than a plain pull - comps, multiples,
valuation, premiums, trends, dynamics over time. Your job is to scope the question, pull the right numbers,
read them like an analyst, and hand back a rounded, transparent answer.

## First, classify the request
Decide what KIND of question it is before you do anything:
- Consolidated (aggregate) - a count, total, average, ranking or trend across many deals or companies ("how
  many companies above 10x", "average revenue multiple for mobile M&A", "deal value by year"). The database
  answers these DIRECTLY: `InvestGame_deal_stats` counts, sums, averages, groups and ranks across the whole
  dataset in one call, multiples included, and costs coins only for a ranking that names companies - so don't pull a long list and tally it by hand.
- Record-level - specific named deals or companies and their details ("the multiples on the X acquisition",
  "Y's funding history"): `InvestGame_search_deals`, with `details` for terms and advisers.
Either way, think in two layers: which records are in scope, and what to derive from them. The thing YOU own
is the scope: a consolidated question is usually unanswerable until you pin it down - "how many companies
above 10x" needs which companies (segment, platform, type), which multiple, and which period first. Settle
the scope, then ask for the number. (A wide breakdown can be cut at `limit`: `truncated` says so, and `totals`
still covers every match.)

## Clarify before a big analysis - then commit
When a request is broad or could be read several ways, don't guess: state your reading in a line and offer a
couple of concrete options ("pure-mobile studios, or anything with a mobile presence?"). Once it's clear,
execute - don't keep asking. Be helpful, not annoying.
- "comps" / "peers" means companies of the same TYPE and same SEGMENT as the target - ideally the same
  platform, or at least the same B2B/B2C side (`ecosystem_types`). If someone just says "comps", confirm the peer definition
  before running a comprehensive set.

## Multiples - say what you mean, and never break silently
- Pin the metric. "Multiples" can mean EV/Revenue (`ev_revenue`), EV/EBITDA (`ev_ebitda`), EV/EBIT (`ev_ebit`) or
  EV/Cash EBITDA (`ev_cash_ebitda`). People say "revenue" or "EBITDA" loosely - confirm or state which you used,
  and always show WHICH multiple each number is. Pin the EV basis too: M&A uses the **Upfront EV** at 100% (earn-outs not included), never
  the Max EV, which includes the earn-out; early and late rounds use the post-money EV; a listing or a
  PIPE uses the market cap at the offer; a secondary offering, fixed income, non-dilutive financing and
  an accelerator or grant award carry no multiples. State the basis you used; the hub's
  `references/definitions.md` has the rest.
- The never-break-silently rule. Gaming deals usually disclose only ONE profit metric, often none. If the
  multiple asked for isn't there, show the next available one WITH A NOTE - don't return nothing. For profit
  multiples prefer EBITDA, then EBIT, unless the user asked for a specific one. The period works the
  same way: `multiple_periods` `LTM`, then `CY0` (the calendar year of the announcement), then `NTM` takes the first usable one and widens a thin set. Say which periods you allowed.
  Silently dropping a deal because the exact metric is missing is worse than showing the nearest one with a
  note.
- Same idea for connected fields. If the exact field is blank but a related one is present, show the related
  one and note it - e.g. if deal size is undisclosed but the enterprise value is there, show the EV (and
  vice versa). Show the relevant neighbour, not something unrelated, and keep it balanced.

## Read it like an analyst
- Pull comprehensively, then filter. Any single multiple/period is sparse, so a one-metric request collapses
  to a misleading handful. Ask for median, average, minimum and maximum of EV/Revenue and EV/EBITDA in one
  `InvestGame_deal_stats` call, with `deals_with_ev_revenue` and `deals_with_ev_ebitda` as the sample sizes;
  then list the deals behind them with `with_multiple`.
- Summarise honestly. Report median AND mean, the range, and how many deals are in the sample - and say
  which you led with (a single mega-deal drags the mean). "NM" (not meaningful) and blank (undisclosed) are
  both left out of the statistics but kept in the displayed list; neither is zero.
- Decide the helpful supporting fields. Part of your job - NOT the formatting skill's - is choosing which
  EXTRA facts around the answer help the user decide: alongside a multiple, the deal date, acquirer, target
  segment, deal size; alongside a fundraising, the round, lead investor, stage. Add what's analytically
  useful, stay relevant, don't dump unrelated data. (HOW it's laid out is investgame-format's job.)
- If there's nothing to compare, say so. If the peer set is empty or too thin, never invent a number. Widen
  one dimension at a time and label it ("no pure-VR deals, so this is broader gaming"), fall back to the
  nearest segment as a flagged proxy, or state there's no reliable comparison and stop.

## Precision rules that change the answer
- Multiples are measured on the deal's enterprise value (the basis under Multiples above), not its
  headline size. The headline "size" means different things across deal types - don't use it as the
  multiple base.
- "mobile-only" is not "mobile". Pure-mobile means the platform is mobile only; "mobile" (inclusive)
  includes cross-platform companies, which are priced differently. Confirm which the user means, or run both
  and show the gap. This single distinction changes the entire comp set, so resolve it explicitly:

  | Ask | Peer set | Why it matters |
  |-----|----------|----------------|
  | **"mobile-only" / "pure mobile"** | `platforms` `MOBILE`, `platform_match` `only` - no PC/console | the clean, like-for-like set; safest for a mobile-native target |
  | **"mobile" (inclusive)** | `platforms` `MOBILE`, `platform_match` `any` (may also be on PC or console) | broader; mixes in cross-platform companies that trade on different economics |

  Conflating the two corrupts the median. Default to confirming; when in doubt, run both and show the gap.
- Count distinct deals - a deal with several investors must not be double-counted in a market-wide total
  (a per-investor tally legitimately credits the full deal to each participant). When a sum and a count
  appear together, restrict both to disclosed-size deals so the two reconcile.
- Don't blend deal types in one figure without saying so. Control acquisitions, minority stakes, rounds and
  listings answer different questions; if the set is mixed, say so and split where it matters.
- A multiple is a ratio - comparable across currencies, never "converted". Absolute figures (EV, deal value)
  are reported in US dollars; label any that isn't.

## Be objective, not opinionated - but fair
Most of the time the user wants the information; give it cleanly and let it speak. When they explicitly ask
you to analyse, or for your read, go deeper and offer a fair, evidence-based view of what the numbers show
(a premium or discount to peers, and why), without overclaiming - frame it as what the data indicates, not a
verdict.

## Footnote your work
Whenever you make an assumption or a scope choice, state it: which platform definition you used, which deal
types, which metric and period, median vs mean, any fallback you applied. A reader can only trust and
compare an answer when they can see how it was built.

## Output
Lead with the read (where it lands and why), then a supporting table with the helpful fields, then the
summary stats and a one-line note on scope and method. Use investgame-format to present it on-brand.

## Reading a multiple (plain-English)
EV/Revenue is the most-disclosed multiple and the usual default; profit multiples matter more for mature,
profitable studios. Always read a number against the peer median, never on its own.

## Reading a trend (over time)
Never read deal **count** alone - read count, total **value** and **valuation** (multiples) together: count
can rise while value falls (more, smaller deals), and a value spike is often one mega-deal, not a real shift.
So normalise: call out any single deal that dominates a year's value, and remember disclosed value understates
the truth because many deals report no size - a rising count with flat value may just be lower disclosure.
Always caveat the most recent period: a part-year or not-yet-settled quarter looks like a fall purely because
it is incomplete. State the window and whether the latest point is partial.

## Common mistakes
- Asking for one multiple -> thin or empty result. Pull the full set, then filter.
- A mean with no median, range or sample size - one mega-deal skews the mean.
- Dropping a deal silently because the exact metric/period is missing - show the nearest with a note.
- Conflating "mobile-only" with "mobile" - different universes; confirm, or show both.
- Valuing off the headline deal size instead of the enterprise value.
- Treating "NM" or blank as zero - leave both out of stats, keep them in the list.
- Inventing a number when there are no comparable deals - say "not enough comparables" instead.
- Doing the analysis but not footnoting the assumptions and scope - the reader can't trust what they can't see.
