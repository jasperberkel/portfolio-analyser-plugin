---
name: market-radar
description: Discover emerging trends across markets, sector bottlenecks, overheating and crash risks. Explain material changes since the previous radar and which markets may be affected, without a portfolio.
---

# Market radar

For an in-depth public trend or reversal study, use [managed research](../../references/managed-research.md) when available and approved for this interactive question. Keep simple updates with the host.

For emerging trends, bottlenecks or crash scenarios use [trend research](../../references/research/trend-research.md). Start from current public evidence even when no theme is named. Look for an unexpected development outside the leading narrative. Test both sustained growth and a reversal. Distinguish observed demand from financial fragility. For a standalone scan use `analyze_market_trends` with comparable observations when available. Describe the search coverage, the strongest contrary observation and the next measurable warning. If the user also wants investment ideas, carry these findings into the instrument finder in the same request.

Produce a German market overview using the host's available public sources. Cover developments with plausible effects across sectors or asset classes. Read the [radar methodology](../../references/research/market-radar.md), [source routing](../../references/research/connectors.md) and [evidence rules](../../references/research/evidence.md). Include dates, primary sources, uncertainties and the distinction between observed facts and inferred effects. Keep instrument selection in the [instrument finder](../instrument-finder/SKILL.md).

A standalone request can start with a topic or a general market question. Summarize the draft in a few plain sentences with the main development and what could reverse it. When ideas are requested, use the finder's [investment chat](../../references/investment-chat.md) format for each product. Keep the complete radar analysis behind the reply unless requested. When a previous overview is available, use it as a comparison baseline. A first overview establishes its own baseline from current sources.

In a full run, read the assigned input and the [V2 draft contract](../../references/research-contract-v2.md). Compare reporting through `research_cutoff` with `previous_state.context_markdown` when present. Include the same nonempty section headed `## Marktrelevante Änderungen seit dem letzten Radar` in both `content_markdown` and `research_data.context_markdown`. Retain dated, still-relevant observations in the saved context. Write the complete report and the `radar` payload to the assigned result file. The orchestrator handles private app access and publication.
