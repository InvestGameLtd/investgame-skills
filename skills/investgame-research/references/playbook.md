# InvestGame - research & report playbook

The method behind the hub: the standard data cuts and the report-type recipes. Pull this when you're
planning or building a deep report.

## Standard data cuts (the comprehensive picture)
Unless the user narrows the ask, a deep report assembles several cuts so the story is rounded - all via
the investgame-gaming-data hub:
- Top deals - the ~15 largest relevant deals (M&A and/or financings), with the key terms.
- Top players - the ~15 most active acquirers / investors, or the most-funded companies by VC funding.
- Historical dynamics - time series across dimensions:
  - Value - deal value over time.
  - Count - number of deals / events over time.
  - Valuation - multiples over time (where disclosed).
- Breakdowns - by segment, platform, geography or deal type, as the topic needs.
Each cut earns its place; don't make two cuts say the same thing.

| Cut | Call |
|---|---|
| Top deals | `InvestGame_search_deals`, `sort_by` `size`, `limit` 15 |
| Top buyers | `InvestGame_deal_stats`, `categories` `MA`, `group_by` `lead` |
| Top investors | `InvestGame_deal_stats`, the two round categories, `group_by` `investor` |
| Most funded companies | `InvestGame_deal_stats`, the two round categories, `group_by` `target`, `sort_by` `size_total` |
| Value, count and valuation over time | `InvestGame_deal_stats`, `measures` `size_total`, `deals`, `ev_revenue_median`, `group_by` `year` |
| Breakdowns | the same with `group_by` `genre`, `platform`, `target_region` or `type`, one or two at a time |
| The companies of a market | `InvestGame_company_stats` for the count, `InvestGame_search_companies` for the largest teams |
| Funds raised for it | `InvestGame_search_funds` |

Give every cut the same period, geography and platform reading, so the sections agree with each other.

## Report-type recipes (sections to pick from)
- Market / regional / segment - market at a glance (KPIs) · deal activity & trend · segment/genre breakdown
  · notable companies · benchmark vs peers / global · grounded outlook.
- Deep dive / trend - the question · the trend over time (value / count / valuation) · what's driving it ·
  who's involved · what it means.
- Company / deal - profile · funding & deal history · valuation context & comparable deals · positioning ·
  outlook.
- Investor / fund - activity & cadence · portfolio profile (stage, geography, segment) · funds & AUM ·
  notable deals.
- Meeting / call prep - who they are · recent deals & funding · how they compare to peers · likely topics
  and the open questions to walk in with. (Lighter than a full report - Format may deliver this as a brief,
  not a deck.)
