# Data Staleness Table

**Last updated: 2026-12-15**

This table tracks how current each covered company's data is, based on the latest quarterly/period document present in its `quarterly/` or `financials/` directory. Regenerate periodically (suggest monthly, or before any cross-portfolio review) by checking the latest filename/period in each ticker folder against the current date.

Sorted most stale → most current as of the last-updated date above.

**Held?** = whether this is an active position, as distinct from a name we merely research/watch. Confirmed / updated by the user as of **2026-09-18** (interest open): **held** = AAPL, AMAT, AMZN, ASML, AVGO, CLOUDFLARE/NET, CRWV, CSCO, DDOG, DRO, ENR.DE, GLW, GOOG, GTLB, HOOD, INTC, KLIC, MSFT, NVDA, PH, RKLB, RYCEY, SMCI, SPCE, TSLA, TT; **not held (watchlist)** = MNTN, DUK, CAT, CVCO, LASE. Sep 2026 additions / explicit confirms vs 2026-09-12 list: **AVGO, NVDA, AAPL, PH**. Prior held names (CSCO, GLW, CLOUDFLARE/NET, DRO, AMZN, SPCE, etc.) retained — user said *add*, not replace. `aapl/` folder created 2026-11-03 (FQ4 FY26 delta note; no full thesis doc yet) (AVGO added 2026-09-28; **NVDA** added 2026-10-02).

**Update 2026-11-24:** MU, LLY and CAT are now held, and NVDA was added to; the 18 Sep list above is out of date for them. **Position sizes are deliberately not recorded in this repo** (decided 2026-11-24): held flags only.


