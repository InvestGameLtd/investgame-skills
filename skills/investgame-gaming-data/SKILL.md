---
name: investgame-gaming-data
version: 0.18.0
description: >-
  InvestGame's gaming deal database and taxonomy, and the hub every other InvestGame skill calls for
  data. Use whenever a question pairs gaming with deals, money, investors, companies, games or
  classification: listing, counting or ranking M&A, fundraises, IPOs, investors, acquirers or funds;
  precedent deals with their multiples; which studios are in a country, genre or platform and whose
  team grew; one games company's headcount, key people, owners or deal history; who made a video game; what tops the App
  Store charts or where a mobile game ranks;
  or which sector, platform, genre or segment a company belongs to. Answers come from InvestGame's own
  database, not public filings or the web. Load this skill before the first InvestGame tool call, even
  when the tools are already listed. To judge or benchmark the numbers use investgame-analysis; for a
  listed company's reports, results and share price, investgame-public-markets; for the press,
  investgame-press. Not for game design or generic software questions.
---

# InvestGame Gaming Data

InvestGame is the gaming-native database of M&A, financings, valuations, companies, investors and funds.
Its tools take typed filters and compute every figure in code: the same call gives the same number.
**You translate the question into filters.** This skill gives you the vocabulary, the order of the calls
and the way to report a figure.

## 1 · Which tool

| The question is about | Tool |
|---|---|
| A company, investor or fund manager named by the user | `InvestGame_find` first: all names in one call, then pass the ids on |
| How many, how much, average or median multiple, by year or genre, top buyers or investors | `InvestGame_deal_stats` |
| Which deals, the largest, the latest, precedents, one deal by its id | `InvestGame_search_deals` |
| How many companies, by country, genre, platform; total headcount | `InvestGame_company_stats` |
| Which companies, the largest teams, whose headcount grew, several companies by id | `InvestGame_search_companies` |
| Everything on ONE company's page: headcount history, followers, key people, filed periods, ownership tree, portfolio and exits, games and store accounts | `InvestGame_company_query` |
| A video game: who made it, or the games of a company, genre or platform | `InvestGame_search_games` |
| App Store and Google Play: a country's top grossing or top free chart, a mobile game's ranks, its rank history and ratings, a company's games on a chart | `InvestGame_search_apps` |
| Funds that investment firms raised | `InvestGame_search_funds` |
| Reported results, reports and presentations of listed companies | `InvestGame_company_results`, read with `investgame-public-markets` |
| Closing share prices for a chart, market cap at the last close | `InvestGame_share_prices`, read with `investgame-public-markets` |
| InvestGame's own reports and digests, and finished sample profiles to build from | `InvestGame_search_reports` |
| What the gaming press wrote, news, a digest | `InvestGame_search_press`, read with `investgame-press` |
| What is new at some companies, or since a date | `InvestGame_company_changes` |

A list and its statistics take the same `filters`, so they always agree. Worked calls for the common
questions: `references/ten-shots.md`.

## 2 · From question to call

1. **Find the names.** Send every company name to `InvestGame_find` in one call. One clear match: use its
   id. Two that could be meant: ask, showing country and other names. No match: try once more without the
   legal suffix or with the full name, then say it was not found in InvestGame. A game title goes to
   `InvestGame_search_games` instead.
2. **Fix what changes the number:** period and date basis, deal types, platform reading, the company's role,
   geography. Use the user's own words. Where they leave one open, take the default in section 4 and say so;
   ask first only when the readings lead to clearly different answers and nothing hints at one.
3. **Count before you list.** Statistics cover every match and are free, except a ranking that names companies. List only the rows you will show.
4. **Read the reply before you answer** (section 5), then add a call for what is missing. Several calls for
   one answer are normal: the total, the ranking and the five deals behind it.
5. **A topic with no filter** ("kids games", "music"): `keywords`, with singular, plural and synonyms. A word
   can appear in passing, so read the rows and call the count approximate.
