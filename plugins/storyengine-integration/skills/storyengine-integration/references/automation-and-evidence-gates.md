# Reliable gateway runs and evidence gates

Use this reference for authorized multi-assistant investigations, browser handoffs, automatic evidence checks, and resumed workflows. It adds execution discipline to the existing method. StoryEngine structures the cultural field; research tests factual claims and proposed relationships; the analyst judges the result. Do not turn this into an approval checklist for ordinary analysis.

## 1. Establish the run and actual access

Extract the requested question, geography, evidence cutoff, assistant sequence or analytical jobs, deliverables, horizons, and explicit provider requirements. Reuse choices and authorization already given. Do not show the A-D menu again when the request already selects the work.

Inspect available tools and connected sessions before choosing a path. Prefer a sufficient purpose-built connector; use authorized browser automation when needed. Follow the active browser tool's instructions and observe actual pages, controls and responses. Do not invent assistant URLs, selectors, provider capabilities, or successful connections. Route only among the nine assistants in `assistant-capability-map.md`.

Distinguish three capability states: available and verified; configured or visible but unverified; unavailable in this runtime. A plugin containing instructions is not proof of a live connection. Record a blocker only for the work that depends on it; continue useful independent work.

For Perplexity, distinguish:

- **Research connection:** API/MCP search or research tools can perform an evidence pass. Send the relevant StoryEngine method and claims with the request. Do not assume these tools load a plugin or project installed in the Perplexity user interface.
- **Existing Perplexity workflow:** using the client's StoryEngine plugin, project or Computer thread requires observing the selected context and verifying that its instructions are in effect. Reuse returned thread identifiers when supported. Being signed in or having a Computer connection does not establish plugin activation.

Use current tool schemas and official documentation when configuration is needed; do not hard-code product modes or model names. Connection setup is separate from this skill update. Do not manufacture credentials or silently substitute a different research provider when the user requires Perplexity. If Perplexity is optional, a host research fallback may continue, explicitly labeled with the provider actually used.

## 2. Keep a compact, resumable record

For a multi-step run, retain a local checkpoint in the authorized workspace when file tools are available. Otherwise maintain the same fields in a conversation handoff. Reuse and update the existing checkpoint; do not create a new investigation on every turn. Store only task-relevant material and never store credentials or session tokens.

Use stable identifiers for steps, claims, sources and gates. Each step records its assistant/provider, observed thread or chat reference, prompt or prompt-file reference, response or response-file reference, coverage and next action. Keep raw responses separate from host synthesis so the analytical lineage remains visible.

Example checkpoint shape (illustrative values, not an empirical biohacking finding):

```json
{
  "schema_version": 1,
  "run_id": "biohacking-pilot",
  "question": "What changes in responsibility should be investigated?",
  "evidence_cutoff": "2026-10-21",
  "requirements": ["2028", "2031", "2036", "red team for each horizon"],
  "connections": [{"provider": "perplexity", "state": "unverified"}],
  "steps": [{
    "id": "S03", "assistant": "Crisis Simulator", "status": "partial",
    "thread_ref": null, "prompt_ref": "prompts/S03.txt", "response_ref": "responses/S03.txt",
    "coverage": {"2028": "complete", "2031": "complete", "2036": "missing"},
    "repair_attempts": 0
  }],
  "claims": [{
    "id": "C01", "origin_step": "S03", "text": "A proposed dependency needs testing.",
    "kind": "hypothesis", "source_refs": [], "gate_ref": "G02"
  }],
  "gates": [{"id": "G02", "execution": "not_run", "disposition": "hold", "reason": "Evidence not yet checked."}],
  "next_action": "Request the missing 2036 section in the existing assistant conversation."
}
```

Step states: pending, running, partial, complete, deferred or blocked. Gate execution states: not_run, running, complete, partial or unavailable. Retain a reason for deferred, blocked, partial or unavailable states. Use complete only for observed output that meets the requested scope; a sent prompt or loading indicator is not completion.

On resume, inspect the saved references and current external state, reconcile interrupted or pending calls, then continue the first unfinished dependency. A checkpoint cannot prove that a remote submission succeeded.

## 2a. Menus and response checks during a run

Use `assistant-menus.md` for every submission. Select menu choices by their label, never by their number. If no label on screen matches the planned choice, stop that step, record what the screen showed, and do not guess. Record the selected label with the step. Answering an assistant's menu is a routing step, not a repair attempt; if the assistant asks again after being told to run, mark the step partial.

After capturing each response, run the arrival or return check in `checks.md`. When code execution is available, also run `python3 scripts/check_response.py <response> --assistant "<name>"` and attach its flags to the step. A step that finished running feeds the next step only after its checks are reviewed and the result is accepted.

## 3. Check coverage and recover incomplete work

Before advancing, compare the received output with the user's requirements. Check requested horizons, taxonomy coverage, internal disagreements, external pressures, scenario assumptions and red-team work as applicable. A heading alone does not satisfy its requested analysis. Do not demand a fixed taxonomy size unless the user or agreed task specifies one; label provisional categories and distinguish subcultures, audiences and institutional roles.

For an incomplete response, request only the missing material in the existing conversation and retain the original response. Reduce the requested batch size when truncation recurs. As a default, make up to two targeted repair attempts per incomplete step; adapt only when there is a concrete reason and record it. If it remains incomplete, report the gap and continue independent work. Host-written additions may fill an analytical gap when appropriate, but must be labeled as host synthesis rather than completed gateway output.

