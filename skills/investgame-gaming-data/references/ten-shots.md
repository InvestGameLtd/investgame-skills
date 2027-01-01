# Worked calls for the common questions

Take the closest one and change the country, genre, period or size. Dates are examples: work them out from
today's date. `company_ids` always come from `InvestGame_find`.

## Market

**1 · "How did gaming M&A and funding develop over the last five years?"** One call per line of the chart.

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"period": {"start": "2021-01-01", "end": "2025-12-31"}, "categories": ["MA"]}, "measures": ["deals", "size_total", "ev_revenue_median"], "group_by": ["year"]}}
```

Repeat with `categories` `EARLY_STAGE_INVESTMENT` and `LATE_STAGE_INVESTMENT`. The last period may be incomplete: say so.

**2 · "This half against the same half last year"**

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"period": {"start": "2026-01-01", "end": "2026-06-30"}}, "compare_period": {"start": "2025-01-01", "end": "2025-06-30"}, "measures": ["deals", "size_total"], "group_by": ["category"]}}
```

**3 · "Deals in mobile gaming over the last 90 days"**

```json
{"tool": "InvestGame_search_deals", "arguments": {"filters": {"period": {"start": "2026-09-26", "end": "2026-12-25"}, "platforms": ["MOBILE"]}, "sort_by": "date", "limit": 50}}
```

**4 · "Which genres get the money?"** A target with two genres counts in both rows.

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"scope": "money_raised", "sectors": ["GAMING_CONTENT"], "period": {"start": "2024-01-01"}}, "measures": ["deals", "size_total"], "group_by": ["genre"], "sort_by": "size_total"}}
```

## Sourcing

**5 · "Seed and Series A mobile rounds in Turkey and the Gulf, last two years"**

```json
{"tool": "InvestGame_search_deals", "arguments": {"filters": {"types": ["SEED", "SERIES_A"], "platforms": ["MOBILE"], "target_countries": ["Turkey", "Saudi Arabia", "AE", "QA", "KW", "BH", "OM"], "period": {"start": "2025-01-01"}}, "sort_by": "date"}}
```

**6 · "Mobile puzzle studios in Finland with more than 50 people"**

```json
{"tool": "InvestGame_search_companies", "arguments": {"filters": {"types": ["STRATEGIC_OR_CVC"], "platforms": ["MOBILE"], "genres": ["PUZZLE"], "countries": ["FI"], "headcount_min": 50}, "sort_by": "headcount"}}
```

**7 · "Which studios grew their team fastest this year?"**

```json
{"tool": "InvestGame_search_companies", "arguments": {"filters": {"sectors": ["GAMING_CONTENT"], "headcount_period": {"start": "2026-01", "end": "2026-11"}}, "sort_by": "headcount_change_percent", "limit": 20}}
```

**8 · "How many mobile-only game companies are there, by country?"**

```json
{"tool": "InvestGame_company_stats", "arguments": {"filters": {"sectors": ["GAMING_CONTENT"], "platforms": ["MOBILE"], "platform_match": "only"}, "group_by": ["country"], "limit": 20}}
```

## Investors and buyers

**9 · "Most active venture investors in early-stage gaming, last three years"** Each is credited with the whole round.

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"categories": ["EARLY_STAGE_INVESTMENT"], "investor_types": ["VENTURE_CAPITAL_AND_ACC"], "period": {"start": "2024-01-01"}}, "measures": ["deals", "size_total"], "group_by": ["investor"], "limit": 20}}
```

**10 · "Who buys mobile studios?"**

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"types": ["MA_CONTROL"], "sectors": ["GAMING_CONTENT"], "platforms": ["MOBILE"], "period": {"start": "2021-01-01"}}, "measures": ["deals", "size_total"], "group_by": ["lead"], "limit": 15}}
```

"Strategic against financial buyers, by year":

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"categories": ["MA"], "period": {"start": "2021-01-01"}}, "measures": ["deals", "size_total"], "group_by": ["year", "buyer_type"]}}
```

**11 · "What does this investor back?"** Run it by stage, then by `genre`, `target_region` and `year`.

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"company_ids": [1], "role": "investor"}, "measures": ["deals", "size_median"], "group_by": ["type"]}}
```

**12 · "Largest gaming funds"**

```json
{"tool": "InvestGame_search_funds", "arguments": {"investor_specialization": "GAMING", "sort_by": "size", "limit": 15}}
```

## Valuation and exits

**13 · "Precedent M&A multiples for mobile targets, EV $20M to $700M"** Control deals only: minority stakes
are priced differently. Statistics first, then the deals behind them.

```json
{"tool": "InvestGame_deal_stats", "arguments": {"filters": {"types": ["MA_CONTROL"], "platforms": ["MOBILE"], "platform_match": "only", "upfront_ev_min": 20, "upfront_ev_max": 700}, "measures": ["deals", "ev_revenue_median", "ev_revenue_average", "ev_revenue_min", "ev_revenue_max", "ev_ebitda_median"]}}
```

```json
{"tool": "InvestGame_search_deals", "arguments": {"filters": {"types": ["MA_CONTROL"], "platforms": ["MOBILE"], "platform_match": "only", "upfront_ev_min": 20, "upfront_ev_max": 700, "with_multiple": "ev_revenue"}, "sort_by": "date", "limit": 30}}
```

**14 · "First-time exits over $50M"**

```json
{"tool": "InvestGame_search_deals", "arguments": {"filters": {"view": "first-time-exits", "size_min": 50, "period": {"start": "2021-01-01"}}, "sort_by": "size"}}
```

## Listed companies

**15 · "Chart the share prices of these companies over a year"** Start each at 100, and show the `source` of each row that has one.

```json
{"tool": "InvestGame_share_prices", "arguments": {"company_ids": [1, 2], "period": {"start": "2026-01-01", "end": "2026-12-25"}, "interval": "week"}}
```

**16 · "Compare their last four quarters"** Drop the `full_year` rows and keep the last four quarters of each, or two
halves where it reports by half-year. Page on while `truncated` is true.

```json
{"tool": "InvestGame_company_results", "arguments": {"company_ids": [1, 2], "announced": {"start": "2025-12-25"}, "details": true}}
```

## One company, one game

**17 · "How much has this company raised, and from whom?"** Use the ids from `InvestGame_find`.

```json
{"tool": "InvestGame_search_deals", "arguments": {"filters": {"company_ids": [1], "role": "target", "scope": "money_raised"}, "sort_by": "date"}}
```

**18 · "Who made this game, and were they ever bought?"** Then pass the ids of its companies to call 17 with `categories` `MA` and without `scope`.

```json
{"tool": "InvestGame_search_games", "arguments": {"title": "Clash of Clans"}}
```

**19 · "What is new at these companies this month?"**

```json
{"tool": "InvestGame_company_changes", "arguments": {"company_ids": [1], "period": {"start": "2026-12-01"}}}
```

## Documents

**20 · "Build a profile of this company"** The finished sample and its `prompt` come first, then the figures.

```json
{"tool": "InvestGame_search_reports", "arguments": {"categories": ["build_examples"], "limit": 20}}
```

**21 · "A slide on this deal"** Terms, sources and the presentation come with `details`.

```json
{"tool": "InvestGame_search_deals", "arguments": {"filters": {"deal_ids": [1]}, "details": true}}
```

**22 · "Has InvestGame written about this market?"**

```json
{"tool": "InvestGame_search_reports", "arguments": {"text": "Turkey"}}
```