| Ticker | Company | Held? | Latest Period on File | Source Doc | Staleness |
|--------|---------|-------|------------------------|------------|-----------|
| **NVDA** | NVIDIA | Yes | FY2027 Q2 (7/26/2026) | `nvda/quarterly/2026_Q2_summary.txt` / `2026_Q2_10q.htm` | ✅ Fresh — first-pass Oct 2026; Q2 rev $96.2B; Q3 guide $108B; next print ~Nov 18, 2026 |
| **AVGO** | Broadcom | Yes | FY2026 Q4 (11/1/2026) | `avgo/quarterly/2026_Q4_summary.txt` / `2026_12_post_print_delta.md` (8-K 9 Dec; 10-K not yet filed) | ✅ Fresh — light post-print update 10 Dec 2026; Q4 rev $35.4B, AI semi $22.3B; Q1 FY27 guide $38.7B; analysis docs still Sep first pass |
| **MRNA** | Moderna | No (watchlist / interest) | Q3 2026 (9/30/2026) | `analysis/2026_11_q3_delta_analysis.md`; 8-K 6 Nov | ✅ Fresh — Q3 rev $1.3B (+29%); FY26 growth guide 15–25%; YE cash $8.1–8.3B; INT Ph3 at ESMO |
| **MU** | Micron | Yes (from 2026-11-24) | FY2026 (9/3/2026) | `mu/quarterly/2026_FY_10k.htm` (+ facts TSV and ratio inputs) | ✅ Fresh — first pass 23 Nov 2026; FY26 rev $133.2B, net income $85.0B, P/E ~9.5; next print FQ1 FY27 (date not checked) |
| **SNDK** | Sandisk | No (watchlist / interest) | FQ1 FY2027 (10/2/2026) | `sndk/quarterly/2027_Q1_10q.htm`, `2026_FY_10k.htm` (+ facts TSV and ratio inputs) | ✅ Fresh — first pass 23 Nov 2026; FQ1 rev $11.0B, GM 85%, net income $8.1B; 8-for-1 split 20 Nov (share counts scaled); next print FQ2 FY27 (date not checked) |
| **LLY** | Eli Lilly | Yes (from 2026-11-24) | Q3 2026 (9/30/2026) | `lly/quarterly/2026_Q3_10q.htm` (+ facts TSV and ratio inputs) | ✅ Data fresh, first pass only — Q3 rev $24.4B (+39%); P/E ~46–48; debt $49.5B; leases/obligations need the 10-K |
| **LASE** | Laser Photonics | No (watchlist) | Q3 2026 (9/30/2026) | `analysis/2026_11_q3_delta_analysis.md`; 10-Q 12 Nov | ✅ Fresh — Q3 GM −39.2% vs 18% target; going concern; Nasdaq bid deadline 19 Apr 2027; AVOID unchanged |
| **RYCEY** | Rolls-Royce | Yes | H1 2026 (30 Jul 2026) | `quarterly/2026_H1_results.txt` | ✅ Fresh — H1 2026 results; FY26 guidance raised |
| **MSFT** | Microsoft | Yes | FY2027 Q1 (9/30/2026) | `msft/analysis/2026_10_delta_analysis.md` (8-K; 10-Q not yet reconciled) | ✅ Fresh — FY27 Q1 printed 28 Oct 2026 |
| **MNTN** | MNTN | No (watchlist) | 2025 Q2 | `2025_Q2_presentation.md` | ⚠️ Very stale |
| **SPCE** | Virgin Galactic | Yes | Q3 2026 (9/30/2026) | `analysis/2026_11_q3_delta_analysis.md`; `quarterly/2026_Q3_figures.md` | ✅ Fresh — liquidity $184M; Q4 FCF guide −$80–90M; $250M ATM filed 12 Nov; going concern |
| **DUK** | Duke Energy | No (watchlist) | 2025 Q2 | `2025_Q2_transcript.txt` | ⚠️ Very stale |
| **FLR** | Fluor | — | 2025 Q2 | `2025_Q2_presentation.txt` | ⚠️ Very stale |
| **CAT** | Caterpillar | Yes (from 2026-11-24) | Q3 2026 (9/30/2026) | `cat/quarterly/2026_Q3_10q.htm` (+ facts TSV and ratio inputs); `analysis/2026_11_24_debt_and_obligations_check.md` | ✅ Data fresh, analysis docs stale (Oct 2025) — 10-Q to 30 Sep 2026; P/E ~21.2, P/S ~3.2; about $45bn debt, mostly the finance arm |
| **CVCO** | Cavco Industries | No (watchlist) | FY2026 Q2 (~Sep 2025) | `2025_Q2_transcript.txt` | ⚠️ Very stale |
| **AAPL** | Apple | Yes | FY2026 Q4 (9/26/2026) | `aapl/analysis/2026_11_delta_analysis.md` (8-K Ex 99.1; 10-K not yet reconciled) | ✅ Fresh — FQ4 printed 2 Nov 2026; rev $114.5B (+12%), iPhone +17.5%, FY FCF ~$136B; no thesis doc yet |
| **AMZN** | Amazon | Yes | Q3 2026 (9/30/2026) | `amzn/quarterly/2026_Q3_10q.htm` (+ facts TSV and ratio inputs); `amzn/analysis/2026_12_02_debt_and_obligations_check.md` | ✅ Data fresh, analysis docs stale (Jan 2026 + Sep/Oct deltas) — Q3 printed 29 Oct; AWS +39%, OI $28.1B; long-term debt $180.9B (from $68.8B at Dec); P/E ~21, P/S ~3.6 |
| **DASH** | DoorDash | — | 2025 Q3 | `2025_Q3_press_release.md` | Stale |
| **DRO** | DroneShield | Yes | 1H 2026 (30 Jun 2026) | `quarterly/2026_H1_4d_notes.md` | Fresh |
| **LYB** | LyondellBasell | — | 2025 Q3 | `2025_Q3_press_release.txt` | Stale |
| **NEE** | NextEra Energy | — | 2025 Q3 | `2025_Q3_presentation.md` | Stale |
| **ADBE** | Adobe | — | FY2025 Q3 (~Aug 2025) | `2025_Q3_earnings_call_transcript.txt` | Stale |
| **CBT** | Cabot | — | FY2025 Q4 (~Sep 2025) | `2025_Q4_press_release.md` | Stale |
| **JCI** | Johnson Controls | — | FY2025 Q4 (~Sep 2025) | `2025_Q4_earnings_summary.md` | Stale |
| **EMR** | Emerson | — | FY2025 Q4 (~Sep 2025) | `2025_Q4_earnings_summary.md` | Stale |
| **ASML** | ASML | Yes | 2026 Q1 | `2026_Q1_earnings_transcript.txt` | Recent |
| **CRWV** | CoreWeave | Yes | 2026 Q3 | `2026_Q3_10q.htm` (filed 12 Nov 2026; facts and ratio inputs saved) | Current |
| **DDOG** | Datadog | Yes | Q3 2026 (9/30/2026) | `ddog/analysis/2026_11_delta_analysis.md` (8-K Ex 99.1; 10-Q filed 4 Nov, not yet reconciled) | ✅ Fresh — Q3 printed 4 Nov 2026; rev $1.197B (+35%), non-GAAP EPS $0.81; Q4 guide ~flat seq → −14% tape |
| **ENR.DE** | Siemens Energy | Yes | FY2026 Q4 (9/30/2026) | `quarterly/2026_Q4_earnings_release.txt`; `analysis/2026_11_delta_analysis.md` | ✅ Fresh — FY26 printed 11 Nov 2026 (preliminary; Annual Report due ~early Dec); rev €44.2bn (+15.5% comp.), margin before SI 12.4%, FCF pre tax €8.8bn, backlog €164bn; FY27 guide 14–16% / 14–16%; README and May thesis still dated May |
| **GRRR** | Gorilla Technology | — | 2026 Q1 | `2026_Q1_earnings_call.txt` | Recent |
| **HOOD** | Robinhood | Yes | Q3 2026 (9/30/2026) + Nov 2026 operating data | `hood/analysis/2026_12_15_fy2026_reassessment.md` | ✅ Fresh: FY2026 renew-or-exit reassessment 2026-12-15 (RENEW, no upgrade) |
| **IBM** | IBM | — | 2026 Q1 | `2026_Q1_earnings_call.txt` | Recent |
| **PLAB** | Photronics | — | FY2026 Q1 | `2026_Q1_earnings_call_transcript.txt` | Recent |
| **RKLB** | Rocket Lab | Yes | Q3 2026 (9/30/2026) | `analysis/2026_11_q3_delta_analysis.md`; 8-K 9 Nov | ✅ Fresh — Q3 rev $267.8M (+73%); backlog $3.57B; Q4 guide $270–290M; Neutron NET 2027 |
| **TT** | Trane Technologies | Yes | Q3 2026 (9/30/2026) | `tt/analysis/2026_10_delta_analysis.md` (8-K Ex 99.1; 10-Q filed 29 Oct, not yet reconciled) | ✅ Fresh — Q3 printed 29 Oct 2026; backlog $12.5B; FY rev guide raised |
| **NET** | Cloudflare (`cloudflare/`) | Yes | Q3 2026 (9/30/2026) | `cloudflare/analysis/2026_11_delta_analysis.md` (8-K Ex 99.1; 10-Q filed 5 Nov, not yet reconciled) | ✅ Fresh — Q3 printed 5 Nov 2026; rev $782.5M (+39%); Current RPO +37% y/y; FY26 rev guide ~$2.963B |
| **AMAT** | Applied Materials | Yes | FY2026 Q4 (10/25/2026) | `analysis/2026_11_q4_fy26_delta_analysis.md`; `quarterly/2026_Q4_figures.md` | ✅ Fresh — Q4 rev $10.41B (+53%); Q1 guide $11.1B; Besi stake to ~20% |
| **GLW** | Corning | Yes | Q3 2026 (9/30/2026) | `glw/analysis/2026_10_delta_analysis.md` (8-K Ex 99; 10-Q filed 29 Oct, not yet reconciled) | ✅ Fresh — Q3 printed 27 Oct 2026; core sales +19% |
| **KLIC** | Kulicke & Soffa | Yes | FY2026 Q4 (10/3/2026) | `analysis/2026_11_q4_fy26_delta_analysis.md`; 8-K 18 Nov, 10-K 19 Nov | ✅ Fresh — Q4 rev $410.3M vs $375M guide; Q1 FY27 guide $410M; backlog $720M; next print ~Feb 2027 |
| **PH** | Parker-Hannifin | Yes | FY2027 Q1 (9/30/2026) | `ph/analysis/2026_11_delta_analysis.md` (8-K Ex 99.1; 10-Q filed 5 Nov, not yet reconciled) | ✅ Fresh — Q1 FY27 printed 5 Nov 2026; net sales $5.99B; organic +11.5%; backlog record $13.7B; adj EPS guide raised to $36.45–37.25 |
| **INTC** | Intel | Yes | Q3 2026 (ended 9/26/26) | `intc/analysis/2026_10_delta_analysis.md` (8-K Ex 99.1; 10-Q not yet reconciled) | ✅ Fresh — Q3 printed 29 Oct 2026; DCAI +78% |
| **GOOG** | Alphabet | Yes | Q3 2026 (ended 9/30/26) | `goog/analysis/2026_10_delta_analysis.md` (8-K; 10-Q not yet reconciled) | Fresh — Q3 printed 28 Oct 2026 |
| **TSLA** | Tesla | Yes | Q3 2026 (ended 9/30/26) | `tsla/analysis/2026_10_delta_analysis.md` (8-K deck + 10-Q filed 2026-10-22) / `financials/2026_06/` | Fresh (Q3 financials folder not yet pulled) |
| **CSCO** | Cisco | Yes | FY2027 Q1 (10/24/2026) | `analysis/2026_11_q1_fy27_delta_analysis.md`; `quarterly/2027_Q1_figures.md` | ✅ Fresh — Q1 rev $18.5B (+24%); FY27 guide raised to $74.8–75.8B; AI $9B hyperscaler |
| **GTLB** | GitLab | Yes | FY2026 Q4 (~Jan 2026 FYE) | `2026_Q4_earnings_call.txt` | Fresh |
| **SMCI** | Super Micro Computer | Yes | FY2027 / Q1 (to 30 Sep 2026) | 10-Q (6 Nov) reconciled; `analysis/2026_12_15_thesis_revalidation.md` | ✅ Fresh: thesis revalidation 2026-12-15 (WEAKENED; 10-Q confirms 44% customer) |

