# InvestGame taxonomy - the company vocabulary

The closed vocabulary behind every InvestGame company record: each field, its allowed values and what
each value means. The filters of the deal and company tools take exactly these values. Reformulate a question into these terms and **never invent a category**. If a
concept is outside this vocabulary, say "InvestGame doesn't track that" rather than fabricating a field.

## Contents
1. What counts as gaming · 2. What counts as a deal · 3. Company type · 4. Sector and its fields
5. Monetization · 6. Game genre · 7. Ecosystem segment · 8. Consumer Apps · 9. Place, games, funds, press,
results and changes · 10. When to ask the user

---

## 1 · What counts as gaming

**Inside the gaming sectors:** game developers and publishers on any platform, makers of digital
casino games included (genre `CASINO`); companies that serve the games industry (tools,
infrastructure, adtech, esports, streaming, hardware, distribution, marketing and business
services); makers, publishers and licensors of toys, tabletop games, collectible figures and
game or character merchandise; embeddable gamification software (a business embeds it in its own
product and the software itself is game mechanics or mini-games: Ecosystem, B2B); and consumer apps built on
visible game mechanics (§8).

**Tracked, but outside the gaming sectors** (sector `OTHER`, "Other (non-covered sector)"):
real-money gambling and betting operators and the platforms they run on, digital and sports collectibles with no game or character IP, AI companies with no
evidenced gaming connection, and other adjacent companies InvestGame follows. They carry no gaming
fields and are EXCLUDED from gaming sector totals. Their deals stay visible, so they are answerable
when the user asks about them specifically; they never inflate a gaming number. A game with
real-money or skill-based mechanics where players compete against each other is Gaming Content
(feature `CASH_OR_SKILL_BASED_OR_RMG`); an operator that takes bets is sector `OTHER`.

An AI company counts as gaming only on evidence: gaming customers, gaming use, or a gaming-specific
product, not gaming as one use case among several markets or one mention of games in a press
release.

## 2 · What counts as a deal

Tracked once completed or announced: equity rounds (early and late), M&A (control and minority,
carve-outs included), public offerings (listings, PIPEs, secondary offerings, fixed income) and
**non-dilutive financing**. A deal reported only as in talks is a rumour
and carries the label Rumour. A VC or PE fund raise is a fund record, not a deal.
Not tracked: buybacks, partnerships and sponsorships with no capital committed, restructurings with
no new capital, internal reorganisations.
*(Types and categories → `deal-taxonomy.md`; the counting buckets → `definitions.md`.)*

## 3 · Company type (`types`, exactly one per company)

| Type | Who |
|------|-----|
| `STRATEGIC_OR_CVC` (label "Strategic") | Any operating company, gaming or not, and a corporate venture arm (through its parent) |
| `VENTURE_CAPITAL_AND_ACC` | Venture capital firms and accelerators |
| `PRIVATE_EQUITY_AND_INST` | Firms investing a balance sheet or a fund: private equity, asset managers, sovereign and pension funds, insurers, family offices, private lenders |
| `SERVICE_PROVIDERS` | Firms that only advise or lend on deals: banks, M&A advisors, brokers, law firms; a consultancy only when advice on transactions is its main business (a consultancy on a games company's business is `STRATEGIC_OR_CVC`, segment `MARKETING_BUSINESS_SERVICES`) |
| `ANGELS_INDIVIDUALS` | Individuals investing personally |
| `ASSET` | A game title, a franchise or an IP, held under a parent company |
| `OTHER` | Government bodies, non-profits, associations. Visible: do not exclude it from company queries. Not the sector `OTHER` (§4) |

**Advisor is a role, not a type.** A company is an advisor when it advised on at least one deal: read
the role from the deals' advisor fields. A firm that also invests carries an investor type, so a
filter on `SERVICE_PROVIDERS` alone misses it. For its advised deals use `role` `advisor`.

**What each type carries:**
- `STRATEGIC_OR_CVC` → sector and the sector's fields (§4).
- `VENTURE_CAPITAL_AND_ACC` and `PRIVATE_EQUITY_AND_INST` → the firm's focus (`investor_specialization`:
  `GAMING`, or `GENERALIST` for one that invests across industries) and the funds it raised
  (`InvestGame_search_funds`). No sector fields.
- `ASSET` → its parent company and the sector fields.
- `SERVICE_PROVIDERS` and `ANGELS_INDIVIDUALS` → identity only.

**Buyer type** (`buyer_type`, acquisitions only) sums up who bought:
- `STRATEGIC_CORPORATE` ("Strategic Corporate"): every buyer is a strategic company.
- `FINANCIAL_SPONSOR` ("Financial Sponsor"): every buyer is a private equity or venture firm.
- `MANAGEMENT_MBO` ("Management / MBO"): one individual took control.

A row can also say CONSORTIUM (buyers of different types together) or UNKNOWN (no buyer named, or one of
another type). Neither is a filter value. Grouped by `buyer_type`, deals that are not acquisitions are "Not M&A".

## 4 · Sector (`sectors`, a company can carry several) and its fields

