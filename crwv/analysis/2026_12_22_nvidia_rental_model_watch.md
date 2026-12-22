# CRWV watch: Nvidia's rental model and what it means for CoreWeave — 22 Dec 2026

**Status:** a watch note, not a thesis change. The ownership model is confirmed by Nvidia's CEO; the pricing, accounting and who is covered are not. Prior notes: [2026_12_18_refinancing_watch.md](2026_12_18_refinancing_watch.md), [2026_11_delta_analysis.md](2026_11_delta_analysis.md). Nvidia side: [../../nvda/README.md](../../nvda/README.md) (section "New business model").

## What changed

- **10 Dec 2026, Huang's prepared statement to the House Intelligence Committee:** for **regional cloud providers**, Nvidia will "supply complete, integrated computer systems and retain ownership of them for their entire useful life", and from now offers Vera Rubin to regional cloud providers **only** on this basis. It is framed as export compliance (diversion, Megaspeed). It gives no price or accounting, and does not define "regional". (Copy of the PDF read; third-party host.)
- **Press, unconfirmed:** Nvidia keeps about the first $5 per GPU-hour, the cloud provider keeps revenue above that up to about $8, and anything beyond is shared. The large US clouds (Microsoft, Oracle, Google, SpaceX, Amazon) are reported as exempt. **CoreWeave is not on that reported list**, and nothing we have found says whether it counts as "regional".
- **Nvidia 10-Q (Q3 FY2027, filed 9 Dec, saved at `nvda/quarterly/2026_Q3_10q.htm`):** Nvidia already has $118.0B of maximum gross guarantee exposure ($3.5B land/power/shell for neoclouds, $105.0B SB Energy, $9.5B power and systems) and $32B of cloud service agreements with neoclouds, and says it will take part in a revenue share from neoclouds' third-party customers if criteria are met. CoreWeave is not named in the text we searched.

## What we hold on CoreWeave, and how it reads now

| Item | Figure | Source | Why it matters here |
|---|---:|---|---|
| Q3 capex (cash purchases of PPE) | $9,441m | Q3 pack | |
| Q3 depreciation and amortisation | $1,889m | Q3 release | Capex is about **5.0x** D&A in Q3 (9M: $23,558m vs $4,429m, about 5.3x), the same range as Cummings's 4.5x for the hyperscalers |
| Q3 revenue / GAAP operating income | $3,661m / $207m | Q3 pack | Adjusted EBITDA margin 62%, GAAP operating margin 6%: depreciation is most of the gap |
| Q3 interest expense, net | $846m | Q3 pack | Four times operating income; net loss $709m |
| Revenue backlog | about $132.5B | Q3 release | Take-or-pay contracts (per our README); the rental model does not change these |
| Recourse / non-recourse debt | $41.6B / $5.3B | Q3 pack | |
| Operating lease liabilities | $18.7B | Q3 pack | Largely data centre leases |
| 2032 unsecured notes yield | about 15.4% | 17 Dec | Unsecured stays above 15%; secured DDTL 4.5 at 7.4% implied |
| GPU depreciation life | six years (our README) | README | See the useful-life finding of 15 Oct 2026 |

(Derived: Q3 capex/D&A = 9,441 / 1,889 = 5.0x; 9M = 23,558 / 4,429 = 5.3x. Debt sums are of the current and non-current lines in the Q3 pack.)

## How the rental model could cut for CoreWeave

1. **If CoreWeave is covered and Nvidia owns its newest chips:** CoreWeave borrows less to buy them, so DDTL-type debt and interest could fall, but it also gives up the upside above its share and the GPUs as collateral for secured loans (our README lists GPU inventory as the DDTL collateral). The financing model, "balance sheet for hire", would change.
2. **If CoreWeave is not covered:** it keeps buying, but competes with rivals whose chips are financed by Nvidia's balance sheet. Overseas neoclouds (for example Nebius and Nscale are listed by Nvidia as Vera Rubin cloud partners alongside CoreWeave; neither is in this repo) would have lower funding costs.
3. **Depreciation risk moves.** Our own finding was that economic life tracks Nvidia's software support and could end as a cliff. If Nvidia owns the hardware, that risk sits with Nvidia; if CoreWeave keeps owning, six-year book life is a bet on Nvidia's own support roadmap, and Nvidia has now shown it will hold systems "for their entire useful life" for others.
4. **The "Nvidia backstop" needs rewording.** Our README calls it an equity stake plus an agreement to buy unused capacity. The 10-Q says Nvidia's neocloud cloud commitments take effect only if the neocloud secures financing and capacity is accepted, and that neoclouds can stop providing capacity and sell it elsewhere. I did not find a CoreWeave-specific Nvidia capacity agreement in CoreWeave's own Q3 10-Q on a quick search, so that README description is unverified.
5. **Pricing.** If Nvidia's rental terms set about $5 per GPU-hour as a floor to Nvidia, that is a reference point for what CoreWeave's contracted rate per GPU-hour needs to cover (chip cost, depreciation, interest, power, lease). We do not have CoreWeave's rate per GPU-hour in the filings.

## Open questions (to answer from filings, not press)

- Is CoreWeave a "regional cloud provider" under the model, for its European and UK sites or at all? (Its 10-Q says it leases or licenses data centres in the US, Canada, Europe and the UK.)
- Do the $32B neocloud cloud service agreements or the revenue share involve CoreWeave?
- What depreciation life does CoreWeave state in the 10-Q for GPU servers, and has it changed? (The Q3 10-Q says there were no material changes to significant accounting policies; the life itself is not in the search I ran.)
- Does Nvidia's accounting for owned, rented systems (lease or service revenue, depreciation life) appear in its Q4 FY2027 report?

## Other customers

Among AI cloud and neocloud names, only CoreWeave (`crwv/`) and SpaceX (`spcx/`) have folders here. Nebius, Nscale, Lambda, Crusoe and Oracle have none, and Anthropic's `ant/` folder covers a lab, a renter of compute. Oracle and the labs matter most for the exempt group and the demand side; Nebius and Nscale are the likeliest "regional" cases.

## Next

- Read the 10-Q's lease and depreciation notes for CoreWeave.
- Watch for an Nvidia statement or filing that defines "regional cloud provider" and gives the terms.
- Add an "Nvidia as owner" case to the toy depreciation model once the accounting is known.