6. **A named company is that company alone.** Count and rank the deals recorded under its own name, lead with that
   figure, and say in one line that its subsidiaries' deals are not in it. Add subsidiaries only when the user asks
   for the group ("including subsidiaries", "the whole group"): take the ids from the ownership tree of
   `InvestGame_company_query` and pass them together. If the company has no such deals of its own, or none that
   disclose the figure, lead with the subsidiaries that have it, each named beside its figure.

## 3 · The vocabulary

Use only these values. If a concept is outside them, say InvestGame does not track it that way.
Every value is explained in `references/taxonomy.md` (companies) and `references/deal-taxonomy.md` (deals).

- **`sectors`:** `GAMING_CONTENT` (makes or publishes games) · `GAMING_ECOSYSTEM` (serves the games industry) ·
  `CONSUMER_APPS` (gamified apps) · `OTHER` (tracked but not gaming: betting operators, AI companies with no
  gaming connection). A company whose only sector is `OTHER` is left out unless `include_non_gaming` is true or
  the call names the company. **"Gaming" in a question means every sector but
  `OTHER`, `CONSUMER_APPS` included:** send no `sectors`, lead with that figure, and say when consumer apps are in
  it, naming the largest when they carry much of a total. A figure for games companies alone comes second, unless
  the user asked for that.
- **A question that does not say gaming gets both figures**, in one sentence or side by side in the table: the
  gaming one first, then the full one from the fields ending in `with_non_gaming`. "18 gaming deals, $268.5M;
  with 5 more outside gaming, 23 deals and $474.5M." For a named company the full figure leads and the
  `gaming_only` one stands beside it. No such fields in the reply: the two are the same, so give one.
- **`platforms`:** `MOBILE` · `PC_CONSOLE` · `BROWSER` · `VR_AR`. "Mobile" with `platform_match` `any` includes
  companies that are also on PC; `only` means mobile-only. The two sets differ a lot: say which one you used.
- **`genres`:** `PUZZLE` · `ARCADE` (hypercasual) · `SPORTS_RACING` · `TABLETOP` (digital card and board games) ·
  `SHOOTER` · `STRATEGY_MOBA` · `ACTION_RPG` · `SIMULATION_SANDBOX` · `CASINO` (casino games, not operators) ·
  `OTHER`.
- **`content_types`:** `DEVELOPER_1P_PUBLISHER` · `PUBLISHER_3P` · `OUTSOURCING_WFH`.
- **`ecosystem_segments`:** `CREATION_DEVELOPMENT` (helps build the game) · `INFRASTRUCTURE_SERVICES` (helps run
  it) · `ADTECH` · `ESPORTS` · `STREAMING_ENTERTAINMENT` · `HARDWARE` · `DISTRIBUTION_SOCIAL_PLATFORMS` ·
  `TOYS_BOARD_MERCH` · `MARKETING_BUSINESS_SERVICES` · `OTHER`. "Mobile" is a platform; "esports" is a segment.
- **`ecosystem_types`:** `B2B` (sells to companies) · `B2C` (sells to players). Ecosystem companies only: a studio
  carries neither, so never call the rest of the market "B2C". One that serves both counts as each.
- **`consumer_app_segments`:** `EDTECH` · `FITNESS_WELLNESS` · `ENTERTAINMENT_SOCIAL` · `FINTECH` · `OTHER`. Company
  tools only.
- **`monetization_types`:** `IAP` · `IAA` · `GAAS` · `UPFRONT_SALE` · `DLC` · `SUBSCRIPTION`.
- **`features`:** `AI_OR_ML` · `BLOCKCHAIN_OR_WEB3` · `UGC_MODDING` · `CASH_OR_SKILL_BASED_OR_RMG` ·
  `SHORT_DRAMA` · `UA_FINANCING`.
- **Company types** (`types`, `lead_types`, `investor_types`): `STRATEGIC_OR_CVC` (any operating company, studios
  and publishers included; label "Strategic") · `VENTURE_CAPITAL_AND_ACC` · `PRIVATE_EQUITY_AND_INST` ·
  `ANGELS_INDIVIDUALS` · `SERVICE_PROVIDERS` · `ASSET` (a game or IP) · `OTHER`.
