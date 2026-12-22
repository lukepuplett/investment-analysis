# NVIDIA Corporation (NVDA)

**Held?** Yes — confirmed held interest **2026-09-18** (Luke).  
**Last refresh:** 2026-10-02 (financials and BLUF below are still Q2 FY2027; the business-model section added **2026-12-22** is the only newer content and has not been folded into the BLUF)  
**Price context:** ~**$228** (9/30/2026 close, portfolio mark); ~**$5.5T** market cap at ~24.3B diluted shares (Q2 FY2027 10-Q).

## BLUF

**HOLD core AI-compute sleeve — add on guide-preserving drawdowns; trim if November print breaks growth/margin trajectory or capex sustainability thesis.**

NVIDIA remains the dominant **AI compute bottleneck** (GPUs, networking, CPUs, full-stack “AI factory”) with record Q2 FY2027 results: **$96.2B** revenue (+106% YoY), **75.0%** GAAP gross margin, **$21.3B** quarterly free cash flow, and Q3 guide **$108.0B ±2%** with **no Data Center compute revenue from China** assumed. Management frames **~70% FY2028 revenue growth** (supply-constrained) and supply tight through **FY2028**.

**Layer 2–3 tension:** Luke’s **a16z/BofA chart (9/30/2026)** shows **hyperscaler 12M forward FCF** collapsing toward **~−$25B** while **semiconductor aggregate FCF** surged to **~$425B** — scrutinise **capex sustainability** even when NVDA beats. Customer **ASIC** programs (AVGO, GOOG, etc.) and **export controls** are the main capture leaks.

**Stance:** **HOLD**; see [`analysis/2026_10_scorecard.md`](analysis/2026_10_scorecard.md) for ADD/TRIM rules and November open questions.

## Why it matters now

| Theme | Take |
|-------|------|
| Data Center / AI factory | **$89.0B** Q2 DC revenue (+117% YoY); Vera Rubin ramp from Q3 |
| Hyperscale vs ACIE | Hyperscale **~$49B** (+13% seq); ACIE **~$40B** (+25% seq) — call 8/26/2026 |
| Supply / commitments | **~$279B** supply commitments (10-Q, Jul 2026) |
| Returns | **~$26B** returned in Q2 (repurchase + dividend) |
| Macro watch | Hyperscaler **forward FCF** vs **semi FCF** crossover — `diary/2026-09.md` |

## New business model: renting chips, not selling them (reported Dec 2026)

**Status: press reports only, terms still being worked out. Nothing here is from an Nvidia filing; read it as a flag to monitor, not a model input.**

**What is reported**

