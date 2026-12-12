# Living research workbook

Use for a client's request to keep an investigation over time, add evidence, resume research in another chat or host, or produce a report from that investigation. Keep ordinary quick questions lightweight. The workbook belongs to the individual; it does not require an organization, shared drive, account integration or automatic synchronization.

For the interactive view and save controls, also read `interactive-workbook.md`. The original helper remains authoritative for research revisions and report checks; use `scripts/interactive_workbook.py` for the interactive HTML and bundle.

## Client experience

For the default Google Doc, follow `workbook-delivery.md`. The helper/ZIP instructions below apply to an explicitly selected portable workbook or secondary interactive view. For that route, offer a readable workbook plus one portable ZIP. The client can say “add this research,” “what changed?”, “continue from this workbook,” or “make a report for [audience].” Do the file handling for them when execution and file tools are available. Never ask them to run Python. Explain only: keep the newest workbook ZIP and upload it next time. A chat's memory is not the durable record. If files cannot be created, provide a structured continuation record and state the limitation; do not claim a workbook was saved.

## Research continuity

Read the current workbook before adding material. Preserve its identity, question, stable IDs and earlier events. Never silently replace earlier observations or merge conflicting accounts. Corrections require a reason and a new revision. Use separate sources, observations, hypotheses, analytical passes, findings and next actions. Reuse existing case/pass IDs in the text or an `external_id` field rather than treating imported work as a new gateway run.

StoryEngine supplies structure, scaffolding and analysis. Record a real StoryEngine pass with its exact output, assistant, menu choice, date and conversation URL when available. Suggested evidence within that output becomes an evidence lead until independently checked. The host connects evidence, tests interpretations, explains changes and designs useful outputs. Attribute each pass to `StoryEngine`, `host` or `researcher`; never invent a pass or convert a proposed prompt into a completed run.

A finding links to observations and their sources, relevant hypotheses, analytical passes and next actions. Keep source dates, URLs or uploaded filenames, scope and limitations. A changed source or observation flags dependent findings for review. Reassess those findings explicitly before including them in a report. State what survives, what changes, and what observation would discriminate between explanations.

## Portable helper

Use `scripts/research_workbook.py` when Python execution is available. It needs only the standard library. Run `--help` for options. Commands:

```
python research_workbook.py init --book research-r0.json --title "Investigation title" --question "Working question" --date YYYY-MM-DD
python research_workbook.py add --book research-r0.json --packet new-research.json --out research-r1.json
python research_workbook.py check --book research-r1.json
python research_workbook.py html --book research-r1.json --out workbook-r1.html
python research_workbook.py bundle --book research-r1.json --out workbook-r1.zip
python research_workbook.py resume --book workbook-r1.zip --out resumed-r1.json
python research_workbook.py report --book research-r1.json --packet report-selection.json --out report-YYYY-MM-DD-edition1.html
```

Save each revision to a new filename. The ZIP contains `research.json`, a readable `workbook.html` and short continuation instructions. The base helper HTML is a reading view. The interactive companion can append researcher notes in its open view; save the full updated record through the chat to retain those edits. Preserve old report editions separately.

An add packet has `expected_revision` (integer), `date`, `summary`, and `changes`. Each change has `kind`, `operation` (`add` or `revise`), `record`, and a `reason` for revisions. Kinds and stable ID prefixes: sources S001, evidence E001, hypotheses H001, passes P001, findings F001, actions A001. IDs may be supplied to support links within a packet. Each record requires `id` and `text`; useful fields are `title`, `status`, `refs` (array of IDs), `date`, `scope`, `limit`, `next_test`, `url`, `external_id`. Evidence must reference a source; reportable findings must reference evidence. Passes require `origin` and should preserve `raw_output` and available routing details. Statuses: open, supported, qualified, challenged, withdrawn, needs_review, complete. Supported means supported within stated scope, not certainty or causal proof.

For `revise`, provide the complete replacement record, preserving relevant earlier fields and links. Reassess each field rather than copying it mechanically: a new image inspection can make “image uninspected” obsolete in an evidence limit, finding, or pending action even when the main text is correct. Inspect the materialized current records after applying the packet. Preserve still-valid limits, replace superseded ones, and explicitly clear an obsolete field when needed. Check indirect dependencies too. The earlier record remains in history. Do not mark a finding reviewed merely to bypass a blocked export.

Example packet shape:
```json
{"expected_revision":0,"date":"2026-12-10","summary":"Added initial research","changes":[{"kind":"sources","operation":"add","record":{"id":"S001","text":"Researcher's uploaded interview notes","title":"Interview notes","status":"qualified"}},{"kind":"evidence","operation":"add","record":{"id":"E001","text":"Observation from the notes","refs":["S001"],"scope":"The interviewed sample","limit":"Not representative","status":"qualified"}}]}
```

## Verification records and older workbooks

For each source and evidence record, store a separate `verification` object. `status` is one of `unverified`, `provider_reported`, `unavailable`, `checked`. Checked records require nonempty `checked_by`, ISO `checked_at`, `locator` (passage/page/section or identifiable artifact detail), and `scope` (exact bounded support). For sources, checked means inspected; for evidence, it means the source supports the recorded observation at that scope. Use a reusable prior inspection only when its record is available and still applicable. Neither a source URL nor a provider claim alone is enough.

