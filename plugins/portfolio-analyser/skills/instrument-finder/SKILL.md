---
name: instrument-finder
description: Find investment opportunities without a portfolio. Trace trends, supply chains, bottlenecks and upstream beneficiaries. Test valuation and crash scenarios for stocks or search independently for stocks, ETFs, ETCs and crypto.
---

# Instrument finder

For an open search for investments or a question about who benefits from a trend, follow [trend research](../../references/research/trend-research.md). Discover themes if none is supplied. Investigate direct producers, less obvious suppliers and substitutes. Verify which business can retain incremental cash and whether the price already assumes it. Use `analyze_market_trends` for standalone comparisons when available. Revisit unresolved branches before settling on a shortlist.

For standalone stock suggestions, apply [instrument research](../instrument-research/SKILL.md) and [instrument evaluation](../instrument-evaluation/SKILL.md) to the leading names within the same request. Give the best-supported idea first, with the evidence chain, dated price, base and crash scenarios, contrary evidence and a measurable reason to reconsider. Separate unresolved leads. Skip allocation and holdings access unless the user asks for personal fit. A request to find ideas alone authorizes no storage, alert or trade.

Start from the user's search question and available public evidence. A request such as “Finde potenziell unterbewertete europäische Industrieaktien” is sufficient. Search issuer filings, product documents and comparable instrument data directly. If a relevant market overview is already supplied, its dated findings and sources can suggest leads. Verify them for the research cutoff. Proceed independently when it is absent or stale. Start even when there is no portfolio, prior radar run or structured screening dataset.

Use the [candidate selection rules](../../references/research/discovery.md), [source routing](../../references/research/connectors.md) and [evidence rules](../../references/research/evidence.md). With a suitable dataset, use [screen_opportunities](../../references/research/structured-tools.md) and state which instruments were actually assessed. Return up to eight identified candidates, each with a sourced preliminary hypothesis, risks, a concrete question for instrument research and a review trigger. Look for potential overvaluation as well as undervaluation when relevant to the request. Zero credible candidates is a valid result.

For a standalone request return a German draft. In a full run, take the search scope from the assigned input. When present, use historical `market_context` for leads and `candidate_history` to revisit open questions or material new evidence. Research current public sources through the assigned cutoff. Use the [V2 draft contract](../../references/research-contract-v2.md) and write the complete German report and `discovery` payload to the assigned result file. The orchestrator passes candidates to instrument research and handles publication. A discovery result creates no personal watch.
