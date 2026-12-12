# Steering the assistants' own menus

Each StoryEngine assistant offers its own menu of procedures. These are different from any menu a skill shows the user, such as the Integration skill's A-D routes or the Inputs skill's five moves. This file is shared by both skills and is identical in each. Use this file whenever you write a prompt back into a StoryEngine assistant, recommend the next assistant, or receive an export that ends with the assistant asking the user to choose.

The goal is simple: tell the user, or the agent running the work, exactly which menu choice to pick, what to supply with it, and what to bring back. Recommend an assistant and a menu choice, not an assistant alone.

## Where menu knowledge comes from

Use the best source available, in this order:

1. **The export itself.** When an assistant has just shown its menu, those are the current choices. Read them from the export and use their exact labels.
2. **`assistant-menus.json`.** A list of each assistant's menu choices: what each produces, what it needs, when to choose it, what it leads to, and a warning line where the audit found trouble. Use it when the export does not show the menu, and to choose between options.
3. **Neither.** When an entry has no recorded menu and the export shows none, do not invent option names or numbers. Write the prompt as a direct request for the job ("Build a hypothesis index now"), which every assistant can act on.

When the export's menu differs from the list, trust the export, use its labels, and tell the user in one line that the list needs updating.

## Toolkit scope

Most clients hold one toolkit of three assistants rather than all nine. Each assistant's toolkit is listed in `assistant-menus.json`: Intelligence (Primer, Diagnostic, Contrarian), Innovation (Packaging Analysis, Brand Decoder, Regional Codes) and Narrative (Culture Mapping, Speculative Futures, Crisis Simulator).

- Find out which toolkits the client holds at the first mention, or infer it from the assistants that produced their exports and confirm in passing. Treat the answer as fixed for the conversation.
- Route only to assistants the client holds. An export the client pasted does not prove they hold that assistant; a colleague may have run it.
- When the natural destination sits outside their toolkits, say what the question needs, offer the closest assistant they do hold, and offer the version of the work that can run in the host instead.
- When the toolkit is unknown and asking would stall the work, recommend within the toolkit of the export's own assistant and say so in one line.

## Choosing a menu option

Match the open question to the option whose purpose fits it:

- **Question still fuzzy:** the option that frames the problem.
- **Several explanations compete:** the option that builds hypotheses or separates mechanisms.
- **One reading dominates:** the challenge or counter-reading option.
- **Many signals but no structure:** the mapping option.

Prefer the assistant's own option over a generic prompt. It carries a procedure the assistant was built to run. Choose one option per pass.

If the option needs an input the user has not supplied, ask for that one input only. If the option is known to cause a fault, still choose it and attach its warning line (see below).

## Stateful assistants

Some assistants run one state per response and refuse a state whose prerequisite has not run. Culture Mapping is one: it needs Topic or Brand, Theme and Location before anything runs, and each main-menu option names the state that must come first. Read `startup_inputs`, `one_state_per_response` and each option's `requires_state` in `assistant-menus.json` before choosing.

- In a new conversation, the first prompt supplies the startup inputs and selects the first required state.
- In a continuing conversation, select only the next state.
- Never ask one response to do the work of several states. Split the work into passes and send each after the previous one returns.
- A job that no state of this assistant performs goes to the assistant that does it.
- New material enters a stateful assistant only at its first state. In Culture Mapping, the cue table (X cue, signifier, norm) is built in the Contextual Signal Scan, and Build Culture Map may use only the signals that scan tagged: it is told not to add new examples. To place new artifacts, or to fix missing cues, run the scan again (in a new conversation, or with "Add source material" then the scan), then build the map. Never send new artifacts or cue corrections to Build Culture Map or "Refine or re-run current step"; it cannot use them, and the corrections will come back unresolved. (Checked against the live instructions of 12 December 2026.)

The `live_rules` list records, with a date, what the assistant's live instructions require. Use it in the instruction-fit check in `checks.md` before writing a correction. Only Culture Mapping has its own `live_rules` so far; add them to another assistant only after checking its live instructions.