- **`buyer_type`** (acquisitions only): `STRATEGIC_CORPORATE` · `FINANCIAL_SPONSOR` (private equity and venture
  firms) · `MANAGEMENT_MBO`. A row may also say CONSORTIUM or UNKNOWN, which no filter takes.
- **`investor_specialization`:** `GAMING` · `GENERALIST`, the focus of a venture or private equity firm.
- **Deal categories:** `MA` · `EARLY_STAGE_INVESTMENT` · `LATE_STAGE_INVESTMENT` · `PUBLIC_OFFERING` ·
  `NON_DILUTIVE_FINANCING`: 23 visible types across 5 visible categories.
- **Regions:** `North America` · `Europe` · `Asia-Pacific` · `MENA` (the Middle East, Turkey and Israel included,
  and all of Africa) · `LATAM` · `Other`. **"Asian" means `Asia-Pacific`:** lead with it, and give the Middle East
  beside it as its own figure. For any other cut ("the Nordics", "the Gulf") send the countries.

Show labels, never codes: `MA_CONTROL` is "M&A control", `SEED` "Pre-Seed/Seed", `LISTING` "Listing
(IPO/SPAC)". The label of every type is in `references/deal-taxonomy.md`.

## 4 · What the words mean

| The user says | The call |
|---|---|
| "M&A", "acquisitions" | `categories` `MA`. "Acquired outright": `types` `MA_CONTROL` |
| "all deal types", also with a list of some in brackets | no `categories`: non-dilutive financing counts too. Say so |
| acquisition multiples, "a comp set" | `types` `MA_CONTROL` first. Minority stakes come second and apart: they are priced differently |
| "studios" | no `content_types`: every company with that platform or genre, not only developers |
| "funding", "VC rounds" | `categories` `EARLY_STAGE_INVESTMENT`, `LATE_STAGE_INVESTMENT` |
| "round type", "by round" | `types` or `group_by` `type`: Seed, Series A and so on. The instrument (shares, SAFE, venture debt) is known for few rounds: read `round_type` with `details`, never count by it |
| "strategic against financial buyers" | `buyer_type`, or `group_by` `buyer_type` with `categories` `MA` |
| "private equity buyers" | `categories` `MA` with `lead_types` `PRIVATE_EQUITY_AND_INST`: a financial sponsor can be a venture firm too |
| "gaming funds", "generalist investors" | `investor_specialization`. A deal can have both kinds, so the two counts overlap |
| "raised", "how much did X raise" | `scope` `money_raised`, and `role` `target` for a named company |
| "IPO", "went public" | `types` `LISTING`, not the whole `PUBLIC_OFFERING` category. Answer with "listings", never "IPOs": the type also holds SPAC mergers, direct listings and listings on a further exchange |
| "money for games", "project financing" | `types` `PUBLISHING_FINANCING` and `DEVELOPMENT_FINANCING`: name both |
| "invested in" · "led" · "bought" · "sold" | `role` `investor` · `lead_investor` · `lead_investor` with `MA` · `seller` |
| "most active investors" · "top buyers" | `group_by` `investor` · `group_by` `lead` with `categories` `MA` |
| "exits", "first-time exits", "carve-outs" | `exit_paths` |
| "announced in 2025" · "closed in 2025" | `period.basis` `announced` · `closed` |
| a period with neither word | the default basis `effective`: the closed date, else the announcement date, as on the website |
| "recent", "latest" | the last 18 months; say so |
| no time word at all | no `period`: the whole database |
| "average multiple" | `ev_revenue_median` beside `ev_revenue_average`, with the number of deals that have one |
| "year over year", "vs last year" | `compare_period`, with periods of equal length |
| a listed company's growth | `InvestGame_company_results` with `details`: lead with the rate the company reports in `summary`, then `revenue_growth_percent`, which compares with the figure first reported |

InvestGame has no count of IPOs alone. Asked for one, give the number of listings and what it covers. To say which
were IPOs, read `terms` and `description` with `details`, name the deals you leave out and why, and say when a
record does not tell. A company that only filed to list has not listed.