## Notes

- **2026-12-15 (morning UK):** Coord #10 done. **HOOD** FY2026 reassessment: RENEW the hold into 2027 without upgrading conviction (scoring sheet 5/6; price $66.95, about 3% above the TODO.md technical stop). **SMCI** revalidation: thesis WEAKENED; Q1 FY27 10-Q confirms one customer at 44.0% of sales and 49.0%/16.8% of receivables, about 0.8 pts of GM was tariff refunds, authorised-share increase to 1.75bn proposed for 4 Feb 2027.
- **2026-11-23:** Post-print delta notes filed for KLIC (FQ4 FY26, 18 Nov), MRNA (Q3, 6 Nov), LASE (Q3 10-Q, 12 Nov), RKLB (Q3, 9 Nov), AMAT (FQ4 FY26, 12 Nov), CSCO (FQ1 FY27, 12 Nov) and SPCE (Q3, 12 Nov), all as `analysis/2026_11_*_delta_analysis.md`. Light notes from 8-K/10-Q/press release; no call transcripts reviewed.
- **2026-11-11 (evening UK):** **ENR.DE** FY2026 / Q4 FY26 printed 11 Nov 07:00 CET. Official pack filed in `enr.de/quarterly/2026_Q4_*` (earnings release, analyst presentation, company-compiled consensus, 30 Sep pre-close transcript) plus the Q1–Q3 FY26 earnings releases the repo was missing. Notes: `enr.de/analysis/2026_11_q4_fy26_results_summary.md`, `enr.de/analysis/2026_11_delta_analysis.md`. Record year; FY27 net income guide (~€5bn) below the pre-results consensus (€5.53bn); Q4 firm Gas orders only ~2 GW. No analyst-call transcript on IR yet; Annual Report 2026 not yet out. README and the `2026_05_*` thesis/valuation carry pointer banners only, and a rewrite is recommended.
- **2026-11-06:** **PH** FY27 Q1 and **NET** Q3 printed **5 Nov 2026** (8-Ks: PH accession 0000076334-26-000170 Ex 99.1; NET 0001477333-26-000060 Ex 99.1). Delta notes: `ph/analysis/2026_11_delta_analysis.md`, `cloudflare/analysis/2026_11_delta_analysis.md`. Form 10-Qs filed same day (**0000076334-26-000172**, **0001477333-26-000061**) — **not reconciled** in those notes. **MRNA** Q3 print watch unchanged (~6 Nov). **LASE** still 12 Nov BMO.
- **2026-11-05 (morning UK):** **DDOG** Q3 printed 4 Nov (8-K accession 0001628280-26-069792): rev $1.197B (+35%), non-GAAP OI $334M (28% margin), non-GAAP EPS $0.81; Q4 rev guide $1.19–1.20B (~flat sequential) → stock −14.4% to $188.72. Note: `ddog/analysis/2026_11_delta_analysis.md`. **PH** (FY27 Q1, BMO / call ~16:00 UK) and **NET** (Q3 after close) — no Item 2.02 yet as of ~09:45 UK (both filed later 5 Nov; see **2026-11-06** line). **MRNA** Q3 still expected ~**6 Nov** (FMP; no 8-K). **LASE** still 12 Nov BMO.
- **2026-11-04 (morning UK):** **SMCI** Q1 FY27 printed 3 Nov: rev $19.95B (+298%), GM 12.7%, non-GAAP EPS $1.81, OCF −$434M (helped by +$3.1B customer advances), FY27 guide raised to $72–82B. CFO said one customer was **44%** of Q1 revenue (FY26: 28.1%), which meets conditional trim trigger (a) from the 25 Sep audit pending 10-Q. Note: `smci/analysis/2026_11_04_Q1FY27_delta.md`. Next: **DDOG** today BMO (call 13:00 UK), **PH** + **NET** 5 Nov.
- **2026-11-03 (morning UK):** **AAPL** FQ4 FY26 printed 2 Nov; first `aapl/` file added (`aapl/analysis/2026_11_delta_analysis.md`, from 8-K Ex 99.1). Rev $114.5B (+12%), GM 47.9% incl. ~1pt tariff refunds, EPS $2.10 (+14%). Next: **SMCI** tonight (3 Nov, call 22:00 UK).
- **2026-11-02 (morning UK):** No new prints since 30 Oct (EDGAR checked: no Item 2.02 8-Ks for AAPL, NET, SMCI, DDOG, CRWV, RKLB, SPCE, PH, CSCO, AMAT or LASE). Confirmed dates: **AAPL** FQ4 FY26 today, 2 Nov (21:30 UK time); **SMCI** FY27 Q1 3 Nov (22:00 UK); **DDOG** 4 Nov BMO (call 13:00 UK); **PH** FY27 Q1 5 Nov BMO (call 16:00 UK); **NET** 5 Nov after close; **RKLB** 9 Nov after close; **CRWV** 10 Nov (call 22:00 UK); **ENR.DE** 11 Nov 07:00 CET; **LASE** 12 Nov BMO (call 13:00 UK); **AMAT**, **CSCO** and **SPCE** 12 Nov after close. LASE pre-print governance note added (`lase/analysis/2026_11_pre_q3_update.md`).