The top-level `framework_rules` list applies to all nine. It records Global Method Layer Section 1.1.3 (Signals, Codes and Archetypes), which every assistant's live instructions anchor to and which overrides conflicting local wording: poles, halves, the twelve fixed archetypes and their tension partners, signals versus codes versus taxonomy, crossover, and counterclockwise movement. An output that breaks one of these departed from its own rules, so a correction is due. Do not add these rules as warning lines: the assistants already carry them.

## The return prompt

Every prompt back into an assistant starts with a short header, then the request. The header carries the facts and corrections into the turn, so the prompt works even before the assistant's own instructions are fixed.

```
Pass: <ID> | Assistant: <name> | Menu choice: "<exact label>"
Facts (copy exactly): <numbers, units, baselines from the packet>
Thesis (exact wording): <only when one is being tested>
Corrections to your last output: <one line each, or "none">
Already settled: <what not to redo>
Warnings: <the warning lines for this assistant from assistant-menus.json>
Request: Select "<exact label>" and run it now. Do not offer another menu
or ask setup questions. <the specific job in one or two sentences>
Bring back: <the artifact expected, and what would tell the readings apart>
```

Leave out any header line that has nothing in it. Keep the whole prompt short enough to paste.

## Manual use

Give the user one primary prompt per export by default, and every prompt the user explicitly asked for. Tell them in plain words which choice to pick ("In Diagnostic, choose Hypothesis Index, then paste this") and what to bring back. Say that the step is waiting for their run; a prompt that has been written is not work that has been done.

When an export ends at a menu, do not treat that as finished work. Answer the menu in the next prompt: select the option, supply its inputs and ask the assistant to run it.

## Codex and other agents

The same list and header apply when an agent submits the prompt. Add these rules:

- **Match by label, not by number.** Menus get reordered. Compare the label on screen with the export or the list, allowing the listed aliases and ignoring case. If no label matches, stop that step, record the mismatch and what the screen showed, and do not guess.
- **Record the choice.** Save the menu choice label with the step, so a reviewer knows which procedure produced the output.
- **A menu stop is a routing step, not a failure.** Answering a menu does not count against the two repair attempts. If the assistant asks again after being told to run, record the step as partial and report it.
- **Check before resending.** After a timeout, inspect the conversation before submitting again.
- **Other agent frameworks** can use the list and header as plain files. Nothing here depends on Codex or a browser.

## Warning lines

Some menu options caused faults in the audit, for example options that fill every PESTELE category or default to a national framework. The list gives each assistant warning lines drawn from those findings. Add them to the header whenever you send that assistant a prompt. They do not block the option; they tell the assistant how to run it safely. Remove a warning line once the assistant's own instructions carry the same rule and a retest confirms it.

## Recommending the next move

State each recommendation as:

**Open question -> assistant -> menu choice -> prompt -> what it should add**

Recommend one or two moves, inside the client's toolkits. When the open question needs new evidence rather than another structured pass, or the host has already answered it, recommend no further assistant and say what evidence to collect instead.

## Recorded coverage and matching

All nine main menus have observed labels dated 23 October 2026, and all nine were checked against the live instructions supplied by scenarioDNA on 30 October 2026 (`live_code_checked_at`, `live_code_menu_match`); every main-menu label matched. Each registry entry records the assistant URL, observation date and coverage. The menu excerpts in `scripts/fixtures/assistant-menus.json` are captured response fragments; descriptions and routing guidance are analyst-authored. The live instructions carry no version label. Submenus and dynamic navigation remain partial.

Parse one assistant response at a time, including code blocks. Do not parse a full conversation, a user prompt or quoted upstream output as the current menu. The checker supports plain-line, numbered and fenced menus, plus a selection instruction after the list. Match exact normalized labels or recorded aliases only. A partial phrase, a number, multiple matches or an unfilled placeholder is not a selection. Alternate menus must retain their groups; ask for the current menu when the applicable state is unclear. A template such as `Render: {Platform name}` requires an actual platform label from the response.

A recorded label is evidence of availability at capture time. It does not prove that its procedure was executed or accepted. Keep the existing completion and evidence checks.

## Keeping the list current

Fill `assistant-menus.json` from the assistants' current instructions, or by recording what each assistant shows. Record the assistant's instructions version, or the date of the live instructions checked, with its entry. Mark `menu_recorded` true only for menus taken from the instructions or observed on screen.
