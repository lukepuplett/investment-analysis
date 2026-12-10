# Broadcom Inc. (AVGO)

**Held?** Yes — confirmed held interest **2026-09-18** (Luke).  
**Last refresh:** 2026-12-10 (Q4 FY26 post-print update incl. earnings call; see `quarterly/2026_12_post_print_delta.md`)  
**Price context:** ~$353 (25 Sep 2026); ~$1.7T market cap; 52-week ~$290–$495 (market data).

## Post-print update (10 Dec 2026, Q4 FY2026 — 8-K/Ex. 99.1 and earnings call)

Q4 revenue **$35.4B** (+97%; guide ~$34.8B), AI semi **$22.3B** (+245%; guide ~$21.7B), non-GAAP EPS **$3.91**, FCF **$13.3B** (38% of revenue, down from 46%). Q1 FY27 guide: revenue **~$38.7B**, AI semi **~$26.0B**, non-GAAP op margin ~66%. Dividend +11% to $0.72; new $20B buyback. Watch: GAAP gross margin 67.7% (Q3 69.1%) and working capital (receivables $19.9B). Thesis intact. Details: `quarterly/2026_12_post_print_delta.md`, `financials/2026_Q4/`. The sections below are the Sep first pass and are not refreshed.

**Earnings call (9 Dec 2026):** FY27 AI revenue guide raised to **$125B** (from $115B); 4 custom-XPU customers in volume in FY27 (3 in FY26), "at least five" XPUs for 4 customers in FY28; demand "continues to exceed our ability to supply". Non-GAAP gross margin 73% falling to ~71% in Q1 on XPU memory content, operating margin held at ~66%. FY28 targets ($230B AI revenue, $30 EPS) **not reaffirmed** ("I'm not answering that question"). **New:** vendor financing to two customers (Anthropic named) and residual value guarantees on leased equipment, exposure **$1.5B** at 1 Nov 2026 rising to **~$50B** by end FY27 (company: contingent, payout "de minimis"). Receivables not discussed; 10-K, consensus and stock reaction not yet checked.

### Vendor-financing risk: how it could trip (added 10 Dec 2026)

Terms are not yet known (lease lengths, guaranteed values, triggers, the second customer); read the 10-K guarantee footnote first. The plausible chain:

1. **A lab's funding tightens** — revenue growth disappoints, a round comes in smaller or lower, or the IPO window shuts (the call tied Anthropic's financing to its IPO).
2. **It cuts back or misses lease payments** — returns racks early, renegotiates or defaults on equipment a financier leased to it and Broadcom guaranteed.
3. **The financier repossesses and sells into a thin market** — custom XPUs are built for one customer's software and models, so unlike Nvidia GPUs there is little second-hand demand, and annual chip generations push resale values down further.
4. **The financier claims the shortfall from Broadcom** — sale price below the guaranteed value; the contingent exposure becomes a real charge.
5. **Direct loans and leases to the same customer go bad** — credit losses, plus receivables stretching or written down.

The risks are correlated, not independent: one funding squeeze at one or two labs cuts orders, slows collections and triggers guarantees at once, and the exposure scales from $1.5B to ~$50B over FY27. Slower variant with no default: cheaper compute or a better chip makes the racks obsolete before leases end, and residual values fall anyway.

Watch: 10-K guarantee/financing footnotes; receivables by customer; Anthropic IPO progress and funding; secondary-market pricing for leased AI racks; any change in the $50B exposure guide.

