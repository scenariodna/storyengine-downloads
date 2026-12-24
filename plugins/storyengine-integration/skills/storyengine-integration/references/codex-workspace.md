# Codex workspace adapter

Use this reference when Integration runs in a local client project, when setting up its records, or when resuming a saved pass. The method is defined by this skill and its references; this file adapts storage and execution to Codex.

## Establish the project

First check whether the user is actually working in a project folder. If the expected records are absent, the manual conversation workflow remains available. Do not invent existing records, overwrite an unrelated project, or require setup before a manual back-and-forth pass. Initialize local records only when useful and within the user's requested work. Local file access does not establish an assistant connection.

The workspace root contains `AGENTS.md`, `project/`, `inputs/`, `handoffs/`, `evidence/`, `analysis/`, and `deliverables/`. Paths in this file are relative to that root. Resolve skill scripts from the skill directory rather than assuming the shell is in it.

On first setup, read `project/brief.md` and `project/state.json`, identify actual file/search/code tools, and record the host/model if exposed. Use unknown for details the runtime does not reveal. Do not claim that seeing these instructions establishes a Sandbox or research-provider connection.

The baseline uses manual exports into `inputs/` and copy-ready prompts returned to the user. When no StoryEngine output exists, prepare a prompt for the appropriate current Sandbox assistant; the user can run it and return its result. Start from the question through a live connection only when that access is verified and the requested action is authorized.

Use the package's explicit skill path if another installed Integration copy causes ambiguity. Do not change global skills, accounts, model settings or plugin configuration just to run this workspace.

## Persist the research

Preserve original inputs. Save handoff prompts and raw returned responses with step IDs in `handoffs/`. For each step also record the menu choice label used and any flags from `scripts/check_response.py`, in the checkpoint step entry as `menu_choice` and `flags`. Keep host synthesis in `analysis/`, with an explicit before/after delta when the interpretation changes. Use meaningful filenames and link actual artifacts from the checkpoint.

Maintain the CSV headers supplied by the workspace. Use stable claim IDs such as C001 and source IDs such as S001. Separate multiple source IDs with `|` inside a claims row. Write CSV with proper quoting rather than splitting arbitrary text on commas. A source ID must resolve to an actual source row.

Claim fields:

- `original_text`: the preserved source formulation; revised wording belongs in notes or a linked delta.
- `origin_type` and `origin_ref`: who supplied the claim and the actual export/step it came from. Origin is provenance, not verification. `origin_ref` may be blank only when the user, client or analyst supplied the claim directly.
- `epistemic_status`: observed, inferred, hypothesis, or simulated (also written "simulated premise"; an invented trigger or outcome from a simulation; never high evidence confidence).
- `evidence_assessment`: supported, complicated, contradicted, unresolved, undetermined, or not_checked. Observed and supported claims need at least one source whose original was inspected (yes or partial); high evidence confidence needs a supported assessment and a fully inspected source. Until then, use not_checked and hold or revise.
- `structural_confidence` and `evidentiary_confidence`: separate ratings, with rationale in notes. Use unspecified for original confidence whose meaning is not known. Do not convert a numeric model score into a population probability.
- `source_ids`, `effect`, `disposition`, `analyst_notes`: evidence links, relational effect, proceed/revise/hold decision, and limits or adopted revisions.

For each source, save its title, publisher, URL or workspace path, publication date when known (YYYY, YYYY-MM or YYYY-MM-DD; otherwise unknown or undated, which is normal for archival and historical material), access date (required once the source is inspected), kind, whether the original was inspected, scope, what it establishes and its limitations. A URL from a search result is not proof that its content was inspected. Use ordinary URLs as durable references; host citation markers can supplement them.

`project/state.json` holds scope/cutoff, versions, actual host/provider, steps, gates, record paths, unresolved questions and a specific next action. Read the current record before updating it. Store no credentials or session tokens. Keep gate execution separate from evidentiary conclusions; unavailable research is not a passed check. Apply the detailed contract in `automation-and-evidence-gates.md` only when those gates or automated runs are part of the requested work.

At the end of substantive work, save changed records and the next action. State what was saved and what remains unresolved. If file writing is unavailable, provide downloadable files or a complete handoff for the user to save; do not claim persistence that did not occur.

Optional record validation:

```bash
python3 .agents/skills/storyengine-integration/scripts/validate_project.py .
```

The validator checks record shape, reference integrity, claims that exceed their inspected evidence, and incompatible completion states: a step marked complete needs its recorded coverage and its captured response (`response_ref`). Warnings (an undated source behind a supported claim, a partial or deferred step with no reason) do not fail validation. It does not judge source quality or decide whether a cultural interpretation is true.

## Resume

Read the brief and checkpoint, inspect the referenced records, reconcile unfinished external submissions against the observed remote state, and continue the first unfinished dependency within the user's authorized scope. Do not resubmit just because the previous call timed out. If the checkpoint and files disagree, preserve both and resolve the discrepancy before relying on a completion claim.

## Other hosts

Carry the brief, checkpoint, originals, ledgers and delta to the next host along with the portable method pack. If it cannot write files, the user must export and save the next handoff manually. Do not reduce the continuity record to a chat summary or silently change its IDs and confidence meanings.