- **2026-10-30:** Q3 2026 post-print delta notes added for **INTC** (29 Oct), **AMZN** (29 Oct), **GLW** (27 Oct) and **TT** (29 Oct), all from 8-K Ex 99.1 with 10-Qs not yet reconciled. Not yet printed: **AAPL** FQ4 FY26 confirmed **2 Nov 2026** (still no `aapl/` folder), **NET** Q3 confirmed **5 Nov 2026**, **SMCI** FY27 Q1 call **3 Nov 2026** (8-K preliminary on 20 Oct: revenue $18.5–19.5B vs $14.5–15.5B guide, GM 12.0–12.5%).
- **2026-10-15:** **DRO** got a mid-October FY26 committed-revenue stamp (A$261M, at the midpoint of guidance; `dro/analysis/2026_10_15_committed_revenue_update.md`). No Q3 Appendix 4C is coming: ASX confirmed on 18 May 2026 that DroneShield no longer has to lodge quarterly 4Cs (last one was 1Q2026, 22 Apr). It now reports half- and full-year only, so the period stays 1H 2026 until FY2026 results (~Feb 2027).
- **2026-10-02:** Added **NVDA** (NVIDIA) first-pass folder — **held**; FY2027 Q2 (period 7/26/2026) SEC 10-Q + Aug 26 earnings; THINKING_FRAMEWORK scorecard in `nvda/analysis/2026_10_scorecard.md`; stance **HOLD**; post–Q3 delta placeholder only.
- **2026-09-28:** Added **AVGO** (Broadcom) first-pass research folder — **held**; FY2026 Q3 (period 8/2/2026) SEC 10-Q + Sep 2 earnings PR; THINKING_FRAMEWORK thesis in `avgo/analysis/2026_09_investment_thesis.md`; stance **HOLD**.
- **2026-09-25:** SMCI risk audit & thesis invalidation check (`smci/analysis/2026_09_25_risk_audit.md`) vs FY2026 Ex. 99.1 / 10-K. Verdict: **WATCH (customer-concentration pillar wobbling)**; hard invalidation not met. Period financials now FY2026/Q4; Q3 call retained.
- **2026-09-23:** Added **MRNA** (Moderna) first-pass research folder — biotech expansion; watchlist/interest (not held). Q2 2026 financials + Aug 19 INTerpath-001 Ph3 win noted.