Before retrying an uncertain submission, inspect the conversation or returned operation state. Do not resubmit merely because a call timed out. Reconcile existing work first, using an idempotency mechanism when the tool supplies one. Respect rate limits and explicit retry guidance; avoid repeated rapid polling. If authentication or access fails, preserve progress and identify the required user action without repeatedly requesting it. Do not create new chats to evade limits.

## 4. Apply evidence gates at meaningful transitions

Proactively recommend relevant checks at these transitions, scaled to the task, using `perplexity-gate-handoff.md` for the explicit manual/available-assisted choice. Automatic execution still requires authorization for the displayed packet:

| Gate | Question | Work it controls |
| --- | --- | --- |
| After framing | Are factual premises correctly stated, and are proposed meanings researchable? | Which claims may be carried forward as observed; which remain interpretations or hypotheses. |
| Before scenarios | Which drivers and dependencies have current support, contrary evidence or unresolved boundaries? | What is evidenced background versus an explicit condition of the simulation. |
| Before delivery | Do material factual assertions have accessible support, correct dates/scope and defensible wording? | Claims presented as established in the report, deck or article. |

Do not rerun unchanged claims at every gate. Recheck when new evidence, a material revision, an expired time window or a new use makes it necessary. A simple sourcing request may need only one relevant gate.

Build the research packet around stable claim IDs, the original StoryEngine formulation, claim kind (observed, inferred or hypothesis), geography, time window, source references already available, and the decision that depends on the claim. Request direct support, counterevidence, boundary conditions, alternative explanations and source dates. Do not ask another model to merely agree with the frame.

Use this copy-ready request with the provider and tool actually available:

> Test the supplied StoryEngine claims against current external evidence through [cutoff], for [geography]. Preserve each claim ID and original wording. Separate factual support from support for its cultural interpretation. Prioritize primary sources and direct cultural artifacts; inspect original sources rather than relying only on search snippets or another AI summary. For each material claim return source URLs, dates, a short account of what each source establishes, counterevidence or alternative explanations, an evidence assessment, and a disposition with revised wording if needed. Do not infer adoption, prevalence, causation or future outcomes from announcements or isolated examples. State inaccessible sources and unresolved questions explicitly. Keep structural confidence separate from evidentiary confidence.

The returned evidence record should include:

| Field | Required meaning |
| --- | --- |
| Claim ID and original text | Link to its actual source assistant/pass and preserve the before-state. |
| Source records | URL, publisher, publication/update date when available, access date, and what was actually inspected. Use unknown when a date is absent. |
| Factual finding | What the source establishes, bounded by population, place, time and method. |
| Interpretive effect | Supports, complicates, contradicts, reframes or opens a question about the proposed relationship. |
| Evidence assessment | Supported, complicated, contradicted or unresolved, with reasons. |
| Disposition | Proceed, revise or hold, with next action and wording that may be used. |

Before adopting material conclusions, inspect the supporting original sources in the host. If originals remain inaccessible, record that limit rather than claiming source verification. Sources that repeat the same announcement are not independent corroboration. Agreement among models is not evidence. An announcement can establish a capability or positioning without proving uptake, efficacy, coercion or cultural prevalence.

## 5. Decide what can proceed

- **Proceed:** support is adequate for the specific, bounded assertion and its intended use. An unresolved future assumption may also proceed explicitly as a hypothesis; that does not verify it as fact.
- **Revise:** correct or narrow the wording, split fact from interpretation, or change a dependent conclusion. Recheck materially changed factual premises before presenting them as established.
- **Hold:** do not promote the claim to established fact. Preserve it as an open question or explicitly conditional scenario assumption where useful; hold dependent factual conclusions until the gap is resolved.

Keep execution state separate from disposition. An unavailable Perplexity call is not a completed gate; a completed call can still leave a claim unresolved. If a required provider is unavailable, identify that limitation and hold dependent certification while progressing independent work. Do not describe a partial deliverable as fully verified.

Absence of evidence is not disproof. Evidence that an event occurred does not by itself validate its cultural interpretation. Future crises are simulations, not observable events to fact-check; gate their present-day premises and keep their invented triggers and outcomes labeled. Never convert structural confidence into evidence confidence or an invented forecast probability.

## 6. Return the result and the delta

Feed material corrections and unresolved questions back to the appropriate StoryEngine assistant within the authorized workflow. Supply claim IDs, bounded evidence and a targeted analytical question, rather than a generic request to rewrite. Apply `structural-pressure-test.md` before adopting a material change to the original frame.

Before final delivery, check requested coverage and source links, identify gaps and provider fallbacks, and retain the resumable checkpoint. State which assistants actually ran, which checks completed, what remains inferred or hypothetical, and what changed from the original frame. A skill update, saved configuration or successful connection is not an end-to-end integration test.

## Adapter references

Check current capabilities before setup; these are documentation references, not proof that a tool is connected in this session:

- [OpenAI plugin architecture](https://developers.openai.com/plugins/concepts/plugins): instructions and external tool connections are separate capabilities.
- [Perplexity research MCP](https://docs.perplexity.ai/docs/getting-started/integrations/mcp-server): search/research connection and authentication.
- [Perplexity Computer MCP](https://docs.perplexity.ai/docs/getting-started/integrations/computer-mcp-server): continuing external work with returned thread references. Verify availability of the client's installed StoryEngine instructions separately.

## Mandatory source verification on return

Read `source-verification.md` before adopting returned findings or preparing the next packet. Inspect originals; keep inaccessible and uninspected findings explicitly provisional. Carry each premise’s source ID, scope and verification state forward. Use compact inline claim cards rather than a wide findings table.
