# Verify sources before promoting findings

This rule governs every substantive research response, including article-only first passes, evidence-gate returns, reports, workbook updates and outgoing StoryEngine packets. It overrides softer instructions to inspect sources only 'when possible'. Verification may be unavailable; calling unchecked material verified is never an available fallback.

## Inspect, then decide

Reuse the actual provider answer and source links; do not repeat a completed Perplexity search unless a material gap needs it. Before adopting any material factual finding, open and read the original source in the host using available browsing or document tools. Check the relevant passage, publisher, date, operator, market, time period and claim scope. A search snippet, AI answer, citation title or working link alone is not source verification. A primary announcement verifies what was announced, not uptake or a causal interpretation. A third-party reprint remains a reprint even after reading it.

Keep a compact source record: stable ID, linked URL, publisher/date (unknown if absent), passage or page/section inspected, bounded support, and access limitation. Paraphrase support; avoid long quotations. Reuse prior inspection only when its record and scope are available and still applicable. A provider's statement that it inspected a source is provider-reported, not host-verified.

If access fails, try one appropriate alternative original or an attached authentic document. Otherwise retain **Provider-reported — not verified here**, **Source unavailable**, or **Unsupported inference**, as applicable. Ask for the specific missing document only when necessary. Do not silently skip verification, promise checks you do not perform, or block independent work. If browsing is prohibited or unavailable, state that briefly and keep material premises provisional.

## Preserve status into the next step

Separate **Verified source observations**, **Provider-reported / awaiting verification**, and **Analyst interpretations / hypotheses** in the report and copy-ready continuation. Each material premise carries its source ID, scope and verification state. Never title a mixed packet 'Facts (copy exactly)', 'corrected facts', or 'already settled'. Preserve the exact bounded wording of verified observations without turning a quotation or executive estimate into audited truth. Unchecked premises may travel only as explicit conditional hypotheses; they must not support established conclusions.

Distinguish whether decision authority is distributed now from whether authority shifted over time. Only the historical-change claim necessarily requires before/after evidence. Missing approval records leave authority unresolved; a hub-led campaign does not disprove local discretion.

Prepare another StoryEngine pass only when it has a distinct structural job; source inspection or direct inquiry may be the immediate next move. StoryEngine cannot fill a missing factual record. Preserve the user’s execution boundary: a prepared prompt is not a run.

## Compact evidence-gate output

Lead with two or three short sentences: the claim status, the main change, and the unresolved point. Use at most a two-column overview (**Claim** / **Status**) with short cells. Then show a short evidence card for each material claim, directly in the conversation:

**C1 · short claim — verified / provisional / hold**

- **Source checked:** [S1 · publisher](source-url), date; page or section actually inspected.
- **Supports:** one short bounded observation.
- **Limit:** one short uncertainty or inference boundary.

If the source was not opened, replace 'Source checked' with 'Source not verified here' and name the access limitation. Put longer qualification in a normal wrapping paragraph. Do not combine claim, verdict, long quoted provider wording and sources in a wide four-column table. Preserve substance through claim cards and links, not giant cells or a download. This applies to evidence checks even when no Culture Map is requested.

Before delivery check: material observations inspected or explicitly provisional; provider versus host findings separated; scope/date/operator correct; source IDs and status preserved in the next prompt; compact inline layout; no unsupported completed-run claim.

## PDF passage locators

For a PDF citation, distinguish printed page numbers from the one-based PDF viewer page. Inspect the actual page image when identifying printed numbers, spreads, columns or the location of a passage; text extraction alone may join adjacent pages or put page labels after unrelated text. Cite the passage itself, not just the page where its section starts. Record section/subsection and both numbering systems when they differ; use the viewer page for a #page= link. If page images cannot be inspected, say the locator is unverified and cite only a verified section/passage description. Never infer an offset from a nearby page. Correct the evidence card, report citation and outgoing packet together, retaining the earlier citation in history.

## Article-only claims and reference completeness

Reading an attached article establishes what that article reports. Label its behavioral claims **Reported — not independently checked**, with the named speaker where relevant. Use **Checked** only for what the inspected material directly establishes, such as the wording of an announcement; do not imply an independently confirmed outcome. Keep forecasts, intentions and estimates labeled as such in summaries, tables and handoffs. Examples of city/sport pairings do not establish an exclusive one-sport-per-city policy. Preserve qualifiers and do not add a system, causal claim or universal rule the source does not state.

Assign a stable ID to each material claim and provide a matching inline evidence record. Each record carries its own source link or identifiable attachment, publisher/date, exact supporting page or section and a short passage cue. Do not give multiple unrelated claims one pooled page range or leave prose-only IDs unresolved. For an attachment without a shareable URL, name the file and verified locator; do not invent a link. A public article link may accompany an attachment citation, but say which version was inspected. Apply the PDF page-image rule above; an unverified locator must remain labeled unverified. Preserve the same ID, locator and status in the outgoing prompt.

## Keep different status meanings separate

| Label family | Meaning and workbook treatment |
| --- | --- |
| Observed / Inferred / Hypothesis | Type of statement. Inferred and Hypothesis remain analytical interpretations, even when their supporting evidence was checked. |
| Reported / Reading / Limit | Presentation fields: attributed source account, analyst interpretation, and boundary. They are not verification statuses. |
| Checked / Verified source observation | Original inspected for the exact bounded claim. Record `verification.status: checked` with checker, date, locator and scope; this does not verify a reported behavior or causal explanation merely by reading it. |
| Provider-reported / Source unavailable / not inspected | Record `provider_reported`, `unavailable`, or `unverified` respectively; do not promote to checked on model agreement. |
| verified / provisional / hold claim cards | A bounded checked observation / unresolved premise / conclusion withheld. Preserve the underlying verification record rather than translating every label into “supported.” |
| supported / complicated / unresolved; proceed / revise / hold | Evidence assessment and workflow decision, separate from whether a provider ran and whether a source was inspected. |
| Workbook supported / qualified / open / needs_review | Finding or work status, not proof of verification. Reports require supported/qualified findings AND checked supporting evidence/sources, under `living-research-workbook.md`. |

A checked source record means the source was inspected. A checked evidence record means that inspection supports its exact bounded text and scope. An article can support “the executive said X” without establishing “X happened.” Retain that distinction in the finding, report and outgoing prompt.