`GAMING_CONTENT` · `GAMING_ECOSYSTEM` · `CONSUMER_APPS` · `OTHER`. The first sector listed is the
company's predominant business.

- **GAMING_CONTENT** (develops or publishes games) → `content_types` (`DEVELOPER_1P_PUBLISHER`: makes
  its games, publishing them itself or not / `PUBLISHER_3P`: publishes other studios' games /
  `OUTSOURCING_WFH`), `platforms`, `monetization_types`, `genres`.
  A studio doing game work for other studios (co-development, QA, localisation, art) is
  `OUTSOURCING_WFH`.
- **GAMING_ECOSYSTEM** (serves the games industry, makes physical play products or is embeddable gamification software; a company that also makes digital games carries `GAMING_CONTENT` beside it) → `ecosystem_segments` and `ecosystem_types` (§7).
- **CONSUMER_APPS** → `consumer_app_segments` (§8).
- **OTHER** → stands alone (never combined with another sector), carries no gaming fields and is
  excluded from gaming totals. It is distinct from the `OTHER` value inside `ecosystem_segments`,
  `consumer_app_segments` or `genres`, which sits inside a covered sector.

**Platform (`platforms`):** `MOBILE` · `PC_CONSOLE` · `BROWSER` · `VR_AR`.

**Features** (`features`, tags on any sector): `AI_OR_ML` (label "AI": the company itself creates AI,
either an AI-native product or its own named and released model, engine or AI line; a company
that merely uses AI does not carry it, and classical machine learning such as bid optimisation or
recommendations does not count; the tag has a start day and a deal reads it on its announcement
date) · `BLOCKCHAIN_OR_WEB3` · `UGC_MODDING` (the product is built on
user content or modding) · `CASH_OR_SKILL_BASED_OR_RMG` (real-money or skill-based mechanics
inside a game) · `UA_FINANCING` (a tag on some investors; it is not the list of
UA financing providers: for who provides UA financing, read the investors of the `UA_FINANCING`
deals) · `SHORT_DRAMA` (Consumer
Apps only: fiction taken in instalments or played out with the user as the core business, in any
medium: short drama, audio series, interactive stories, serial prose, AI character chat; not games
and not comics alone).
*(Use `BLOCKCHAIN_OR_WEB3` to include or exclude crypto gaming: 2021-22 data is Web3-heavy.)*

## 5 · Monetization (`monetization_types`, GAMING_CONTENT)

`IAP` (in-app purchases) · `IAA` (ad-supported) · `GAAS` (live service) · `UPFRONT_SALE` (premium,
buy-to-play) · `DLC` (paid expansions) · `SUBSCRIPTION`. The predominant model is listed first; a
second model means a real second revenue line.

Which model applies on which platform: `IAP` and `IAA` on `MOBILE` or `BROWSER`; `GAAS` and `DLC` on
`PC_CONSOLE`, `VR_AR` or `BROWSER`; `SUBSCRIPTION` and `UPFRONT_SALE` on any platform. So a mobile
live-service game is `IAP`, not `GAAS`: to find mobile live-ops studios, filter on `MOBILE` and `IAP`.

## 6 · Game genre (`genres` of a company, one closed set)

`PUZZLE` (match-3, block/tile, word, hidden-object, physics) · `ARCADE` (hyper-casual, endless runner,
tap/reflex) · `SPORTS_RACING` (football, basketball, cricket, golf, tennis, racing/driving) ·
`TABLETOP` (digital card and board games, CCG, chess, solitaire) · `SHOOTER` (FPS, TPS, battle
royale, tactical/hero) · `STRATEGY_MOBA` (4X, RTS, base building, MOBA, auto-battlers, tower
defense) · `ACTION_RPG` (real-time combat RPG, gacha RPG, dungeon crawlers, hack-and-slash) ·
`SIMULATION_SANDBOX` (life/farm/city sims, management, sandbox, idle, tycoon) · `CASINO` (slots,
poker, roulette, bingo, social casino) · `OTHER` (nothing above fits).

## 7 · Gaming Ecosystem segment (`ecosystem_segments`)

