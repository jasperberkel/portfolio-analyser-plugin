# Finding opportunities along a supply chain

A public study starts with a question and a fixed evidence cutoff. No holding, portfolio upload, prior report, watch or scheduled job is required. Use the host's public source access. Keep personal information out of searches. Finish the independent comparison before explaining fit with holdings supplied for this purpose. Access private holdings only for an authorized fit check. Keep personal allocation in portfolio strategy.

These checks apply to the underlying study. Keep the scenarios, exclusions, evidence trail and calculations available for follow-up. In chat answer the question at the requested depth, with the main downside and direct supporting links.

## Discover a trend before choosing stocks

For an open search, sample unrelated markets and look for changes in real activity. Compare dated end-user adoption or shipments with another producer's orders, reported sales or investment. Look beyond the largest headlines by checking procurement, regulated capacity additions, equipment orders, lead times and inventory. State the actual markets and period covered, and where evidence was unavailable. For a named theme, test the user's premise and a competing explanation. Trace the causal effect of the change, including the lag. Restocking, currency movements, acquisitions, price inflation and double ordering can imitate underlying growth.

Seek contrary releases and compare like periods, seasonality, mix and units. Separate actual results from announced capacity, guidance, analyst forecasts and assumptions. Use original data producers to judge independence. Check whether a customer and supplier are describing the very same order. Reposts count once. Preserve weak or conflicting observations as research leads.

## Look for a reversal even during expansion

Check whether incremental revenue and operating cash flow can fund new capacity. Examine customer concentration, financing, inventory, cancellation terms and valuations relative to normalized profits. Demand can still grow as returns on new capital deteriorate. Ask what would happen if usage slowed, customers postponed spending or competing capacity arrived early. Trace the effect through utilization, unit prices, fixed costs, free cash flow, debt service and the valuation multiple. Also stress a multiple contraction with unchanged demand. Name the first observable warning and the observation that would overturn the warning. Give dated evidence for both. Do not infer a crash date or probability.

## Trace suppliers and test who retains the profit

From each end use, follow the product requirement to a component, its producer, upstream equipment or materials and any limiting infrastructure. Check adjacent branches and substitutes. Continue while an additional tier could change the conclusion. For each link record the buyer, precise input, qualification or switching costs, capacity lead time, source and whether the relationship is documented or inferred. A common industry alone establishes no supply contract. Label unresolved private suppliers and look for a verified listed parent or supplier. Avoid counting the same orders at multiple tiers as independent demand.

For AI infrastructure investigate accelerator memory, server DRAM, NAND storage in enterprise SSDs, packaging, networking, cooling and power separately. A shortage of high-bandwidth memory alone says nothing about enterprise SSD scarcity. For a storage vendor verify its specific products, accessible capacity, contract pricing, market share, customer qualification and costs. For equipment suppliers test whether the producer will actually expand or merely charge more. Record alternative explanations, capacity responses and when a bottleneck might move.

Seek two independent checks on the same product and geography, such as longer lead times alongside falling inventories. A higher price alone leaves the constraint open. For each potential beneficiary estimate attributable revenue, spare capacity, incremental gross profit and cash after working capital and expansion. Check supplier pass-through, fixed-price obligations, dilution and balance-sheet risk. Compare a direct beneficiary, a further supplier and a credible alternative where evidence permits. Keep cost bearers, immaterial exposure and unverified links visible as exclusions.

## Use the native Trading tools

The host orchestrating a standalone request can call `analyze_market_trends(studies)` with read access. It calculates from supplied evidence and never fetches it. Read the advertised input schema. Run a first comparison with measures only, then add links and issuer evidence where promising. Use `unresearched_inputs` to investigate less obvious suppliers. Keep a single cutoff across one to eight distinct topics. Do not pad the list. With no authorized tool or insufficient comparable actuals, return a sourced qualitative draft with the gaps. Never simulate a service receipt or invent measurements.

A study has a stable lowercase `topic` key, `thesis`, `research_cutoff`, common `horizon_months` (default 12), `reversal`, `sources`, `measures` and optional `links`, `companies` and `gaps`. Use lowercase identifiers starting with a letter, followed by letters, digits, hyphens or underscores, at most 48 characters. Use timezone-aware instants, ISO dates and plain decimal strings.

