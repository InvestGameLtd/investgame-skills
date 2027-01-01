# InvestGame deal taxonomy - types, categories and terms

What each deal **Type** (`types`) and **Category** (`categories`, derived from the type) means, and how to
read a deal's exit path, participants and size.

## Type and category

| Category | Type | What it is |
|----------|------|-----------|
| `MA` | `MA_CONTROL` | An acquisition of control: a stake of 50% or more, or a change of control; LBO, MBO and take-private included; also the purchase of a business, a game or an IP rather than shares |
| `MA` | `MA_MINORITY` | A purchase of existing shares that leaves the buyer below control |
| `EARLY_STAGE_INVESTMENT` | `ACCELERATOR_GRANT` · `SEED` · `SERIES_A` · `UNDISCLOSED_EARLY_STAGE` | New shares, capital to the company, at an early stage; `ACCELERATOR_GRANT` is accelerator or grant money (the award), not always shares. `SEED` covers pre-seed, angel and pre-Series A rounds |
| `LATE_STAGE_INVESTMENT` | `SERIES_B`…`SERIES_H` · `GROWTH_OR_EXPANSION` · `UNDISCLOSED_LATE_STAGE` | New shares at a later stage. A round labelled with a plus ("Series C+") keeps its series |
| `PUBLIC_OFFERING` | `LISTING` · `PIPE` · `SECONDARY_OFFERING` · `FIXED_INCOME` | `LISTING`: a company arriving on an exchange (IPO, SPAC merger, direct listing, a listing on a further exchange). `PIPE`: new shares of a listed company placed with investors, follow-on offerings included. `SECONDARY_OFFERING`: a holder's sale of a listed company's existing shares. `FIXED_INCOME`: a listed company's bonds, notes or loans |
| `NON_DILUTIVE_FINANCING` (label "Non-dilutive Financing") | `UA_FINANCING` · `PRIVATE_DEBT` · `DEVELOPMENT_FINANCING` (label "Project Financing") · `PUBLISHING_FINANCING` (label "Publishing Financing") | Money repaid from revenue rather than bought with shares: user-acquisition financing, the debt of a company that is not listed, and money for a specific game: `PUBLISHING_FINANCING` when the payer publishes the game or controls its publisher, worldwide, in one territory or on one platform (a development budget, an advance, a minimum guarantee, a fee for the rights or the price of a game ordered on its own brand), `DEVELOPMENT_FINANCING` when it does neither |

New shares issued by the company make a round; existing shares changing hands make M&A. A secondary
offering is not M&A, and a licence that buys nothing is not a deal.

## The label to show for each type

`MA_CONTROL` "M&A control (incl. LBO/MBO)" · `MA_MINORITY` "M&A minority" · `ACCELERATOR_GRANT` "Accelerator /
Grant" · `SEED` "Pre-Seed/Seed" · `SERIES_A` "Series A" · `UNDISCLOSED_EARLY_STAGE` "Undisclosed Early-stage" ·
`SERIES_B` · `SERIES_C` · `SERIES_D` · `SERIES_E` · `SERIES_F` · `SERIES_G` · `SERIES_H` "Series B" to "Series H" ·
`GROWTH_OR_EXPANSION` "Growth / Expansion" · `UNDISCLOSED_LATE_STAGE` "Undisclosed Late-stage" · `LISTING`
"Listing (IPO/SPAC)" · `PIPE` "PIPE" · `SECONDARY_OFFERING` "Secondary Offering" · `FIXED_INCOME` "Fixed Income" ·
`UA_FINANCING` "UA Financing" · `PRIVATE_DEBT` "Private Debt" · `DEVELOPMENT_FINANCING` "Project Financing" ·
`PUBLISHING_FINANCING` "Publishing Financing".

## Exit path (`exit_paths`: control M&A and listings)

Control acquisitions and listings carry an **exit path**: how founders or earlier owners cashed out.
The values:
- `FIRST_TIME_EXIT_MA` ("First-Time Exit (M&A)") - the first exit, by selling control.
- `FIRST_TIME_EXIT_IPO_SPAC` ("First-Time Exit (IPO/SPAC)") - the first exit, by going public.
- `PUBLIC_TAKEOVER` ("Public Takeover") - a listed company is taken private.
- `CARVE_OUT` ("Carve-out") - a parent sells or spins off a division or an asset, or a joint venture is unwound.
- `SECONDARY_EXIT` ("Secondary Exit") - a repeat exit: the company changes hands again or lists again, a listing on a further exchange included.

## The website's curated lists (`view`)

| Value | What it holds |
|---|---|
| `first-time-exits` | The two first-time exit paths, named targets only. The site shows those of $50M or more: add `size_min` 50 to match it |
| `public-to-private` | Listed companies taken private and delisted |
| `mega-deals` | Any deal whose size or valuation reaches $1B |
| `gaming-content-ma-100m` | Control acquisitions of game makers of $100M or more, and smaller ones InvestGame marks as notable |
| `sponsor-backed-deals` | Buyouts, minority stakes and growth rounds led by private equity, and control acquisitions led by venture firms |
| `asset-deals` | Acquisitions of a game or IP on its own |
| `ua-financing` | User-acquisition financing |

## Participants
- M&A: the acquirer is the lead investor; the target is the target company.
- `role` says which part a named company played: `target` · `lead_investor` (a buyer included) ·
  `other_investor` · `investor` (lead or other) · `seller` · `advisor` · `any` (the default, sellers and
  advisers included).
- Rounds and offerings: the lead and the other investors are two lists of a row. A lead shown as
  "Undisclosed" means no lead was named: it is a placeholder, not an investor, so keep it out of
  investor rankings.
- Debt and non-dilutive financing: the lenders are the leads; the lead may be empty.
- Advisors sit in four separate roles (sell-side and buy-side, financial and legal). IPO underwriters
  are advisors, not investors.

## What "Size" means (by type)

Size is **not one formula**, so never add or compare sizes across types as if it were:

| Type | Size = |
|------|--------|
| `MA_CONTROL` | the value of the transaction: the enterprise value at 100% × the stake acquired, plus the maximum earn-out; with no disclosed enterprise value, the price paid plus the maximum earn-out |
| `MA_MINORITY` | the value of the stake: stake % × equity value (enterprise value less debt plus cash) |
| Early / late investment | the round size (total raised in the round) |
| `LISTING` and `PIPE` | the gross proceeds of the offering |
| `SECONDARY_OFFERING` | the consideration paid for the shares |
| `FIXED_INCOME` and `PRIVATE_DEBT` | the principal; for a credit line, the full facility |
| `UA_FINANCING`, `DEVELOPMENT_FINANCING` and `PUBLISHING_FINANCING` | the committed amount |
| `ACCELERATOR_GRANT` | the award |

Sizes come back in USD millions. An earn-out of 0 means the source confirms there is none; an
empty earn-out means unknown.

## Valuation and multiples
The EV basis of every multiple, the NM rule and the periods: `definitions.md`.

## Reading a request
- "Growth round" spans `SERIES_B` and later, `GROWTH_OR_EXPANSION` and `UNDISCLOSED_LATE_STAGE`:
  confirm the scope.
- For valuation questions default to EV/Revenue on LTM figures and state it in the method line.
- A count includes deals with no disclosed size; a total does not. When both stand side by side, say how many
  deals the total covers, or set `disclosed_size_only`.
- The buckets ("money raised", "VC funding", "IPO"): `definitions.md`.