| Segment | What it holds |
|---------|---------------|
| `CREATION_DEVELOPMENT` | helps **build** the game: engines, SDKs, dev tools, middleware, rendering, build pipelines |
| `INFRASTRUCTURE_SERVICES` | helps **run and scale** the business: analytics, monetization and payment platforms, server hosting, cloud gaming, live-ops tooling, market-research and market-data firms |
| `ADTECH` | advertising technology: ad networks, DSPs/SSPs, mediation, user-acquisition tools |
| `DISTRIBUTION_SOCIAL_PLATFORMS` | app stores, portals, launchers, community and social platforms, resellers of game keys, gift cards or in-game currency, marketplaces of services for players (boosting, coaching), retailers and distributors of physical games, consoles and other companies' merchandise |
| `ESPORTS` | tournament organisers, leagues, teams (a team's own merchandise changes nothing), competitive platforms |
| `STREAMING_ENTERTAINMENT` | game livestreaming, gaming video and media |
| `HARDWARE` | peripherals, consoles, controllers, VR/AR headsets, gaming PCs |
| `TOYS_BOARD_MERCH` | physical play products: toys, physical board, card, role-playing and miniature games, collectible figures, merchandise built on game or character IP or made to order for a games company or esports team, an agency running merchandise programmes for a game IP's rights holder, and the holders of game, character or story IP that license it into games as a material line (music and athletes' rights excluded); a digital board or card game is `GAMING_CONTENT`, genre `TABLETOP`, and a boxed or disc edition of a video game is `GAMING_CONTENT` with the genre the game has: neither is here |
| `MARKETING_BUSINESS_SERVICES` | people's work that helps a games company market, sell or run its business: marketing, PR, creative, influencer, events and user-acquisition agencies, B2B conferences, consultancies, recruiters, player support and community management; an agency running merchandise programmes for a rights holder is `TOYS_BOARD_MERCH` |
| `OTHER` | ecosystem companies fitting nothing above: gaming SPACs, location-based venues, shows and festivals for players |

**Whom it serves** (`ecosystem_types`): `B2B` sells to companies, `B2C` to players; a company can carry both.
Only ecosystem companies have it. Studios, publishers and consumer apps have none, so B2B and B2C together
are not the whole market.

A platform is not a segment: "mobile" is a platform, "esports" is a segment. UA financing
is not a segment: its providers are the investors of the `UA_FINANCING` deals.

## 8 · Consumer Apps (`consumer_app_segments`: gamified, non-game B2C)

A consumer app that is not a game but whose experience is built on visible game mechanics: streaks,
levels, leaderboards, badges, virtual currency, challenges. B2B products, gambling apps and pure
games are not Consumer Apps.

Subsegment, by primary purpose: `EDTECH` · `FITNESS_WELLNESS` · `ENTERTAINMENT_SOCIAL` (short drama
carries the `SHORT_DRAMA` tag) · `FINTECH` · `OTHER`.

## 9 · Place, games, funds, press, results and changes

- **Region:** `North America` (US, Canada) · `Europe` (Russia included) · `Asia-Pacific` (Central Asia and Oceania
  included) · `MENA` (the Middle East, Turkey and Israel included, and all of Africa) · `LATAM` · `Other` (no
  headquarters on record). A country is a two-letter code or its English name.
- **Ownership (`ownership`):** `PUBLIC` (listed on an exchange) · `PRIVATE`.
- **Games (`InvestGame_search_games`):** `platforms` `PC` · `PLAYSTATION` · `XBOX` · `NINTENDO` · `IOS` · `ANDROID`;
  `role` `DEVELOPER` (made it) · `PUBLISHER` (released it). A game's genres are its own list (Shooter, Puzzle,
  Role-playing (RPG)…), not the company genres of section 6.
- **Store charts (`InvestGame_search_apps`):** `store` `APP_STORE` · `GOOGLE_PLAY`; `chart` `GROSSING` (top grossing) ·
  `FREE` (top free); `country` `US` · `JP` · `CN` · `KR` · `GB` · `DE` · `FR` · `CA` · `AU` · `BR`.
- **Whose fund (`owner_types`):** `VENTURE_CAPITAL` · `PRIVATE_EQUITY` · `STRATEGIC_CVC` (a corporate's money) ·
  `UA_FINANCING` (finances user acquisition) · `GRANTS_OTHER` (governments, institutes, foundations).
- **Press (`feeds`):** `newsletters` (newsletters and podcasts) · `news` (InvestGame's news feed).
  `categories`: `Deals` · `KPIs` (earnings news) · `Partnerships` · `People` · `Product` · `Market`.
  `topics` of newsletter articles: `product_releases` · `ua_monetization` · `ai_tech` · `people` ·
  `industry_trends` · `transactions`.
- **Results (`InvestGame_company_results`):** `quarters` `Q1` · `Q2` · `Q3` · `Q4`, half-years `H1` · `H2`, a full
  year `FY`; `state` `reported` · `upcoming`.
- **Share prices (`InvestGame_share_prices`):** `interval` `day` · `week` · `month`: the last close of each.
- **InvestGame's reports (`InvestGame_search_reports`):** `categories` `weekly_digest` (the weekly deal digest) ·
  `quarterly` (quarterly market reports) · `archive` (earlier market reports) · `feature` (deep dives) ·
  `build_examples` (finished company, fund and deal profiles to copy) · `premium_report` (reports sold one by one).
- **Changes (`kinds`):** `DEAL` · `NEWS` · `FINANCIALS` (a reported period) · `HEADCOUNT` · `FOLLOWERS` ·
  `LINKEDIN` (the company's own posts, only when asked for).

## 10 · When to ask the user

Confirm the reading before querying when the user says "mobile" (mobile-only or any company with a
mobile presence), "the West" (which countries), "funds" (VC/PE
firms or the funds they raised), hyper-casual versus casual, or any term outside this vocabulary.
State your reading in one line and offer to widen it; never silently pick a scope.