- **RKLB** refreshed 2026-09-16: Q2 2026 10-Q/PR financials, Sep Iridium ATM financing, Electron cadence, Neutron schedule, GAO MTN protest, IMM Apex; see `rklb/analysis/2026_09_delta_analysis.md`.
- Several tickers (ADBE, CSCO, GTLB, EMR, JCI, PH, MSFT, CVCO, AMAT, KLIC, PLAB) run non-calendar fiscal years, so "Q#" labels don't map directly to calendar quarters — staleness above is a rough proxy, not exact days-since-filing.
- **GOOG** and **TSLA** were refreshed on 2026-09-12 (10-Q + FMP-sourced financials for Q2 2026, period ended 6/30/26). They still only have the raw filing + `financials/` — no `analysis/` documents yet (market, competitive, thesis, etc. per the standard 7-doc workflow). GOOG's Q2 2026 income statement carries a ~$98B non-cash "other income" item that skews TTM net margin/P/E in `financials/2026_06/yahoo_stats.md` — verify against the 10-Q MD&A before using in valuation. FMP rejected the `GOOG` ticker directly; `GOOGL` was used instead (economically equivalent for fundamentals).
- **NET/Cloudflare** now uses single `cloudflare/` folder (Q1 2026 latest; Q4 2025 historical materials preserved under `analysis/2025_12_*` and `financials/2025_12/`). The legacy `net/` folder was removed 2026-09-13.
- **Held? column**: populated from the user's confirmed holdings list (2026-09-18; additive update vs 2026-09-12). Ask before assuming a ticker not on that list is or isn't an active position.
- **Refresh priority among held names** (staleness-ranked): All major held names now current to Q2 2026. GOOG/TSLA refreshed 2026-09-12. NET refreshed Q1 2026. DRO refreshed 2026-09-13 (1H 2026). RYCEY/MSFT refreshed 2026-09-14. SPCE/AMZN refreshed 2026-09-14.


- **2026-09-18 holdings update:** User confirmed invested interest open for TSLA, AVGO, CRWV, ASML, PH, HOOD, GOOG, DDOG, KLIC, AMAT, RKLB, GTLB, SMCI, TT, RYCEY, NVDA, plus INTC, ENR.DE, MSFT, AAPL (and retained prior held names). **AAPL** still not covered as a top-level folder — add when researched.

## How to regenerate

For each ticker folder, find the most recent file in `quarterly/` matching `YYYY_Q#_*` (or the latest dated subfolder in `financials/` if `quarterly/` is empty/sparse), compare its period to the current date, and re-rank from most to least stale.
