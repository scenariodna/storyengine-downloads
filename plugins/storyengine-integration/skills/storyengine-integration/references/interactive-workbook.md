# Portable living workbook

Read for “Start a workbook for this investigation,” “Add this to my workbook,” “Continue this workbook,” or “Create a report from my workbook.” These are direct actions within the current skill, not extra research menu choices. Use the learner/client context already established. A request to organize existing material does not authorize new research or a gateway run.

## One research record, useful views

Maintain the append-only schema in `scripts/research_workbook.py`. It is the same portable record used by Integration; Workshop uses it to preserve learning, not to route into commercial assistants. Every material addition or correction is a new dated event. Keep stable IDs, source links, original StoryEngine outputs, host interpretations, researcher reflections, uncertainty and reasons for corrections. Never fabricate empty sections. Missing verification means unverified. Never copy a demonstration case into a user's investigation.

Keep the substantive scenarioDNA summary, relevant inline map, evidence and clear next steps in the conversation. The interactive workbook supplements that analysis. It does not replace it with an attachment link. StoryEngine supplies structure and analysis; the chat interprets and checks claims; the researcher retains judgment. A suggested pass is not a completed one.

## Start, add, save

When Python/file tools are available, do the handling for the user:

```
python scripts/interactive_workbook.py init --book research-r0.json --mode integration --title "User's investigation" --question "Working question" --date YYYY-MM-DD
python scripts/research_workbook.py add --book research-r0.json --packet additions.json --out research-r1.json
python scripts/research_workbook.py check --book research-r1.json
python scripts/interactive_workbook.py html --book research-r1.json --mode integration --out workbook-r1.html
python scripts/interactive_workbook.py bundle --book research-r1.json --mode integration --out workbook-r1.zip
```

Use `--mode workshop` for learners, with `--module` on init when known. Reuse an existing record rather than initializing another. `--prior earlier-workbook.zip` on bundle preserves earlier report/attachment bytes; use it when an earlier bundle exists. Carry separately supplied earlier reports into the new bundle unchanged too. Never overwrite original research or report files. A JSON-only record cannot recover missing report files; disclose that gap.

An additions packet follows the approved helper: expected_revision, date, summary, changes. Record kinds: sources (S), evidence (E), hypotheses (H), passes (P), findings (F), actions (A). Each record has id and text; refs point to existing or same-packet IDs. A pass requires origin: StoryEngine, host or researcher. Add a complete replacement and reason to revise a record. Apply source/evidence changes through the helper so dependent checks/findings are flagged for review. This viewer only edits researcher notes; other research changes belong in the chat using the helper.

- Researcher reflections: passes with origin `researcher`, subtype `researcher_note`, full text and refs to a finding, evidence, hypothesis or none for the whole investigation. “Complete” means the note was recorded, not that its claims were checked. Never invent a learner's reflection.
- Analysis summaries: passes with origin `host`, subtype `analysis_summary`, a concise substantive reading in text, and refs to the research it interprets. Refresh in a new revision when warranted. The viewer labels an older summary for review after additions; it does not silently update conclusions.
- Culture Map: use findings with `placement` Residual/Dominant/Disruptive/Emergent/Unplaced only when that technique is actually used. Preserve title, origin, placement_state, signal_quote, x_cue, signifier_norm, code_status, counter_reading and evidence refs. Canonical axes/palette/archetypes remain fixed. No quadrant can be inferred from popularity or format novelty alone. No map is forced when no placements exist.
- Other techniques: retain all supplied technique-specific fields in the record and use the existing technique/map renderers and inline standards. Do not claim this first interactive viewer has a dedicated Johari, Greimas or futures interface. Do not lose those outputs when packaging the workbook.
- Actions: preserve prompt, manual_route, assisted_route and return_check when prepared. Assisted availability is checked in the current chat; the workbook cannot run a gateway or Perplexity.
- Source images: only embed inspected source originals with the approved image fields and captions. Do not invent documentary images or claim a source was inspected because a prior provider linked it.

## Host delivery and saving

Offer the complete ZIP (record, interactive view, continuation instructions) and a readable inline summary of changes. Prefer current host file tools. Claude can show a private interactive artifact when available; ChatGPT should retain the inline analysis and downloadable files, without promising that attached HTML executes in chat. Never publish an artifact or change sharing without authorization.

A file edited inside an artifact is a separate copy. Its primary button **Save through your chat** prepares the complete latest JSON. User copies it (manual Command-C/Ctrl-C fallback if needed), pastes into their private chat and uses the displayed save request. Return a downloadable file preserving that record exactly. A file attachment in chat is the save route when direct artifact downloads are blocked. Verify file creation; do not call clipboard contents or a download request a completed save. The user keeps the downloaded file and uploads it next time or in the other tool. If no file tools exist, give the complete copy-ready record and explicitly say it has not been saved.

Use Open saved record to reload the new file in the viewer. It refuses older, different-investigation or divergent histories. Reconcile divergent histories explicitly in chat, preserving both inputs; never bypass the guard. No automatic cross-host synchronization is implied.

## Notes, reports and learning

All notes appear in full at the selected revision; relevant notes are repeated beside linked analysis and in change history. Old revisions exclude later notes. Do not trim notes for layout. The chat gives a short what-changed summary, not the entire ledger.

Reports are dated selections from a specific revision, not the mutable workbook. Use existing report checks for established findings; open hypotheses may appear only as explicitly provisional material. Preserve the compact front, source-linked images when available, evidence details and report history. For Workshop, retain learner reflection, module boundaries, required name checks and the existing one-sheet/final-project routes. A workbook is not a completed assignment.

Workshop has two valid media: a portable workbook and an existing chosen notebook. Continue in the user's chosen medium. In Claude, retain the Google Docs/.docx semester-notebook route when requested or already in use; no connector is required for the portable option. Do not silently duplicate updates across both, claim synchronization, or replace the existing notebook. Save-only requests can organize supplied material without running a lesson or bypassing the entry gate for new teaching.
