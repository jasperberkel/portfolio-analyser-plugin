---
name: instrument-finder
description: Suggest specific stocks, ETFs, bonds, ETCs or crypto with a plain-language outlook and risk. Find opportunities without a portfolio, explain a prior search idea, trace trends and supply chain bottlenecks, and test crash scenarios.
---

# Instrument finder

For a deep public search or comparison, the interactive host should prefer [managed research](../../references/managed-research.md) when enabled and approved. Use its reviewed result for the chat. The host can research public sources directly when the service is unavailable or the user wants a quick answer.

For a standalone suggestion, follow [investment chat](../../references/investment-chat.md). Give the strongest supported idea first in a short message. Name the product, why it fits, how it might perform over a stated period and how serious the main loss risk is. Answer a follow-up about a search idea from the original evidence. A public search or a question about it needs no account, upload or published strategy.

## Research behind the answer

Respect the user's requested products, horizon and constraints. For an open search across markets or a question about who benefits from a trend, follow [trend research](../../references/research/trend-research.md). Discover themes if none is supplied. Investigate direct producers, less obvious suppliers and substitutes. Verify which business can retain incremental cash and whether the price already assumes it. Use `analyze_market_trends` for standalone comparisons when available. Revisit unresolved branches before settling on a shortlist.

For standalone suggestions within the requested asset classes, apply [instrument research](../instrument-research/SKILL.md) and [instrument evaluation](../instrument-evaluation/SKILL.md) to the leading names within the same request. Check the actual product and share class, costs, risks and dated evidence. For stocks test the price, base and crash scenarios. For funds assess what they hold and how they track it. For bonds check price, interest, maturity and ability to repay. Keep the evidence chain, countercase, assumptions and review trigger in the research for follow-ups. Never turn an unresolved lead into a pick.

Keep discovery independent of holdings. For personal context, the host may explain a relevant overlap or gap using holdings supplied for this request. Only the host may retrieve private holdings for an explicitly requested, authorized fit check. Keep personal data out of public searches and finder worker inputs. Leave allocation to portfolio strategy. A request to find ideas alone authorizes no storage, alert or trade.

Start from the user's search question and available public evidence. A request such as “Finde potenziell unterbewertete europäische Industrieaktien” is sufficient. Search issuer filings, product documents and comparable instrument data directly. If a relevant market overview is already supplied, its dated findings and sources can suggest leads. Verify them for the research cutoff. Proceed independently when it is absent or stale. Start even when there is no portfolio, prior radar run or structured screening dataset.

Use the [candidate selection rules](../../references/research/discovery.md), [source routing](../../references/research/connectors.md) and [evidence rules](../../references/research/evidence.md). With a suitable dataset, use [screen_opportunities](../../references/research/structured-tools.md) and state which instruments were actually assessed. Keep up to eight identified candidates in the research draft, each with a sourced preliminary hypothesis, risks, a concrete question for instrument research and a review trigger. Look for potential overvaluation as well as undervaluation when relevant to the request. Zero credible candidates is a valid result.

Use the draft to answer the standalone question at the requested depth. The research checklist and eight-candidate limit do not dictate chat length.

## Assigned report

In a full run, take the search scope from the assigned input. When present, use historical `market_context` for leads and `candidate_history` to revisit open questions or material new evidence. Research current public sources through the assigned cutoff. Use the [V2 draft contract](../../references/research-contract-v2.md) and write the complete German report and `discovery` payload to the assigned result file. The orchestrator passes candidates to instrument research and handles publication. A discovery result creates no personal watch.
