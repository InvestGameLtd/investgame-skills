---
name: investgame-public-markets
version: 0.15.0
description: >-
  What a listed games company has reported: its results documents (quarterly and annual reports,
  investor presentations, results press releases, earnings-call transcripts) as download links, and
  the main reported figures by quarter or year (revenue, operating income, EBITDA, net income, cash,
  debt, cash flow). Use for "show me Stillfront's recent presentations and reports", "latest earnings
  of [company]", "[company]'s revenue for the last eight quarters", "income statement", "how much debt
  does [company] have", "earnings call transcript", "what did management say about". Listed companies
  InvestGame follows only. It holds no share prices, market cap, current enterprise value, index
  levels, EPS, analyst estimates, dividends or FX rates, and says so. Not for deals, multiples, headcount
  or private companies (investgame-gaming-data), or for the week's press (investgame-press).
---

# InvestGame Public Markets

What listed games companies have **published about their own results**: the documents, and the main
figures they reported. Its tool is `InvestGame_company_results`. **REQUIRED companion:** `investgame-gaming-data` for the rules every
InvestGame answer follows (refusals, links, the methodology line).

## What is here, and what is not

| Here | Not here: say so, never estimate it |
|---|---|
| Quarterly, half-year and annual reports | Share prices, price history, price charts, share-price moves |
| Investor presentations | Market cap, enterprise value today, trading multiples (P/E, EV/EBITDA of a listed peer) |
| Results press releases and financial tables | Index levels |
| Earnings-call transcripts, for some companies and periods | EPS, analyst estimates, consensus, price targets, ratings |
| Revenue, gross profit, operating income, EBITDA, net income | Dividends, splits, currency quotes |
| Cash, total debt, equity, operating cash flow, capex, free cash flow | A full line-by-line statement: open the report for it |

When the user asks for something in the right column: say in one sentence that InvestGame does not
provide it, then offer what the left column holds for that company. Do not fill the gap from memory or
from another figure. For a share price or another market figure, suggest in the same reply that the
user looks it up on their own side: their market-data source, the exchange's page for the ticker, or
your web search if you have one. If they ask you to search, do it, give the figure with its source and
date, and never attribute it to InvestGame. If an InvestGame reply carries one of these figures all the
same, leave it out of the answer.

The company's **own guidance** is different: it is part of the report or presentation. Quote it from
the document, with the link, as the company's statement.

## How to ask

First `InvestGame_find` for the ids. Then `InvestGame_company_results`:

| The user wants | Arguments |
|---|---|
| The latest results of a company | `company_ids`, `latest_only` true |
| Its figures over several periods, or several companies side by side | `company_ids`, `fiscal_years` |
| Its reports and presentations | the same: each row lists its `documents` with a link |
| Cash, debt, equity, cash flow, capex, or a summary of the period | add `details` true |
| Who reported in a window | `announced` with `start` and `end` |
| Who reports next | `state` `upcoming`, with `announced` for the window |

- **Figures come with their document.** Link the report beside the numbers so the reader can check them. No
  document in the row: say the figure is InvestGame's record and no report is held for that period.
- **Side by side:** compare the `*_usd` figures. In one company's own table use its reporting currency and name it.
- **A full year:** each row is one period, so add the quarters up, and only when all of them are there.
- One company at a glance, with its headcount and filed years: `InvestGame_company_query`.
- **What management said** is in the transcript or the presentation: get the link, open the document,
  quote it with the period. If you cannot open links, give the link and say you have not read it.
- **Fiscal periods are the company's own.** Fiscal 2027 can begin in calendar 2026. State the period
  end when comparing companies, and never line up fiscal quarters as if they were calendar ones.

## Reading the reply

- An empty figure means InvestGame holds none for that period: show "n/d", never zero and never a
  calculation of your own. EBITDA is empty for some companies: give operating income instead and name it
  as that.
- Figures are in millions. `revenue_growth_percent` and `net_income_growth_percent` compare with the same period a
  year before.
- `truncated` true: more periods match. Narrow the years or page on with `offset`.
- **No rows came back:** check the id is the listed company and not its parent or a studio of it. Then say
  InvestGame holds no results for it. A private company has none.

## Presenting it

Lead with the answer, then one table: period, figure, currency, with the report linked. Reports and
presentations as a list, newest first: period, type, date, link. End with the methodology line from the
hub ("Source: InvestGame, retrieved <date>"). Never name or guess at where the figures were obtained
beyond the company's own document. Charts and files go to `investgame-format`; what a result means
against precedent deals goes to `investgame-analysis`.

## Common mistakes

- Calling a deal's enterprise value the company's value today: the deal's date fixes it.
- Reading a missing transcript as "there was no call": it means InvestGame does not hold one.
