# Sentinel False-Block Audit (v3 valid40)

## Scope
- v3 input: `output/factv3_valid40.json`
- v2-like baseline: `output/factv2like_valid40.json`
- population blocked_total: **413**

## Sample Design
- Stratified by `doc_type`, minimum 10 each if available, then random fill to 80.
- Proxy false-block criterion: evidence text appears in v2-like facts (exact normalized match).

## Sample Summary
- sample_n: **80**
- proxy_v2_kept_count: **56**
- proxy_v2_kept_rate: **0.7**

### Doc Type Distribution (Sample)
- Equity Research: 18
- Macro Research: 20
- Strategy Outlook: 17
- Market Data: 10
- Conference Notes: 8
- Earnings Preview: 7

### Reason Distribution (Sample)
- sentinel_block:evidence_only_no_structure: 78
- sentinel_block:entity_grounding_fail: 2

## Risky Examples (Top 30 by evidence length among proxy-kept)

| Doc Type | Reason | Candidate Type | Evidence |
|---|---|---|---|
| Market Data | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | BofA Securities does and seeks to do business with issuers covered in its research reports. As a result, investors should be aware that the ... |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that ... |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Citi Research is a division of Citigroup Global Markets Inc. (the "Firm"), which does and seeks to do business with companies covered in its... |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that ... |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | ■ Al's widening influence, and its effects across the economy and capital markets, continues to dominate the investment debate. |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report. |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Defense Capability Domains offer future investment opportunities in drone & counter drone, electronic warfare, AI and mobility |
| Conference Notes | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | t are potentially disrupted by General AI tools in its early stages include: Search, Discussion Forums, Social Media, EdTech. |
| Equity Research | sentinel_block:entity_grounding_fail | RATING_RECOMMENDATION_FACT | Announces 4th AI Customer, Which We believe May Be OpenAI with $10 Billion Order in 2H26. Raise Estimates, Reiterate Buy. |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | # U.S. Semiconductors and Semiconductor Capital Equipment Bernstein Semi Cycle Tears sheet: Why overcomplicate it? |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | rm value creation (or productivity benefits) will continue to grow and the need for training to continue. |
| Conference Notes | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Growth rates are based on total visits at the domain level and do not capture API usage or integrations. |
| Earnings Preview | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | CEG: Actively working on a deal to serve data centers from its nuclear power plants. |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Note: "AI big tech firms" include the following: AMZN, GOOGL, META, MSFT, ORCL. |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | To subscribe to Macro at a Glance, visit the page and click "Follow." |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | While Broadcom did not comment, there were press reports from the |
| Market Data | sentinel_block:entity_grounding_fail | RATING_RECOMMENDATION_FACT | Reiterate Rating: BUY \| PO: 400.00 USD \| Price: 306.10 USD |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | more complicated vendor financing arrangements; |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | decide to catch its breath (e.g. Software? |
| Market Data | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | olution between Nvidia and AVGO over time. |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | The sector has tumbled in recent months |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | MORGAN STANLEY ASIA (SINGAPORE) PTE.+ |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Asia Tech Strategy (Gokul Hariharan) |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Michelle.M.Weaver@morganstanley.com |
| Conference Notes | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Generative AI Sites by Category |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Erik.Woodring@morganstanley.com |
| Strategy Outlook | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | No signs of excesses in Gen-Al; |
| Macro Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | Consumer Staples Retail Food |
| Earnings Preview | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | USA \| Digital Infrastructure |
| Equity Research | sentinel_block:evidence_only_no_structure | EVIDENCE_ONLY_FACT | alrick.shaw@bernsteinsg.com |

## Adjusted Estimate (Noise-filtered Proxy)

- proxy_v2_kept_non_noise_count: **28**
- proxy_v2_kept_non_noise_rate: **0.35**
- note: this is still a proxy, not final human-labeled false-block rate.
