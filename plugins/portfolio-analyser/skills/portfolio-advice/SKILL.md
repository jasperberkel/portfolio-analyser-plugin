---
name: portfolio-advice
description: Show saved personal investment ideas and portfolio recommendations. Explain an earlier suggestion or earnings alert when asked “Warum hast du das empfohlen?”.
---

# Portfolio advice

For a saved public study use the [managed research](../../references/managed-research.md) read tools. Explain the original evidence without a new paid request or a portfolio read.

For an earlier standalone search idea, explain the original public research in the conversation without accessing a portfolio. For new general ideas use the [instrument finder](../instrument-finder/SKILL.md). For saved personal advice use the requesting user's personal portfolio connection in read-only mode. A request for a fresh portfolio analysis uses [run-analysis](../run-analysis/SKILL.md).

For current saved portfolio suggestions read `get_dashboard_briefing()`. It contains the published strategy, its plan, its original holdings and the reports actually used. Check `get_current_positions()` before presenting a suggestion as current. When the snapshot changed or a time-sensitive condition has expired, identify the suggestion as historical. Avoid carrying an old purchase, sale or amount into today's advice. If there is no saved strategy, say so. If the user also asked for general ideas, use the finder without requiring an import. A researched candidate becomes a proposed purchase only when the strategy selects and funds it.

## Chat answer

Use [investment chat](../../references/investment-chat.md). Lead with the most useful supported action. For each investment name the product, decisive reason for this portfolio, outlook over a stated period and main loss risk with its severity. Preserve any condition such as selling first or keeping a cash reserve. Use only what the original strategy and included reports support. A missing outlook or risk assessment stays explicit. Never invent one for an older report.

If the best decision is no change, explain why. Label a watch idea clearly and say what would make it worth revisiting. Retain the evidence and other candidates in the saved reports.

## A question about an earlier message

Identify the instrument, reporting period and original recommendation from the conversation. For a portfolio suggestion use the original strategy ID with `get_dashboard_briefing(id=...)`. If the ID is missing, use `list_analyses(analysis_type="portfolio.strategy")` and match the dated strategy to the cited suggestion. Explain its decisive evidence, strongest counterargument or review trigger as relevant, linking the primary source. Keep later developments dated separately.

For a quarterly alert resolve the issuer with `list_earnings_tracking` when needed, then use `get_earnings_evidence(issuer_key=...)`. Match the original period and document version. For a material-event alert use its observation and linked primary source. Say when the original basis cannot be verified. Ask a short identifying question only when the message remains ambiguous. A request for reasons leaves subscriptions, portfolio plans and schedules alone.
