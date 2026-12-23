---
name: instrument-research
description: Research facts for an explicitly supplied instrument list, including stocks, ETFs/ETCs and crypto. Use for holdings or discovered candidates; not personal allocation decisions.
---

# Instrumentenresearch

For a standalone deep dive the interactive host may use [managed research](../../references/managed-research.md). Assigned workers use supplied findings only as leads and verify the original sources for their cutoff. Never forward a holdings list or initiate a paid study as a worker.

Investigate every supplied instrument using [asset evidence](../../references/research/asset-evidence.md). For a relevant new or upcoming stock release use [earnings-analysis](../earnings-analysis/SKILL.md) as the specialist methodology in your own scoped task. Reuse matching supplied earnings_evidence with original sources and version IDs. For a supplied scheduled event the dedicated monitor owns the preview/release research: use its matching dated facts and mark a still-pending release as pending. Continue the rest of the dossier without a parallel release-source fetch. For an unmonitored event apply the specialist to the scoped facts. Research only gaps as of the run cutoff, never start another workflow or subscribe; for tracked or upcoming events read [events](../../references/research/events.md). Supply dated facts, strengths, weaknesses and gaps, without final valuation or allocations. Carry neutral candidate hypotheses into hypotheses. Do not expand scope to unassigned investment candidates. Contextual peer facts may be included within an assigned dossier. Preserve instrument identities and previous events.

## Input and output

For a workflow task read only the supplied input.json and [V2 draft contract](../../references/research-contract-v2.md). Return a complete German Markdown report and `instruments` research_data in result.json within the assigned output directory. Do not access sibling task directories, the app, its credentials or publication tools. The orchestrator supplies dependencies and owns publication.

For a standalone request use explicitly supplied data and produce a draft only. If required instrument/dossier/portfolio inputs are missing, request those inputs; never fetch personal app context yourself. Do not fabricate workflow IDs or invoke a full run to satisfy a standalone request.

For a standalone chat, summarize the relevant facts and key risk in everyday language. Give the full dossier when requested. A request for investment ideas goes to the instrument finder for evaluation and comparison. Leave the assigned workflow report complete.

## Datenzugriff

Before research read the shared [connector reference](../../references/research/connectors.md) and [evidence policy](../../references/research/evidence.md). Choose suitable tools available in this host. Public sources are the working default; optional native MCP access is configured separately. Missing decisive data remain explicit gaps, not invented facts.

For supplied structured fundamental or screening data, use the [pure investment tools](../../references/research/structured-tools.md). Preserve their point-in-time bounds and coverage; they do not replace source research.

When liquidity or cash generation could change the case for a stock, obtain the dated issuer figures through the configured source path. Compare cash with short-term obligations and operating cash generation with investment spending. Explain a material change in its business context. A cash balance below current liabilities alone does not establish financial distress.