- Nvidia would **keep ownership of servers** placed with regional cloud providers **outside the US**; the providers operate them and share the GPU rental revenue. Vera Rubin would be offered to overseas clouds **only** on these terms. ([Khaleej Times](https://www.khaleejtimes.com/business/nvidia-trades-chip-sales-for-rentals-taking-on-risks-of-aging-hardware), [Crypto Briefing](https://cryptobriefing.com/nvidia-details-hardware-leasing-business-model/))
- Reported split (one source, search summary only, not seen in a full article): Nvidia keeps roughly the **first $5 per GPU-hour**, the cloud provider keeps revenue above that up to about **$8**, and anything beyond is shared. ([Longbridge](https://longbridge.com/en/news/309110023); Bloomberg headline of 17 Dec, paywalled: [link](https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers))
- **Exempt:** the large US clouds (Microsoft, Oracle, Google, SpaceX, Amazon) keep buying as now. Nvidia is reportedly also looking at some US deployments.
- **Stated reason:** export control and chip smuggling; Jensen Huang said it gives visibility of where every system is and who uses it. Patrick Moorhead (Moor Insights) says control, not recurring revenue, is the real driver.
- **Date unclear:** one source says it was announced on 12 Dec 2026, which is a Saturday; the Bloomberg piece is dated 17 Dec. Do not rely on either.

**Why it matters (our reading, not reported)**

1. **Revenue shape.** A one-off sale becomes a recurring, usage-linked stream, and the revenue per chip is only recognised over years. Check how Nvidia will account for it (lease or service revenue) before comparing growth with past quarters.
2. **Nvidia takes the depreciation.** The chip-life and replacement-cost risk that sits with neoclouds today would sit on Nvidia's balance sheet. This is the Cummings depreciation question turned on Nvidia itself. See the toy model and scenarios in [`diary/2026-12.md`](../diary/2026-12.md) (entry "Claude (asked by Luke): toy model of the Cummings depreciation thesis"), especially book life longer than economic life, and replacement cost with rising chip prices.
3. **Capital intensity and cash conversion.** Nvidia's capex and working capital would rise as it funds hardware it used to sell. Reported cash of about $97.7B and about $44B of free cash flow last quarter (press figure, unverified; our README has $21.3B for Q2) give it room, but this is a change in the free-cash-flow story.
4. **Circularity.** Nvidia would be supplier, owner and revenue partner of the same buyers. This sharpens the existing circular-financing concern.
5. **Neocloud credit.** If Nvidia owns the chips, smaller clouds borrow less to buy them. That eases their debt service and moves the risk to Nvidia. Relevant to CRWV and similar names.
6. **Hyperscalers are untouched for now.** The exempt group is where most revenue comes from, so the near-term numbers should change little; the signal is about where the model goes next.

**Open questions to work through (not yet answered)**

- How much of Data Center revenue could move from sales to rentals, and over what time?
- Accounting: is the hardware an operating lease, finance lease, or service arrangement, and what depreciation life will Nvidia use for Vera Rubin?
- What is the true first-$5 per hour yield against the cost of a Vera Rubin system, i.e. the payback? (Needs the system cost; we do not have it.)
- If the rental price of GPUs keeps rising (diary, 16 Dec), who gains: Nvidia as owner, or the cloud partner above the $5 line?
- What happens to the resale value of older hardware, given annual product launches?
- Does the model spread to US customers, and would any large buyer prefer to rent?

## Near-term catalysts

1. **Q3 FY2027 earnings ~2026-11-18** (FMP est.; not company-confirmed) vs **$108B** guide  
2. Vera Rubin mix (~**20%** of DC in Q3 — call) and GM path to **71–72%** Q4 trough  
3. Hyperscaler capex prints (AMZN, GOOG, META, MSFT, ORCL) vs **~$1.3T** 2027 narrative  
4. China / export-control headlines  
5. Memory/HBM pricing and TSMC CoWoS allocation commentary  

## Key risks

- Hyperscaler **capex / forward FCF** sustainability (see diary chart)  
- **Rental model (Dec 2026, reported):** depreciation, capital intensity and resale-value risk could move onto Nvidia's balance sheet; see the section above  
- **Customer concentration** and **custom ASIC** substitution  
- **China / export controls** (China DC compute excluded from outlook)  
- **Supply chain:** TSMC CoWoS, HBM, memory inflation  
- **Valuation & duration** — multiple vs peak-cycle earnings  

## Recommendation summary

| Item | |
|------|--|
| Stance | **HOLD** (held) |
| Add | Weakness if **Q3 guide trajectory** and FY28 prelim intact |
| Trim | November miss, GM breakdown, or capex/ASIC red flags |
| Peers | AVGO, AMD, MRVL, ASML, SMCI |

## Revenue mechanics (jargon → money)

```
Q2 FY2027 revenue: $96.2B
├── Data Center ($89.0B, ~93%)
│   ├── Hyperscale (~$48.7B) — Blackwell capacity online
│   └── ACIE (~$40.3B) — NeoCloud, enterprise, sovereign
├── Edge / other platforms (~$7.2B edge computing, call)
└── Graphics (~$7.9B reportable segment)

Cash: FCF $21.3B (Q2); $69.9B (1H FY27, company definition)
```

| Driver | Q2 FY2027 | Mechanism |
|--------|----------:|-----------|
| Blackwell / DC GPUs | DC $89B | Training + inference capacity shipments |
| Networking (Spectrum-X) | Record seq (+18%) | AI cluster scale-out |
| Vera CPU | TTM >$5B (call) | Agentic AI CPU attach |
| NeoCloud / sovereign | ACIE +138% YoY | Capacity + financing structures |

## Sources (primary)

- Form 10-Q Q2 FY2027: [`quarterly/2026_Q2_10q.htm`](quarterly/2026_Q2_10q.htm)  
- Earnings PR / CFO commentary: [`quarterly/2026_Q2_press_release.htm`](quarterly/2026_Q2_press_release.htm)  
- Summary: [`quarterly/2026_Q2_summary.txt`](quarterly/2026_Q2_summary.txt)  
- Call transcript: [`quarterly/2026_Q2_earnings_call.txt`](quarterly/2026_Q2_earnings_call.txt)  

## Analysis status

- [x] First-pass README + financials (Oct 2026)  
- [x] `analysis/2026_10_*` — thesis, financial, competitive, risk, valuation, **scorecard**  
- [ ] **Post–Q3 FY2027 delta** — placeholder only: [`analysis/2026_11_delta_analysis_PLACEHOLDER.md`](analysis/2026_11_delta_analysis_PLACEHOLDER.md)  
- [ ] **Rental-model analysis** — confirm terms from a primary source (Nvidia statement or filing), then model accounting, payback and the effect on free cash flow  
- [ ] Monitoring schedule (future)

## Executive summary pointers

- Thesis: [`analysis/2026_10_investment_thesis.md`](analysis/2026_10_investment_thesis.md)  
- Scorecard (THINKING_FRAMEWORK checklist): [`analysis/2026_10_scorecard.md`](analysis/2026_10_scorecard.md)
