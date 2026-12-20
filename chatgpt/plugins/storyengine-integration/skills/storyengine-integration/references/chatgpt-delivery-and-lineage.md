# ChatGPT delivery and contribution lineage

Host file for the StoryEngine Integration 1.3.5 ChatGPT package.

Use for conversation-only delivery, context resumption or multi-pass attribution. These rules are portable; they require no plugin or connector.

Record method version and delivery mode from actual access: conversation paste, text attachment, persistent instructions or verified native skill. List relevant references as read, available but unread, or unavailable. Do not claim full-package execution from a portable prompt alone. Acknowledgement of an attachment does not prove installation or persistence.

Keep a compact handoff with question, scope, exact original or clearly marked summary, evidence IDs, first origins, accepted/rejected changes, confidence types, unresolved questions, exact pending prompt and actual execution status. On resume read the handoff and available source artifacts; do not infer retained context from a conversation URL or host name.

For each material claim across passes, retain: claim_id; text; epistemic_status; source_refs; first_seen_run_id; first_seen_span; parent_claim_ids; latest_run_id; latest_relation. First appearance describes analytical origin, not evidentiary support. A user observation, host hypothesis and assistant inference remain different kinds of material. Repeated or paraphrased claims keep their first origin. A new mechanism or meaningful extension gets a new ID with parents. Do not count a coached return as independent discovery.

Before accepting a returned response, validate material facts, thesis qualifiers, geometry, claim status and requested coverage. Preserve the raw response even when rejecting its claims. Report the actual delta: new, repeated, corrected, unresolved or no added value. If the remaining gap needs new evidence, do not route another assistant just to continue the loop.

For optional local storage, keep these fields beside the claims records described in [codex-workspace.md](codex-workspace.md), keyed by claim ID, without changing the claims file itself. In conversation-only mode retain the same provenance in a compact handoff; no file schema is required.