Each source has a unique `source_id`, `origin` (original producer), public HTTPS URL in `url`, `title`, `locator`, `published_at` and actual `accessed_at`. For day precision use `published_on` and `publication_zone` instead of a publication instant. Wait for the local day to end. A later access requires verified `available_at` for the exact revision by cutoff. Never assume a backdated page was available.

Supply a measure's `metric`, `kind`, `node`, `unit`, `prior_end`, `period_end`, `prior`, `current` and `source_id` for a comparable pair of actuals. Set `tolerance` in the same units to ignore ordinary noise, explaining the choice. The default is zero. Actuals older than `freshness_days` (default 120) are marked stale. Choose a window appropriate for reporting frequency before comparing.

* On `demand`, rising orders, usage, spending, revenue or earnings support growth. Rising cancellations weaken it. Rising capex_to_sales, capacity_to_orders, leverage or valuation_multiple warn separately about fragility. Ratios need meaningful positive denominators.
* On an input node, rising lead_time, utilization, backlog or price and falling inventory indicate pressure. Use the same definition across periods. A change in the business mix can invalidate the comparison.
* Each link runs from `buyer` to `input`, starting at `demand`. Give its `mechanism`, `status` (documented or inferred) and `source_ids`. Keep separate product keys. Trace a company's `supplies` node back through the named `bottleneck`. For a direct producer use the same node twice.

Use a confirmed stock identity, a sourced `exposure` (material, minor or unverified), `capture` (pricing_power, volume, cost_pressure or unclear), `economics`, `source_ids`, `countercase`, `review_trigger` and `invalidation`. Identify one decisive path per instrument and discuss other channels in the rationale. Keep alternatives with uncertain listings in gaps.

## Test what the price already assumes

For the strongest leads complete issuer research and [valuation](valuation.md) even without a portfolio. Use normalized earnings or cash flow and a justified multiple or discount rate. Reconcile enterprise value to equity and diluted shares where relevant. Derive what growth or margin today's price implies and compare it with realistic capacity. Document assumptions for a demand unwind, base case and upside, including margins, reinvestment, multiple and horizon. Compare downside against the plausible gain and explain why the market may have mispriced it.

Only with adequate evidence supply `valuation` with the listing `currency`, positive `price`, `price_at`, `price_source_id`, per-share `stress`, `base`, `upside`, `assumptions` and fundamental `source_ids`. All values use one currency and share basis. State the cutoff and horizon. These are conditional price changes excluding dividends, tax, trading costs and FX. Do not mix horizons or treat the spread as an expected return. Leave valuation absent when unresolved.

Corroboration requires distinct indicator kinds, original producers and source hosts. Demand needs an activity or cancellation measure. Supply needs a physical measure. Multiple fragility warnings, conflicting demand, inferred links, weak capture, immaterial exposure, a quote older than seven days and a fully priced base case can all keep ideas off the shortlist. An unassessed risk is a gap. The service checks relationships and arithmetic. The agent must verify the disclosures, relevance and credibility of the assumptions.

The shortlist keeps candidates whose base and stress returns are not both matched or beaten with at least one better by a peer in the study. A speculative upside alone cannot win. Recheck the strongest counterargument and sensitivity to smaller growth, margin or multiple assumptions before presenting any idea. Reject a thin or fragile advantage. Identify the most convincing opportunity, why it may be overlooked, what would disprove it and the next dated check. Record material exclusions and direct links in the study. An empty result is valid.

Calculate in the study how much deterioration would erase the apparent discount. The `stress_buffer_pct` is 100 × (base − price) / (base − stress). With a base of 120, a stress value of 70 and a price of 100, moving 40% of the way from base to stress wipes out the discount. A negative buffer means the price already exceeds base. Above 100%, even the supplied stress value exceeds the price. Challenge weak stress assumptions. This distance does not estimate crash probability.

## Optional research history

Only on an authorized request to use saved research, read `list_trend_studies` and `get_trend_study(topic, revision?)`. Reopen changed or stale evidence. For an explicit save, call `save_trend_study(study, expected_revision)` with analysis permission, using zero for a new topic or the last observed revision. Read back the returned revision and changes. On a conflict reload before reconciling. Distinguish a missing observation from a verified improvement. This creates no portfolio plan, watch, delivery or candidate review.

Assigned V2 workers stay in their scope and never call private tools. Apply the research method to the assigned report. Keep evidence and scenarios in the existing Markdown and source records, carry the hypothesis, risk, question and review trigger through discovery and keep the V2 payload unchanged. The orchestrator owns publication.
