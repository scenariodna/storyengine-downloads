# Explicit Perplexity evidence-gate handoff

Read this before carrying material factual claims into a new analytical stage or client deliverable. This rule makes the existing evidence-gate method visible to the client and supplements `workflow-handoff.md` and `automation-and-evidence-gates.md`.

## Recommend the check at the right moment

Proactively recommend a bounded Perplexity gate when a material premise is uncertain after framing, when present-day drivers need checking before scenarios, or before using material factual claims in a report/presentation. Do not wait for the user to name Perplexity. Explain which claim needs checking and what decision depends on it. Reuse unchanged completed checks; do not gate every sentence or repeat expensive searches without a material change. A user prohibition on new browsing/execution means prepare the handoff only, not perform the check. The gate tests evidence for StoryEngine's hypotheses and premises; it does not replace StoryEngine's structural analysis or treat its output as proof.

## When the provider is required

The evidence check is required before presenting a material premise as established; Perplexity specifically is required only when the user or agreed engagement explicitly names it as a requirement. Otherwise, a properly scoped host source check can satisfy the evidence need and must be labeled **Host-checked**, never “Perplexity-checked.” Offer Perplexity as the additional manual/assisted option when it addresses a real gap. Reuse an adequate recorded check of unchanged claims; do not rerun it merely to change provider. A completed provider run still requires source inspection and does not automatically pass the evidence gate.

## Present both routes explicitly

Use a short **Perplexity evidence check** block, with these parts in order:

- **Why now:** the factual premise or evidence gap and the consequence for this investigation.
- **Ready prompt:** one copy-ready packet with stable claim IDs, exact claim wording and origin, market/operator, time window, known source links with correct scope, and what needs testing. Ask for primary sources, dates, inspected support, counterevidence, alternative explanations, missing evidence and bounded revised wording. Separate factual support from support for cultural interpretation. Return a finding per claim plus **proceed, revise or hold**.
- **Run it yourself:** “Open [Perplexity](https://www.perplexity.ai/), use your StoryEngine Audit Gate instructions if installed, paste this prompt, and bring back the full answer with its source links.” The packet must be self-contained if those instructions are not installed. Do not invent a marketplace URL or assume an installed skill is active.
- **Have me run it:** when this chat has a suitable Perplexity research connection or browser tools capable of reaching Perplexity, say “Reply **run the Perplexity check** and I can attempt this one check. You’ll handle sign-in if needed.” If access is not yet verified, say so briefly. Tool availability is not proof of authenticated access; distinguish an API research pass from the user's installed Audit Gate context. Do not call an ordinary host web search a Perplexity gate.
- **If unavailable:** keep the assisted heading but say “I can prepare and review the check here, but this chat cannot submit it to Perplexity. Use the manual route above.” If capability is uncertain, say it is unconfirmed instead of promising execution. Never claim installation creates a connection or quote unverified plan/fee requirements.
- **When it comes back:** explain the specific claim revisions and implications to check, and the appropriate next StoryEngine assistant/job if another structural pass is needed. Name what will be sent back: corrected premises, remaining uncertainties and the next analytical question. Do not invent a fixed assistant chain or force another run when a source correction suffices.
- **Status:** prepared; not run. Keep this distinct from evidence outcome: unresolved until checked. An unavailable, partial or unresolved check is never a passed gate.

## Approval, continuity and truthful results

A recommendation does not authorize execution. A clear **run the Perplexity check** authorizes the displayed packet for one pass. An explicit delegated Integration sequence may also authorize a Perplexity step if that provider and checking job are within its agreed scope; it does not authorize unrelated gates. Apply the scope rules in `workflow-handoff.md`. If both a StoryEngine run and a Perplexity gate are pending, an ambiguous “run” requires one short clarification of which step; do not silently run both. Preserve prior authorization for the same displayed step, the selected transfer method and the same claims across manual/assisted switches. Do not make the user repeat the research.

On failure, state the actual obstacle, retain the complete manual packet, and do not silently substitute another provider. If the user permits host research as a fallback, label it accurately and leave any specifically required Perplexity gate incomplete. After a result arrives, assess sources rather than treating model agreement as verification. Record what changed and what remains uncertain, then prepare the next appropriate StoryEngine question within the existing displayed-step or explicitly delegated approval scope.

## Preserve source scope in every packet

Carry each source with the claim, operator, market and time period it actually supports. Never attach a nearby URL to a different regional operator merely because both use the same product name. A supplied narrative without a matched link stays “supplied claim; source match unresolved”; do not fabricate a match. Separate regional facts into their own claim IDs and state missing support. Preserve the original wording and links before proposed corrections. This applies to both StoryEngine prompts and Perplexity packets.

## Mandatory source verification on return

Read `source-verification.md` before adopting returned findings or preparing the next packet. Inspect originals; keep inaccessible and uninspected findings explicitly provisional. Carry each premise’s source ID, scope and verification state forward. Use compact inline claim cards rather than a wide findings table.
