---
name: investgame-public-markets
version: 0.18.0
description: >-
  A listed games company's results and share price: its results documents (quarterly and annual reports,
  investor presentations, results press releases, earnings-call transcripts) as download links, the main
  reported figures by quarter or year (revenue, operating income, EBITDA, net income, cash, debt, cash
  flow), its closing share prices for a chart, its market cap and its shares outstanding. Use for "show me Stillfront's recent
  presentations and reports", "latest earnings of [company]", "[company]'s revenue for the last eight
  quarters", "how much debt does [company] have", "what did management say about", "share price chart of
  [company]", "market cap of these companies". Listed companies InvestGame follows only. It holds no live or
  intraday price, current enterprise value, index level, EPS, analyst estimate, dividend or FX rate, and says
  so. Not for deals, multiples, headcount or private companies (investgame-gaming-data), or for the week's
  press (investgame-press).
---

# InvestGame Public Markets

What listed games companies have **published about their own results**, and what their **shares closed at**.
Two tools: `InvestGame_company_results` for documents and reported figures, `InvestGame_share_prices` for closing
prices and market cap. **REQUIRED companion:** `investgame-gaming-data` for the rules every
InvestGame answer follows (refusals, links, the methodology line).

## What is here, and what is not

| Here | Not here: say so, never estimate it |
|---|---|
| Quarterly, half-year and annual reports | Live and intraday prices, traded volume |
| Investor presentations | Enterprise value today, trading multiples (P/E, EV/EBITDA of a listed peer) |
| Results press releases and financial tables | Index levels |
| Earnings-call transcripts, for some companies and periods | EPS, analyst estimates, consensus, price targets, ratings |
| Revenue, gross profit, operating income, EBITDA, net income | Dividends, splits, currency quotes |
| Closing share prices by day, week or month, market cap and shares outstanding | Percent moves: you work them out (below) |
| Cash, total debt, equity, operating cash flow, capex, free cash flow | A full line-by-line statement: open the report for it |

When the user asks for something in the right column: say in one sentence that InvestGame does not
provide it, then offer what the left column holds for that company. Do not fill the gap from memory or
from another figure. Suggest in the same reply that the user looks it up on their own side: their
market-data source, the exchange's page for the ticker, or your web search if you have one. If they ask
you to search, do it, give the figure with its source and date, and never attribute it to InvestGame.

The company's **own guidance** is different: it is part of the report or presentation. Quote it from
the document, with the link, as the company's statement.

## Share prices and market cap

`InvestGame_share_prices` takes up to 10 `company_ids` from `InvestGame_find`.

| The user wants | Arguments |
|---|---|
| The last price, the market cap or the shares outstanding | `company_ids` alone |
| A price chart | add `period` of up to one year, `interval` `week` |
| Every trading day | `interval` `day`: at most 3 companies over a year, or 10 over a quarter |
| More than a year, or more than 10 companies | several calls, then join the rows. Use one `interval` in all of them |

- **Where a row has a `source`, show it beside every price, chart and table of prices,** in the words the reply uses.
  Where it is empty, "Source: InvestGame" is enough: never supply a name yourself.
- **Closes are adjusted for splits,** so an old close can differ from the price printed that day.
- **State the date of the close.** "Closed at 12.40 on 24 December", never "trades at".
- **Prices are in the row's `currency`.** Several companies in one chart: start each at 100 on its own first
  close of the period and say so: holidays move that day between exchanges. Never put two currencies on one axis.
- **A percent move is your own calculation.** Work it out from two closes in the reply, name both dates, and say it is
  calculated from closing prices. It leaves dividends out.
- **Market cap** comes for the last close, as `market_cap_usd` and in the trading currency. Give the date and the
  source in `share_count` beside it. An empty one means InvestGame has none: do not multiply it yourself.
- **Shares outstanding** are `share_count.shares`, from the company's last filing or report and adjusted for splits since: give
  the date. They are in the unit the ticker trades in: for an ADR call them receipts, not the company's shares. When it is empty, say InvestGame has no filed count, and do not divide the market cap by the price.
- **How far back:** 5 years, and one year for some companies, mostly European: a note names them and says where the rest is.
- **`without_price`** names the companies with no price for what you asked: say what the note says, and do not fill the gap from memory.
- A plan without market data gets a refusal that names the plans: pass it on.

## How to ask for results

First `InvestGame_find` for the ids. Then `InvestGame_company_results`:

| The user wants | Arguments |
|---|---|
| The latest results of a company | `company_ids`, `latest_only` true: the latest quarter or half-year |
| Its latest full year | the same with `quarters` `FY`; if none comes back, the four quarters of the year |
| Its figures over several periods, or several companies side by side | `company_ids`, `fiscal_years` |
| Its reports and presentations | the same: each row lists its `documents` with a link |
| Cash, debt, equity, cash flow, capex, or a summary of the period | add `details` true |
| Who reported in a window | `announced` with `start` and `end` |
| Who reports next | `state` `upcoming`, with `announced` for the window |

- **Figures come with their document.** Link the report beside the numbers so the reader can check them. No
  document in the row: say the figure is InvestGame's record and it has no document to link for that period. Never say
  the company published none.
- **Side by side:** compare the `*_usd` figures. In one company's own table use its reporting currency and name it.
- **A full year:** `period_type` tells a `quarter`, a `half_year` and a `full_year` apart. Take the year from its
  `full_year` row. With none, add up the quarters or the halves, only when all of them are there. **Never add a
  `full_year` row to the quarters of the same year:** it counts the year twice. Cash, debt and equity are balances:
  take the last period's, never a sum.
- **Half-year reporters** have `H1` and `H2` and no `Q2` or `Q4`: ask for both when you compare companies.
- One company at a glance, with its headcount and filed years: `InvestGame_company_query`.
- **What management said** is in the transcript or the presentation: get the link, open the document,
  quote it with the period. If you cannot open links, give the link and say you have not read it.
- **Fiscal periods are the company's own.** Fiscal 2027 can begin in calendar 2026. State
  `period_end` when comparing companies, and never line up fiscal quarters as if they were calendar ones.

## Reading the reply

- An empty figure means InvestGame holds none for that period: show "n/d", never zero and never a
  calculation of your own. EBITDA is empty for some companies: give operating income instead and name it
  as that.
- Figures are in millions. `revenue_growth_percent` and `net_income_growth_percent` compare with the figure
  first reported a year before. A company that has sold a business since restates that base: for growth ask with
  `details`, lead with the rate the company gives in `summary` for the same period, then give ours.
- `truncated` true: more periods match. Narrow the years or page on with `offset`.
- **No rows came back:** check the id is the listed company and not its parent or a studio of it. Then say
  InvestGame holds no results for it. A private company has none.

## Presenting it

Lead with the answer, then one table: period, figure, currency, with the report linked. Reports and
presentations as a list, newest first: period, type, date, link. End with the methodology line from the
hub ("Source: InvestGame, retrieved <date>"), with the price `source` added when the reply names one. For
reported figures never name or guess at a source beyond the company's own document. Charts and files go to `investgame-format`; what a result means
against precedent deals goes to `investgame-analysis`.

## Common mistakes

- Calling a deal's enterprise value the company's value today: the deal's date fixes it. The market cap at the last close is in
  `InvestGame_share_prices`; the market cap on a deal is the value at the offer.
- Adding a full year to its own quarters.
- A price with no date, or without the `source` its row names, or a percent move given as if InvestGame reported it.
- Reading a missing transcript as "there was no call": it means InvestGame does not hold one.