A multiple divides one valuation per category: Upfront EV at 100% for M&A, post-money EV for a round, the market cap
at the offer for a listing or a PIPE. The full definitions (deal size, multiples, headcount): `references/definitions.md`.

## 5 · Reading a reply

- **`scope`** is what was really applied, defaults included, and **`notes`** say what that left out. They
  decide what the figure means: carry them into the answer.
- **`multiples_by_period`** says which figures a multiple rests on, `LTM`, `CY0` or `NTM`, and `NM` where it means
  nothing. Name the period beside every multiple.
- **`total_count` and `truncated`:** the rows are a page. Never add up a page: take the figure from the
  statistics tool or from `totals`.
- **`groups_overlap` true:** one deal or company sits in several rows, so the rows add up to more than `totals`.
- **null** is unknown or undisclosed, shown as "n/d", never zero. A total or average covers the disclosed
  deals only: give `with_size` beside `matched` from `coverage`, or `deals_with_size`. The reply adds them by
  itself: they are not values of `measures`.
- **No rows** means nothing in InvestGame matches that scope. Say which scope, and offer to widen one filter.
- **`label` "Rumour"** goes beside the deal: it was reported and never announced. Rumours count unless
  `rumours` is `exclude`.
- **An error** names the value or filter that is wrong and the closest right one. Correct the call.
- **Exhausted balance:** stop, report what is done and what is not, and the reset date from the message.
  Never try the same through another tool. Before a large list, tell the user it uses coins.
- **Rate limited:** wait the time it names, then go on where you stopped.

## 6 · The answer

1. **Lead with the answer**, then one table or ranking that supports it.
2. **Default columns.** Deals: target, country, type, size, date, lead investor, and EV with multiple for M&A.
   Investors: name, number of deals, total disclosed. Companies: name, country, what they do, headcount.
   Trend: period, count, total.
3. **End with one method line:** period and date basis, geography, what is counted and left out, how many deals
   disclose a size. Then "Source: InvestGame, retrieved <today's date>".
4. **Link every deal, company, game and article** through the `url` in its row. Never build a link from a name.
5. **In a file or a report, source every deal:** ask with `details` and cite its `source_urls` beside the `url`. A
   deal's `presentation_url` and a report's `read_html`, `read_pdf` and `read_data` stop working within hours: read or
   save them, and link the `url`.
6. **Money in USD millions,** numbers right-aligned, gaps shown as "n/d". Never invent a figure.
7. A credit for a round: each investor is credited with the whole round, so per-investor totals overlap. Say so.

A file, chart or branded page belongs to `investgame-format`.

## 7 · What InvestGame does not hold

Say it plainly, offer the closest thing it does hold, and never fill the gap from memory:

- live prices, a listed company's enterprise value today, index levels, EPS, analyst estimates, dividends, exchange
  rates;
- sales, downloads, revenue or player numbers of a game;
- who moved from one company to another (a company's key people are on its own page);
- a league table of advisers (a deal's advisers come with `details`).

These ARE in scope, do not decline them: non-dilutive financing, exit paths, any country, an investor's focus
(the top groups of its own deals: indicative, not its mandate), a headcount or headcount-growth ranking across
companies, one company's headcount history. What each part holds: `references/coverage.md`.

## 8 · References and companion skills

| Load | When |
|---|---|
| `references/taxonomy.md` | A company value or a boundary: is X gaming, which segment |
| `references/deal-taxonomy.md` | A deal type, exit path, participant or what "size" means for a type |
| `references/definitions.md` | Any total, multiple, date or headcount figure |
| `references/coverage.md` | "Do you have…", or an empty reply |
| `references/ten-shots.md` | A ready call for a common question |
| `references/research-playbook.md` | Work that also needs the web |

| The user wants | Skill |
|---|---|
| A valuation, comps, benchmarking or a trend read | `investgame-analysis` |
| A listed company's reports, reported figures, share price or market cap | `investgame-public-markets` |
| The gaming press, a press brief or the "Gaming Pulse" digest | `investgame-press` |
| A report, deep dive, profile, meeting prep or call notes | `investgame-research` |
| A table, chart, deck or file in good shape | `investgame-format` |
