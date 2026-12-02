# AMZN — Debt and obligations check (2 Dec 2026)

Run under the sixth standard table in [AGENTS.md](../../AGENTS.md), with the checks described in [LESSONS_AND_MITIGATIONS.md](../../LESSONS_AND_MITIGATIONS.md). Source: Form 10-Q for the quarter ended 30 Sep 2026, filed 30 Oct 2026, accession 0001018724-26-000040, saved as [../quarterly/2026_Q3_10q.htm](../quarterly/2026_Q3_10q.htm) with [facts](../quarterly/2026_Q3_10q_facts.tsv) and [ratio inputs](../quarterly/2026_Q3_10q_ratio_inputs.json) (made by `scripts/edgar_snapshot.py`). Amazon is held (flag only; no position size is recorded in this repo). The Jan 2026 analysis documents and the Sep and Oct delta notes predate or did not use this data and have not been rewritten.

**The headline:** long-term debt rose from **$68.8bn at 31 Dec 2025 to $180.9bn at 30 Sep 2026**, an increase of $112.1bn in nine months, to pay for purchases of property and equipment that almost doubled.

| Check | Figure | Source |
|---|---|---|
| Instruments | Long-term debt $180.9bn ($6.8bn current, $173.1bn non-current; Dec 2025 $68.8bn). Nine-month proceeds from long-term debt **$115.1bn** (2025: $0.7bn), repayments $2.8bn. Largest tagged issues, by face amount: March 2026 senior unsecured notes $37.0bn, July 2026 US-dollar notes $25.0bn, 2021 notes $18.5bn, 2017 notes $17.0bn, 2025 notes $15.0bn, March 2026 euro notes $14.5bn, June 2026 Canadian-dollar notes $14.0bn. A delayed-draw term loan of $17.5bn is tagged at 30 Jun 2026 (its status at 30 Sep was not extracted). Short-term borrowings outstanding only $0.4bn (gross short-term proceeds $20.7bn, repayments $19.6bn). | Debt note facts, cash flow statement |
| Maturity ladder | Principal and interest as tagged: rest of FY2026 $1.4bn; years one to four $16.6bn, $19.6bn, $39.2bn and $12.5bn; **after year four $205.0bn**. Total about $294bn. Most of it falls due after four years, so the near-term wall is small. | Maturity facts |
| Leases | Operating lease liabilities $100.3bn (Dec 2025: $89.3bn); finance lease liabilities $14.5bn (Dec 2025: $12.3bn). | Lease facts |
| Total claims ahead of equity | About **$296bn**: debt $180.9bn + short-term $0.4bn + finance leases $14.5bn + operating leases $100.3bn. The sum of tags, not reconciled to the balance sheet. | Calculated |
| Converts | Not checked. | Not extracted |
| Funding access | Credit facilities and commercial paper capacity not extracted. | Not extracted |
| Coverage, the hard way | Interest expense Q3 **$1.69bn** (Q3 2025: $0.54bn); nine months $3.81bn (2025: $1.60bn). Operating income nine months $79.4bn, so about 21 times interest cover. Interest is rising about threefold a quarter as the new debt arrives. | Income statement facts |
| Cash and liquidity | Cash $55.8bn plus marketable securities $58.4bn = **$114.2bn** (Dec 2025: $86.8bn + $36.2bn = $123.0bn). | Balance sheet facts |
| Cash generation vs spending | Operating cash flow nine months $113.8bn (2025: $85.1bn; trailing twelve months $168.3bn). Purchases of property and equipment **$175.7bn** (2025: $92.3bn). Free cash flow (operating cash flow less that line) about **–$61.8bn** (2025: about –$7.2bn). | Cash flow facts |
| Equity | $613.6bn (Dec 2025: $411.1bn, up $202.5bn). The rise is net income $113.6bn, other comprehensive income $74.0bn (mostly net unrealised gains on available-for-sale debt securities, $75.5bn) and paid-in capital $14.9bn (stock compensation $15.5bn). About $62.9bn of the net income and most of the other comprehensive income come from marks on its **Anthropic** holdings; see below. | Balance sheet and income statement facts, 10-Q investments note |
| Off balance sheet and commitments | A financing facility for Anthropic of up to $20.0bn, now **$15.0bn** after the Series H purchase, becoming available as compute milestones are met; the OpenAI and Anthropic arrangements are described in the [Anthropic stake note](2026_12_02_anthropic_stake.md). Unconditional purchase obligations are tagged but the amounts were not extracted. | 10-Q investments note |

## Reading it

The balance sheet is not stressed: interest cover is about 21 times, liquidity is $114bn, and almost all the debt falls due after four years. The change is the story. Capex nearly doubled to $175.7bn in nine months, cash flow no longer covers it, and Amazon has borrowed about $115bn to fill the gap. This is the same structure the repo found at CoreWeave (borrowing to build capacity before the cash flows arrive), at far greater scale and with a far stronger borrower. Whether this is sensible depends on the returns on the spending, which this check does not assess.

## Earnings quality: the Anthropic marks

Nine-month 2026 income before tax was $147.6bn, of which **$79.4bn is operating income** and $68.2bn is non-operating. Almost all of the non-operating part is "other income" of $68.4bn, and the 10-Q says $62.9bn of it is upward adjustments on equity investments in private companies, **primarily its nonvoting preferred stock in Anthropic**, plus $4.5bn of gains released as convertible notes converted to preferred stock. Amazon invested $8.0bn in Anthropic convertible notes between Q3 2023 and Q4 2025; those notes are held at fair value through other comprehensive income (Level 3, valued on estimates and observable transactions). Q3 2026 itself had other income of –$0.7bn, so the gain arrived earlier in the year, while other comprehensive income added a further $36.0bn in Q3.

Two consequences:
- **The trailing P/E of about 21 is flattered.** About 46% of nine-month pre-tax income is non-operating, and these are unrealised, non-cash gains. The cash-flow figures above are not affected by them.
- **The marks will follow Anthropic's value.** Anthropic listed on 19 Nov at $83 and closed at $111.78 on 2 Dec. Amazon's stake is carried at $238.7bn; the [Anthropic stake note](2026_12_02_anthropic_stake.md) compares that with the listed price. How the listed price reaches Amazon's accounts has not been checked.

The 10-Q also records that AWS and OpenAI expanded their commitment by $100bn over eight years (Q1 2026, on top of an existing $38bn), and AWS and Anthropic by more than $100bn over ten years (Q2 2026), with both including contractual obligations related to the performance of AWS chips. I have not read the terms.

See also the [CoreWeave refinancing watch](../../crwv/analysis/2026_11_25_refinancing_watch.md), where the same spending is financed at a much higher cost.

**Where the borrowing went:** about $60bn of 2026 cash went into OpenAI ($50.0bn) and Anthropic ($10.0bn) preferred stock, on top of the capex gap, so roughly half of the new debt funded investments in AI labs, not data centres. See the [Anthropic stake note](2026_12_02_anthropic_stake.md). The stake is carried at $238.7bn and would be worth about $389bn at Anthropic's 2 Dec close (rough, before lock-up and the ownership cap).

**Still open:** how Amazon will account for the listed price in Q4, credit facilities and commercial paper, purchase obligations, buybacks, converts, the delayed-draw loan's status, and the interest rates on the new issues.
