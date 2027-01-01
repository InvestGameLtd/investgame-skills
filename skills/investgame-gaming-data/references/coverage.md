# InvestGame coverage - what is held and what is not

## What each part holds

| Part | What is in it | Limits to state |
|---|---|---|
| **Deals** | M&A, funding rounds, public offerings and non-dilutive financing of gaming companies, with parties, dates, size, enterprise value and multiples where disclosed | Coverage thins out before 2020. Many deals disclose no size: a total covers the disclosed ones |
| **Companies** | Studios, publishers, gaming service companies, gamified apps, investors and advisers that InvestGame follows | It is not a census of a country or a genre. Say "in InvestGame" beside a count |
| **Headcount** | The current figure, and a monthly series; few companies have one before January 2024 | A comparison keeps only companies with a reading in both months, and leaves out those under 200 people unless you set `headcount_min` or name the companies |
| **Games** | Console, PC and handheld games of the companies followed, with release date, platforms and genres | The list has gaps: a count is a minimum, and a company's own number may be in InvestGame's articles on it (`InvestGame_search_press`, `full_text`). Phone-only games are found by `title` but not in filtered lists. A company's phone games are in `InvestGame_search_apps` |
| **Store charts** | The daily top grossing and top free games charts of the App Store (100 places) and Google Play (50) in the US, Japan, China, South Korea, the UK, Germany, France, Canada, Australia and Brazil, with ratings | They begin in late November 2026. China has no Google Play chart. A rank is a place, not revenue |
| **Funds** | Funds raised by venture, private equity and corporate investors active in gaming | Some have no announcement date: use `vintage_from` and `vintage_to` |
| **Results** | Reported periods of listed gaming companies, with reports, presentations and press releases | Listed companies only. A period can be missing: never add up an incomplete year. Some have a full-year row beside the quarters |
| **Share prices** | Closing prices of listed gaming companies, and the market cap at the last close | Not every listed company has one: the reply names those without. Market cap comes with the date of its share count |
| **Reports** | InvestGame's own published reports, digests and sample profiles | Some are locked until a person unlocks them on the website |
| **Press** | Gaming newsletters, podcasts and InvestGame's news feed | Podcasts carry show notes only, and some newsletter articles only a teaser. A newsletter whose publisher keeps the text is named in `notes` |
| **Changes** | Deals, news, reported quarters, headcount and follower moves by company and day | `history_since` says when each kind begins |

## Not held

- **Market data:** live and intraday prices, enterprise value today, index levels and members, EPS, analyst estimates, price
  targets, dividends, exchange rates. A deal's market cap is the value at the offer, not today's.
- **Game performance:** sales, downloads, revenue, player numbers, and ratings outside the phone stores.
- **People across companies:** who moved from one studio to another. Key people are listed per company.
- **Adviser league tables:** advisers are listed per deal with `details`.

When asked for one of these, say so in one sentence, offer what the table above holds for the same company or
deal, and mention InvestGame custom research (app@investgame.net) for a larger question.

## An empty reply

It means nothing in InvestGame matches that scope. It does not mean the deal, company or game does not exist.
Check the names with `InvestGame_find`, widen one filter at a time, and say which scope came back empty.