For example: `"verification":{"status":"checked","checked_by":"host","checked_at":"2026-12-11","locator":"uploaded interview notes, section 2","scope":"The supplied notes record this statement; not independent proof of the reported behavior."}`. This is a schema example, not a completed check to copy. Do not confuse `image_inspected` with evidence verification. See the status meanings in `source-verification.md`.

Absent verification in older workbooks means unverified. They remain readable and editable, but their findings cannot be exported as established conclusions until the supporting checks are recorded. Preserve history; add a revision rather than rewriting old events. Revising a source invalidates dependent evidence checks unless that evidence is explicitly reassessed in the same packet; dependent findings also require review. The helper validates recorded states and links, not the truth of the claimed inspection. Never fill verification fields merely to unblock export.

## Images and design

Follow `research-output-standard.md`: clear spacing, concise synthesis, meaningful colour, and evidence directly beneath the relevant visual. Include Culture Map archetype labels when that analytical structure applies; do not force a Culture Map onto every workbook. Add inspected source images only when they help explain a finding. Sources can contain `image_data` (embedded PNG/JPEG/WebP data URI), `image_inspected: true`, and `image_caption`. Caption crops and annotations accurately; retain the original and source identity. A generated image is an illustration, not source evidence.

The helper supplies an accessible base layout. Adapt the title, summary, meaningful charts and visual grouping to the research while retaining source links and status distinctions. Keep the working view expandable as the investigation grows. Present a short “what changed” summary in the chat; don't paste the whole ledger. Inspect the rendered output before delivery if rendering tools are available.

## Reports

A report is a dated selection from a workbook revision. Ask about audience or purpose only when they materially affect selection; otherwise use the requested context and state the assumption. Select reviewed supported or qualified findings, retain their caveats, alternatives, evidence and next tests. Do not promote an open hypothesis into a finding to fill a report. A useful report can explain what remains unresolved.

The selection file contains `title`, `date`, `audience`, and `finding_ids`. The helper creates HTML plus a snapshot containing selected research only. It refuses selected findings or supporting evidence/sources awaiting review, and all linked sources/evidence without a complete checked verification record. Unchecked material stays in the living workbook as research leads; it cannot substantiate a selected report finding. A report may discuss open hypotheses and limits explicitly, without presenting them as established conclusions. Check that the selected links include the necessary hypotheses, passes and next actions. The report snapshot omits unrelated workbook records, but review selected source text and raw pass outputs for material inappropriate for the audience before sharing. Full workbook ZIPs contain the investigation history and are for continuation, not automatic client distribution.

Keep the report's original revision and date when later evidence arrives. Create a new edition with a clear change note. For a report from the default Google Doc workbook, use an available document output unless the user requests another format. HTML is the portable-route default; use available document or presentation tools for PDF, Word or slides when requested, preserving the same checked content. Never promise an export format unavailable in the current host.

### Missing earlier reports

Preserving research history is different from preserving an issued report file. If an earlier report file is unavailable, say so. Any report rebuilt from an earlier workbook revision must carry “reconstruction” in its filename, heading and snapshot metadata, and in references from later reports and continuation notes. Do not describe it as the original, unchanged, preserved as issued, or byte-identical. Retain supplied original report files exactly; include reconstructions only when useful or requested.

### Compact report and research appendix

Default to a compact illustrated front followed by a clearly linked research appendix. Use `concise-report-front.md` and `source-image-recovery.md` in both hosts. Host-specific delivery mechanics may differ; evidence and editorial standards do not. The front should stand alone: the working question, current finding, useful source image or chart, a few evidence-linked data points, the main uncertainty and one next research move. Show what changed since the previous edition when relevant. Keep it readable as a single summary page where the content permits; do not shrink type or force a page count.

The appendix carries the fuller research trail: the relevant StoryEngine structure and what the evidence did to it, image details or a meaningful timeline, the evidence table immediately below its visual, competing explanations, sources and their limits, and the next investigation or ready gateway handoff. Preserve IDs and links between the front and appendix. Use spacious typography, restrained established colours and Culture Map archetype labels when a Culture Map is actually part of the analysis. Avoid a generic diagram just to fill the layout. This combination should help a reader grasp the pattern quickly and then inspect its basis.

Scope missing evidence to the material supplied or reviewed everywhere, including finding limits and gateway packets. Distinguish an observed design feature from its interpretation and from audience response. Do not assign an unknown effect a size or likelihood, or turn an earliest-found record into a first-ever claim.

Before delivery, check the actual saved current records, readable workbook, report and handoff for contradictions after updates. Inspect the rendered front and appendix for readability and source-image accuracy. Preserve every available earlier report file unchanged inside the continuation ZIP, including originals delivered separately in the previous turn. Include the new report and appendix, source assets or embedded originals, research.json and continuation instructions. Verify the archive opens and earlier events and report files remain unchanged. Package the full workbook for continuation; provide the selected report separately for the intended audience.

## Image recovery across revisions

Follow `source-image-recovery.md` when an unavailable image becomes available as a file. Preserve original assets and earlier reports, record the actual inspection route, and reconcile all current records and continuation notes. A source website can remain inaccessible while the supplied original is now inspected. These are separate facts.

## Opening-summary priority

For report fronts, apply `concise-report-front.md`. Its concise illustrated composition supersedes longer opening layouts; preserve methodological limits, image provenance and detailed evidence in the linked appendix.
