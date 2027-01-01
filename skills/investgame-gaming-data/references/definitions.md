# Canonical metric definitions - the consistency layer

These pin the fuzzy words so the **same question returns the same number**. The tools apply them in code; this
file says what a figure means and which filter selects it.

## Buckets
| Term | Definition | Filter |
|------|-----------|--------|
| **M&A** | control and minority acquisitions | `categories` `MA` |
| **Fundraising, VC funding** | early- and late-stage rounds | `categories` `EARLY_STAGE_INVESTMENT`, `LATE_STAGE_INVESTMENT` |
| **All deals** | every category, acquisitions included | `scope` `all`, the default |
| **Money raised** | early and late rounds, listings, PIPEs, fixed income and non-dilutive financing. Not M&A and not a holder's sale of existing shares (`SECONDARY_OFFERING`) | `scope` `money_raised` |
| **Gaming** | every sector but `OTHER`: game makers, companies that serve the games industry and gamified consumer apps. The full figure, companies outside gaming included, stands beside it | no `sectors` filter; `with_non_gaming` fields |
| **A company's deals** | those recorded under its own name. A subsidiary's deals sit under the subsidiary | `company_ids` with the one id |
| **Listings** | companies arriving on an exchange: IPOs, SPAC mergers, direct listings (no shares sold) and listings on a further exchange. There is no separate count of IPOs | `types` `LISTING` |
| **Private rounds of a company** (`raised_private`) | its disclosed early- and late-stage rounds; null when none is disclosed | returned by the company list |
| **Non-dilutive financing** | UA financing, private debt, project and publishing financing: repaid from revenue, so neither a funding round nor M&A | `categories` `NON_DILUTIVE_FINANCING` |

A company card counts "funding raised" without non-dilutive financing, so it can be lower than `money_raised`.
The quarterly report holds out UA, project and publishing financing and secondary offerings.

## Time
| Term | Definition |
|------|-----------|
| `effective` (default `basis`) | the closed date, or the announcement date of a deal with no closed date. The website and the quarterly reports use it |
| `announced` | the day the deal was made public |
| `closed` | closed deals only, by closing date. It leaves out deals announced in the period and not closed yet, and many private rounds never record a closing |
| **recent, latest** | the last **18 months**; send it as a `period` |
| **no time word** | no `period`: the whole database |

Two conditions at once ("announced in 2023, closed in 2024") are `period` and `second_period`.

## Money and valuation
- **Sizes** are USD millions. **Undisclosed is null:** left out of sums and averages, shown as "n/d". What a size
  measures differs by deal type (`deal-taxonomy.md`).
- **Multiples divide by one valuation per category:** M&A, control and minority alike: **Upfront EV** at 100%,
  earn-out not included; early and late rounds: **post-money EV**; a listing or a PIPE: **market cap at the
  offer**. A secondary offering, fixed income, non-dilutive money and an accelerator or grant award carry none.
  Never divide the deal size yourself.
- **An M&A Upfront EV with no debt and no cash recorded equals the equity value at 100%** (on a minority deal:
  price paid divided by stake, an implied figure). Say so when you quote its multiple.
- A multiple is valuation over metric in one currency, so no exchange rate enters it.

## Multiples
- Four are given: `ev_revenue`, `ev_ebitda`, `ev_ebit` and `ev_cash_ebitda` (EBITDA less capital expenditure).
- Shown as **"2.6x"**. A value outside the meaningful range is left out of statistics: EV/Revenue below 0.1x or
  above 20x, the profit multiples below 0.25x or above 50x, or a negative or zero metric ("NM").
- They use LTM figures unless `multiple_periods` says otherwise: `LTM` the twelve months
  before the announcement · `CY0` (with a zero) the calendar year of the announcement, not the current one ·
  `NTM` the calendar year after it. In a list of several, the first usable one wins.
- Give the median beside the average, and the number of deals that have the multiple.
- **`multiples_by_period`** lists every multiple of a deal under the period it uses. `stake_percent` is the stake bought,
  sold in a round or offered in a listing.
- The figures behind them (`target_financials`: revenue, EBITDA, EBIT, cash EBITDA by period, USD million) come with
  `details`, and `financials_basis` says where they come from: quote it when you show them. Many deals disclose none.

## The measures

| Measure | What it counts |
|---|---|
| `deals` | Matching deals, each once |
| `distinct_targets` | Different companies among their targets |
| `size_total` · `size_average` · `size_median` · `size_min` · `size_max` | Disclosed sizes, USD million |
| `stake_value_total` | The value of the stakes bought, without the earn-out; the deal size where no stake is recorded. For "how much was paid" across M&A deals |
| `ev_revenue_average` · `ev_revenue_median` · `ev_revenue_min` · `ev_revenue_max` | Usable EV/Revenue multiples |
| `ev_ebitda_average` · `ev_ebitda_median` · `ev_ebitda_min` · `ev_ebitda_max` | Usable EV/EBITDA multiples |
| `ev_ebit_average` · `ev_ebit_median` · `ev_ebit_min` · `ev_ebit_max` | Usable EV/EBIT multiples |
| `ev_cash_ebitda_average` · `ev_cash_ebitda_median` · `ev_cash_ebitda_min` · `ev_cash_ebitda_max` | Usable EV/Cash EBITDA multiples |
| `companies` | Matching companies, each once |
| `headcount_total` · `headcount_median` | Current headcount of the companies that have one |
| `headcount_change` · `headcount_change_percent` | People gained or lost between the two months of `headcount_period` |

## Headcount
- The current figure is the number a company files, or its LinkedIn members. State it as "about".
- A comparison keeps companies with a reading in both months, and drops a series that jumps as a correction does.
- Without `headcount_min` only companies with 200 people or more are compared: a small team doubles easily.

## Counting
- A deal with several investors, genres or platforms counts once in `totals` and once in every row it belongs to.
- **Per-investor totals credit each investor with the whole round.** They are not what that investor paid, and
  they add up to more than the market.
- The target's sector, platform, genre and country are those of the deal's announcement date.
- An unnamed target counts as a deal, never as a company. `exclude_undisclosed_targets` leaves such deals out.

- **A value among others:** `platform_match` and `sector_match` are `any` (it may have others too) or `only` (it has
  no other).
- **Rumours** are deals reported and never announced. They count unless `rumours` is `exclude`; `only` lists them, and
  `include` is the default.

## One-line rule
Every answer states its scope: **period and basis · geography · what is included and excluded.**