*10 Dec 2026:* first sign of step 1 — Nscale reportedly paused an Anthropic data centre in West Virginia over "financing challenges", and Musk said non-investment-grade AI companies have "little hope" of raising debt (confirmed by Nscale's statement; diary, 10 Dec). Note the shape: the squeeze is hitting the neocloud builder, not Anthropic directly, and the fix being sought is a vendor (Nvidia) guarantee, which is the same kind of exposure Broadcom is taking on.

## BLUF

**HOLD core — add on AI-scare pullbacks; trim only if customer-concentration + multiple re-rate together.**

Broadcom sits on the **AI data-center bottleneck stack**: custom AI accelerators (hyperscaler ASICs) plus merchant **networking silicon** (Tomahawk/Jericho class switches), with **VMware** providing recurring infrastructure-software cash flow post-acquisition. Q3 FY2026 (ended 2 Aug 2026) was a record: **$29.6B** revenue (+86% YoY), **$13.7B** FCF (~46% of revenue), and **~$16.7B** AI semiconductor revenue (+221% YoY). Q4 guide **~$34.8B** revenue with AI semi outlook **~$21.7B**.

The stock trades **far below the 2026 peak (~$495)** despite earnings power that management and sell-side frame as still accelerating — classic **Layer 3** tension: fundamentals (Layer 1) and capture (Layer 2) look strong, but **hyperscaler concentration**, **China/export noise**, and **“already priced AI”** episodes create drawdowns.

**Stance for Luke (held):** **HOLD** the strategic AI-infrastructure sleeve weight; **add** on dislocations that leave Sep-2026 AI revenue trajectory intact (e.g. post-earnings selloffs without guide cuts); **trim** only if valuation re-expands toward prior highs *without* upward revision to AI/custom backlog, or if top-customer mix breaches red-flag thresholds (see risk doc).

## Why it matters now

| Theme | Take |
|-------|------|
| Custom AI silicon (XPU/ASIC) | Hyperscaler co-designed accelerators — Q3 AI semi **$16.7B**; Q4 guide **~$21.7B** (+236% YoY) |
| AI networking | Ethernet fabric silicon for AI clusters; named alongside custom XPUs in CEO commentary as “very strong” demand |
| VMware / infra software | **$8.8B** Q3 revenue (+29% YoY); subscription/recurring mix funds semis capex and debt paydown |
| Balance sheet | **~$24B** cash vs **~$57B** long-term debt (MRQ); FCF machine supports dividends (**$0.65/qtr**) and deleveraging |
| Valuation | Price ~flat vs late-2025 on **much higher** earnings — market debating duration/magnitude of AI build-out |

## Near-term catalysts (6–12 months)

1. ~~Q4 FY2026 results~~ — printed 9 Dec 2026; next: **Q1 FY2027** (quarter ends 31 Jan 2027) vs **~$38.7B** guide  
2. Hyperscaler capex / custom ASIC deployment commentary (top customers drive >40–55% of revenue — monitor 10-Q risk disclosures)  
3. VMware Cloud Foundation / subscription renewal cycles and any large deal churn  
4. China / export-control headlines on networking gear (sector volatility Sep 2026)  
5. Debt paydown pace vs FCF (post-VMware acquisition overhang)

## Key risks

- **Customer concentration** — handful of hyperscalers dominate AI semi + networking orders  
- **Custom silicon share loss** if customers insource more or dual-source  
- **Merchant networking competition** (Nvidia Spectrum-X, Marvell, others) in AI fabrics  
- **VMware integration / renewal** — software growth slower than AI semi; churn or pricing pressure  
- **Leverage** — still **~$57B** long-term debt; must keep FCF high through cycles  
- **Multiple compression** — AI trade de-rating can hit AVGO even when guides rise  
- **Vendor financing / residual value guarantees** (added Dec 2026) — contingent exposure to two customers incl. Anthropic, ~$1.5B rising to ~$50B by end FY27; correlated with lab funding conditions (see post-print update above)  

## Recommendation summary

| Item | |
|------|--|
| Stance | **HOLD** (core held position) |
| Add | Weakness on macro/China scares **if** Q4 AI semi trajectory and consolidated guide hold |
| Trim | Re-rating toward prior highs without incremental AI backlog evidence; concentration red flags |
| Peers | NVDA (GPU/networking), MRVL, ANET (systems), CSCO (platform), ASML (upstream) |

## Revenue mechanics (jargon → money)

```
Q3 FY2026 revenue: $29.6B
├── Semiconductor solutions ($20.8B, 70%)
│   ├── AI semiconductor (~$16.7B) — custom XPUs + AI-related networking silicon
│   └── Other semi (broadband, storage, industrial, non-AI networking)
└── Infrastructure software ($8.8B, 30%)
    └── VMware stack + mainframe / security / other enterprise software

Growth engine (2026): AI semi + networking >> VMware steady grower
Cash engine: FCF ~46% of revenue (Q3) → dividend + debt reduction
```

| Driver | Segment | Q3 FY2026 | Mechanism |
|--------|---------|----------:|-----------|
| Custom AI ASICs | Semi | ~$16.7B AI line | Co-design wins → volume ramps with hyperscaler clusters |
| AI networking | Semi | Inside AI + networking commentary | Higher port speeds / cluster scale → more switch ASIC content |
| VMware subscriptions | Software | $8.8B | Renewal + suite attach → recurring margin |
| Non-AI semi | Semi | Balance of semi | Mature franchises; less volatile but not the re-rate driver |

## Sources (primary)

- Q3 FY2026 press release (Exhibit 99.1): SEC 8-K filed 2026-09-02 — `quarterly/2026_Q3_press_release.htm`  
- Form 10-Q fiscal Q3 FY2026 (period 2026-08-02): `quarterly/2026_Q3_10q.htm`  
- XBRL facts export: `quarterly/2026_Q3_10q_facts.json`  

## Sources (Q4 update)

- Q4 FY2026 8-K filed 2026-12-09 (acc. 0001730168-26-000089): `quarterly/2026_Q4_press_release.htm`, `quarterly/2026_Q4_earnings_8k.htm`, `quarterly/2026_Q4_summary.txt`; `financials/2026_Q4/`
- Q4 FY2026 earnings call transcript (9 Dec 2026): [Benzinga](https://www.benzinga.com/content/64020567/broadcom-q4-2026-earnings-call-transcript), [StockAnalysis](https://stockanalysis.com/stocks/avgo/transcripts/742996-q4-2026/)

## Analysis status

- [x] First-pass README + financials (Sep 2026)  
- [x] `analysis/2026_09_*` — thesis, financial, competitive, risk, valuation  
- [x] Light Q4 FY26 post-print delta (Dec 2026)
- [x] Q4 FY26 earnings call read + vendor-financing risk chain (Dec 2026)
- [ ] FY26 10-K: guarantee/financing footnotes, receivables by customer
- [ ] Full 7-doc cycle + monitoring file (future quarter)  
