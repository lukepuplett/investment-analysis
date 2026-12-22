# Nvidia's rental model: what to revisit after the next results (recorded 22 Dec 2026)

**Purpose:** record what we know and do not know about Nvidia's move from selling to renting chips, so that when we next update the affected names (after their next quarterly results) we change the analysis on purpose and not by accident. This is a checklist, not a view on any stock.

## What we know (checked) and what we do not

| Point | Status | Source |
|---|---|---|
| Nvidia will retain ownership of Vera Rubin systems "for their entire useful life" for **regional cloud providers**, offered only on this basis from now on | **Confirmed** by Huang's prepared statement, 10 Dec 2026 | Statement PDF (third-party copy); see [nvda/README.md](../nvda/README.md) |
| "Regional cloud provider" is defined | **No**; the statement does not define it | Same |
| Price (about the first $5 per GPU-hour to Nvidia, provider keeps up to about $8, shared above) | **Press only**, from Bloomberg coverage; not in the statement or the 10-Q | [Longbridge summary](https://longbridge.com/en/news/309110023), Bloomberg 17 Dec (paywalled) |
| The large US clouds are exempt | **Press only** (Microsoft, Oracle, Google, SpaceX, Amazon named) | Khaleej Times, Crypto Briefing |
| Accounting (lease or service revenue, depreciation life on Nvidia's books) | **Unknown** | Not in the statement or the Q3 10-Q (filed 9 Dec, a day earlier) |
| Nvidia guarantees $118.0B and has $32B of neocloud cloud commitments; will take a revenue share of neocloud third-party revenue "if certain criteria are met" | **Confirmed** in the Q3 FY2027 10-Q | [nvda/quarterly/2026_Q3_10q.htm](../nvda/quarterly/2026_Q3_10q.htm) |

## Our working reading (inference, to test)

- **Existing contracts and orders are probably unaffected.** The statement is about what Nvidia offers from now on. CoreWeave already has Vera Rubin NVL72 deployments running (Q3 release), so it is not hit on what it already owns. The exposure comes when it, or any neocloud, places **new** Vera Rubin orders. This is inference: nothing we hold says how orders already placed are treated.
- **The key unknown for CoreWeave is whether it counts as "regional".** It has US, Canadian, European and UK sites. If it is outside the exempt group, new Vera Rubin supply could arrive as rented systems.
- **Direction of effect, if covered:** less capital to raise and less depreciation risk for the neocloud; less upside above the provider's share; fewer GPUs to pledge as collateral for secured loans; more capital intensity, depreciation and resale-value risk for Nvidia.

## Revisit checklist, by company

**NVDA** (next results: Q4 FY2027, date not confirmed; guide says the quarter has an extra week). Update [nvda/README.md](../nvda/README.md) and write the delta analysis then.
- Any rental or lease revenue line, or disclosure of how rented systems are accounted for, and the depreciation life used.
- Property and equipment (Q3: $19.2B) and capex: has it started to jump?
- Guarantees ($118.0B), neocloud commitments ($32B), and supply and capacity commitments ($390B): moved up or down?
- Any definition of "regional cloud provider"; whether the model reaches US customers.
- Whether the $5 per GPU-hour terms are confirmed by Nvidia.

**CRWV** (next results: the 18 Dec watch note says a quarterly check in Feb 2027; date not confirmed). Update [crwv/README.md](../crwv/README.md) and [the watch note](../crwv/analysis/2026_12_22_nvidia_rental_model_watch.md).
- Did management say whether Vera Rubin will be bought or rented, and on what terms?
- Capex against D&A (Q3: about 5.0x), the depreciation life for GPU servers, and any change to it.
- Collateral language in new DDTL facilities: do they still pledge the GPUs?
- Interest cost against operating income (Q3: $846m against $207m), and the 2032 unsecured yield (about 15.4% on 17 Dec).
- The "Nvidia backstop" in our README: replace it with what the filings actually say.

**SPCX.** It rents GPUs through the roughly $40B Apollo finance lease and sells compute to Anthropic and Google, so it sits on both sides. Check whether it is exempt and how its lease cost compares with Nvidia's reported terms. Next results: Q4 2026 (date not checked).

**Hyperscalers (MSFT, AMZN, GOOG, META).** Reported exempt, so the near-term effect is probably small. Watch whether Nvidia extends the model to them.

**Not in the repo:** Nebius, Nscale, Lambda, Crusoe, Oracle. They are the likeliest "regional" cases (Nebius and Nscale are named by Nvidia as Vera Rubin cloud partners). Decide whether to add folders.

**ANT and the frontier labs.** They rent compute, so the rental model affects what they pay and to whom. Revisit the rental-price assumptions.

## Link to the depreciation thesis

The Cummings argument and our toy model are in [diary/2026-12.md](../diary/2026-12.md) (entries of 17 Dec). Nvidia owning the chips moves the depreciation risk the toy studies from neoclouds to Nvidia. Planned follow-up: add an "Nvidia as owner" case to the toy once the accounting is known. The toy code is in a temporary folder and is not yet in the repo.

## Sources

- [Huang's prepared statement, 10 Dec 2026 (PDF copy)](https://winbuzzer.com/wp-content/uploads/2026/12/jensen-huang-house-intel-cmte-opening-statement.pdf); also reported at [PBS](https://pbs.org/newshour/politics/read-nvidia-ceo-jensen-huangs-full-prepared-statement-for-closed-door-session-with-lawmakers)
- [Bloomberg, 17 Dec 2026, "Nvidia Proposes New Revenue-Sharing Terms to Cloud Providers"](https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers) (paywalled; headline only)
- [Khaleej Times](https://www.khaleejtimes.com/business/nvidia-trades-chip-sales-for-rentals-taking-on-risks-of-aging-hardware); [Crypto Briefing](https://cryptobriefing.com/nvidia-details-hardware-leasing-business-model/); [Longbridge](https://longbridge.com/en/news/309110023)
- Nvidia Form 10-Q for the quarter ended 25 Oct 2026, accession 0001045810-26-000101
- CoreWeave Q3 2026 results pack and 10-Q (`crwv/quarterly/`)
