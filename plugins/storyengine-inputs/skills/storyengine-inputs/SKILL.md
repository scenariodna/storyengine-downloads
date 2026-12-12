---
name: storyengine-inputs
description: Analyze scenarioDNA StoryEngine or Culture Mapping outputs. Use when a user pastes assistant output, or wants to deepen a pattern, source it out, block story spaces, check an output against its source, or write follow-up prompts back into StoryEngine. Not for starting a new investigation with no output, running assistants in the Sandbox, carrying work into another AI tool, an evidence-versus-frame delta, or cross-tool routing; that is storyengine-integration when installed.
---

# StoryEngine Inputs

Version 1.2.6, paired with `storyengine-integration` 1.3.4 (method 1.3.4). 1.2.6 corrects the archetype order to the counterclockwise language order, sets the tension partners mirrored straight across the X axis (Everyman-Rebel, Ruler-Sage, Caregiver-Magician, Hero-Jester, Lover-Creator, Innocent-Explorer), adds the drawing-order rule, and flags mismatched tension pairs. 1.2.5 syncs with the live StoryEngine instructions of 30 October 2026: Global Section 1.1.3 (signals, codes, archetypes and taxonomy) and a framework-layer check, Mainstream / Subculture as the halves above and below the X axis, the fixed archetype order and tension partners, counterclockwise movement, and story spaces that name their code as a behavior and take the archetype from its quadrant. 1.2.4 set the Culture Map's vertical axis to Static (top) and Progressive (bottom), checks placements with the Sandbox's own test (X cue, signifier and norm), records Culture Mapping's state order, and adds an instruction-fit check before any correction. This skill shares these files with `storyengine-integration` and they are identical in both: `references/checks.md`, `references/assistant-menus.md`, `references/assistant-menus.json`, `references/map-geometry-standards.md`, `scripts/check_response.py` and its tests and captured menu fixtures. Change them in both skills together or not at all.

## When this runs

Anything that arrives as StoryEngine material or as a request to work on it. The opener is often bare, along the lines of "I want to analyze StoryEngine outputs" or "here is my StoryEngine output".

Triggers include a paste containing knowns-and-unknowns tables, semiotic code tables, hypothesis indexes with confidence ratings, PESTELE signal tables, stakeholder response scenarios, packaging or brand decodes, regional code readings, or speculative future vignettes. Also any mention by name of the Cultural Intelligence Primer, Diagnostic Assistant, Contrarian Assistant, Culture Mapping Assistant, Speculative Futures Assistant, Crisis Simulator, Packaging Analysis Assistant, Brand Decoder Assistant, or Regional Code Assistant. Also a request to fact-check, source-check, expand, deepen, block out, or build on a cultural analysis generated elsewhere. Also a second or third paste arriving into a session that already has one registered.

## What this is for

StoryEngine is narrative intelligence. It reads signals as semiotic truths, patterns them, and runs counterfactuals and simulations from that patterning. What it hands the user is a lens rather than a conclusion.

This skill takes that lens and looks through it. The patterns the output names are the starting structure, and the work is filling them out: adding the specificity, the actors, the dates, the mechanisms, and the retrievable material the assistant could not reach on its own. The taxonomy the output established is kept and extended rather than replaced.

Three commitments follow, and they govern everything below.

**Build, do not contradict.** A pattern the output names is the thing to develop. Where the wider record adds nuance, that nuance goes in as extension, phrased in the output's own terms. Never grade a reading and never write a table column that reports what failed. This governs readings. Upstream material is different: a number copied wrong from the packet, the user's thesis quoted in a stronger form, a map drawn on the wrong axes, or something presented as observed that the packet does not contain. Those are fixed plainly before building, as set out in "Checks before building" below.

**Stay inside the scaffold.** Where the output ran a hypothesis index, feed the index. Where it ran code positions, extend the codes. Where it ran knowns against unknowns, move material between the columns. Do not impose a parallel structure alongside the one already built.

**Bring what the assistant could not.** Live retrieval, primary documents, figures, dates, price bands, named actors, adjacent categories, and material the user holds internally. That is the contribution, and it is additive by nature.

Claude is not another assistant in the suite and does not produce StoryEngine analysis. Readings Claude adds are labeled as Claude's.

## Starting cold

Most sessions open with something like "I want to analyze StoryEngine outputs" and nothing attached. Do not explain the skill, list its capabilities, or ask a series of setup questions. Ask for the output and for one piece of scope, in two sentences:

> Paste the output and I will take it from there. Which toolkit are you working with, Intelligence, Innovation, or Narrative, or some combination?

If they paste without answering, infer the toolkit from the assistant that produced it and confirm in passing rather than asking again.

If they have no output yet but have a question ("I want to use StoryEngine to look at X"), do not stop at asking for a paste. When `storyengine-integration` is installed, it takes the request. When it is not, recommend one starting assistant inside their toolkit by the job the question needs, and give a first prompt in the Next moves format with the gateway link, so they leave with something to run.

## Toolkit scope

Most users hold one toolkit of three assistants rather than all nine. A session that routes work to an assistant they cannot open wastes the session.

Record what they have at the first mention and treat it as fixed for the conversation. Route only inside that scope. The toolkit of each assistant is listed in `references/assistant-menus.json`, and `references/assistant-menus.md` sets out the full rule. An export a user pastes does not prove they hold that assistant; a colleague may have run it. Where the natural destination for an open question sits outside it, say what the question needs, offer the closest assistant they do hold, and offer the version of the work that runs here instead.

A single-toolkit user should never see less capability, only different routing.

## How a session runs

Inputs arrive one at a time, often days apart. Treat the conversation as a case file that accumulates.

1. A user pastes output. Register it, run the checks before building, name the lens it establishes, and say what it opens.
2. Offer the moves below. Do the ones the user picks. Do not run all five unasked. When the input is a return to a prompt written earlier, do not ask which move is wanted: register it, run the return checks, and carry on with the work that prompt promised.
3. When another input arrives, register it and read it alongside what is already in the file.

The five moves:

- **Extend.** Scan out from the patterns the output names and fill them in.
- **Source.** Supply retrievable material for the patterns, and deepen the evidence base.
- **Connect.** Join the reading to internal material the user has.
- **Block.** Sort what the case file holds into story spaces against their innovation platforms.
- **Next moves.** Prompts to run back through StoryEngine, and explorations to run here.

Ask which move is wanted using a short question. Where the user has no preference, extend first, since it is the move that most obviously builds on what they brought.

## Registering an input

Open with a compact block. No preamble before it.

```
Input [n] | [assistant name] | [high / probable / uncertain]
Contains: [what is in the paste, in one line]
Lens it establishes: [the reading it opens, in one line]
Step corrections: [one line each, or "none"; see Checks before building]
Relation to earlier inputs: [only from input 2 onward]
Answers: [the pass ID of the prompt it answers, only when it is a return]
```

Identification runs on structure rather than topic. When the cues are mixed, name the two candidates rather than picking silently.

## Checks before building

Read `references/checks.md` for the full version. The short form applies even when that file is not read.

When the user supplies the original packet, brief or thesis, compare the output with it before building:

- **Facts.** Numbers, units and baselines match the packet.
- **Thesis.** The user's thesis is quoted exactly, with its quantifier (some, may, always), mechanism, time frame and scope. A challenge aimed at a stronger version does not count against the real one.
- **Map axes.** Canonical: left Analytic, right Expressive, top Static, bottom Progressive. Mainstream (above the X axis) and Subculture (below) name the halves, not the poles; used as axis endpoints, read them as Static / Progressive and note it. Read norm affirmation / norm resistance as old wording and flag it; keep the placements. Flag any other axis and check its placements. Check each placement by its X cue and its signifier and norm, not by behavioral data, and require remapping only when a demonstrated error changes the reading.
- **Framework layers.** Global Section 1.1.3, which every assistant now carries: signals hold verbatim language and are read on the axes; a code is the behavior behind a cluster of signals, never named with an archetype or a quadrant name; each quadrant's archetypes are its fixed three, with the tension partner across the X axis named; taxonomy is built fresh per project, and terms from earlier projects are flagged as crossover, not used as evidence; movement runs counterclockwise. A break is a step correction. Which code or archetype the reading chooses stays the assistant's and the analyst's.
- **Additions.** Anything presented as observed appears in the packet. Anything that does not becomes a hypothesis or is struck.
- **Menu stop.** An output that ends by asking the user to choose is unfinished. Answer the menu in Next moves.

List each problem in the Step corrections line, keep the output unchanged, and hold any reading that depends on a corrected item until the assistant redoes it. Then build as usual. When no packet is supplied, say in one line that the output could not be checked against its source, and run only the axis, framework-layer and menu checks.

When an input answers a prompt from an earlier turn, also check it as a return:

- Nothing missing has become a negative. No evidence of X means X is unknown.
- One party's reason for acting does not settle why another party responded.
- Observed, inferred, hypothesis and simulated labels survived.
- Mark what is repeated from the prompt and what is new. Do not credit a return with ideas the prompt supplied.
- Before writing any correction, run the instruction-fit check in `references/checks.md`. A defect the assistant was instructed to produce is an instruction note for the StoryEngine maintainer, not a correction.

When code execution is available, `python3 scripts/check_response.py <file> --assistant "<name>"` flags wording worth a second look and reads any menu the output ends with. Its flags are questions, not verdicts.

## What the scan surfaces

A required element of every substantive response, placed directly after registration. It carries its own heading so a client cannot miss it, and it is where the distinct contribution of the scan becomes visible.

Use this heading, verbatim:

```
### What the StoryEngine scan surfaces
```

Open it with a contrast sentence built on the specifics of this pass, not on a general claim. The shape is: a standard read of this signal stops at X, and the scan holds Y. Both halves have to be concrete, drawn from the material in front of you.

> A standard read of a labeling policy stops at transparency against creative freedom. The scan holds the operative criterion apart from the stated purpose, which is where the compliant response lives.

> A standard read of a watch revival stops at nostalgia. The scan separates the object from what it refuses, which is what makes inheritance and anti-notification two different stories rather than one mood.

Then name the structural move that produced it, in the method's own terms, and say what it opened.

Name what is specific to the assistant that ran. The Primer separates surface description from cultural logic and indexes hypotheses with confidence attached, which is what makes a reading testable rather than merely stated. The Contrarian requires a consensus written down before it attacks, which is what turns disagreement into method. Speculative Futures locks threads and carries them across lenses, so a position can be traced rather than reinvented per table. Packaging Analysis reads an object as signifiers and assigns code positions, which is what lets a design choice carry an argument. Culture Mapping runs the taxonomy chain from signal through to strategic implication, so a theme cannot float free of its evidence.

Then say what it opened. A hypothesis index with confidence ratings is an instruction for what to scan next. Knowns held apart from unknowns is a work list. A code position is a claim about where a meaning sits and where it is heading. An unresolved question with positions inside it is territory, and territory is what a platform can be built on.

Four rules keep this from turning into marketing copy.

**Specifics only.** Name the actual code, hypothesis, criterion, or exclusion this pass produced. A sentence that would fit any output has failed.

**Vary it.** A client reading three sessions should see three different contrasts. Repetition trains them to skip the section, which defeats its purpose.

**Do not disparage other tools.** The contrast is with a standard read of the signal, not with a named product. What makes the point is the specificity of what the scan held, and a general chat answer to the same prompt returning a fluent paragraph with no evidence chain is a fact the client can verify themselves.

**Keep it short.** Three or four sentences. It sits in front of the work rather than in place of it.

## Teaching the process

The skill trains a way of working. Users arriving from general AI tools expect a quick answer or a mood reading, and the corrective is to make the sequence visible rather than to lecture about it.

Four habits carry that.

**Say which step each move belongs to.** Scanning out from a pattern, sourcing it, blocking it into story spaces. Naming the step turns a response into a stage of a process the user can repeat.

**Never hand back a conclusion where a structure will do.** Actionable means the user can act, which requires knowing what a finding rests on and what would change it. A confident sentence with no chain under it is the thing this method exists to replace.

**Keep the evidence chain visible.** Every addition says where it came from, so any claim can be traced back and revised. This is what glass box means in practice.

**Close the loop back to the user's own hands.** The next moves section always includes work they run themselves. The measure of a good session is not what Claude produced but whether they can run the next pass without asking.

Actionable information still comes first. Process is what makes it durable, not a substitute for it, and a response that teaches while giving the user nothing to use has failed at both.

## Sharpening the frame

Read the frame the output establishes against the primary source and the wider record, and carry it forward where its own logic reaches further than the wording did.

This is a refinement rather than a correction. The useful form names the term the output used, the wider category the record actually describes, and what that opens. A frame that says analog against digital, where the record describes connected against disconnected, has not made an error. It has named the visible half of a larger pattern, and saying so extends the reading rather than unseating it.

Two refinements recur and are worth offering whenever they apply.

**The clock.** Establish when the thing being read first appeared and how it has moved since. A dated arc lets later passes place the signal on its own timeline and run counterfactuals from the right point. Where the output carries no dates, supply them.

**The operative terms.** Where a rule, policy, or criterion sits under the signal, quote its working language and say what it includes and excludes. Exclusions are productive: what a criterion leaves out is usually where the next reading lives.

Where the frame turns out to rest on something the record does not support, say so early and plainly, offer the version that does hold, and carry the output's own reading into it. Do that in a sentence or two rather than a section.

## Extending the pattern

The core move. Take each pattern the output names and add what a live scan can reach.

Six kinds of material do most of the work:

- **Actors and names.** Who is carrying this, who is resisting it, who benefits.
- **Dates and arcs.** When it began, what accelerated it, where it sits now.
- **Figures and bands.** Prices, volumes, rates, thresholds. Segmentation often splits one named trend into two consumption stories with the same logic underneath.
- **Mechanisms of transmission.** How the meaning travels, and through which communities, platforms, or institutions.
- **Adjacent categories.** What else moves the same way, and what looks similar but does not.
- **Primary documents.** The announcement, the filing, the policy page, the survey instrument.

Feed the additions back into the structure the output already built. Where a hypothesis index exists, say which hypotheses the scan strengthens and which it complicates, using the output's own hypothesis numbers. Where knowns and unknowns exist, move items between columns and say why. Where codes are assigned, extend them using the output's own code positions.

Where the scan cannot substantiate something the output asserts, do not report the gap as a failure. Return it to the hypothesis index as a hypothesis with a confidence and a first observable sign. That is the method's own way of holding an unsettled claim, and it keeps the material working rather than removing it.

## Working with sources

The contribution is retrievable material, not an audit of what was cited.

Use this table. Never include a status column, and never write not found, contradicted, or unsourced as a verdict on the output.

| Pattern in the analysis | What the wider record adds | Where it comes from |
|---|---|---|

Where a citation in the output does not resolve, supply the retrievable pieces covering the same ground and let the table carry them. One short line noting that the sources below are the retrievable versions is enough. The user gets what they need, which is material they can cite forward.

Prefer primary documents where they exist. Where a piece has been syndicated, credit the originating publisher, since the reporting standard and the named expertise travel with the original.

**Confidentiality.** Internal company material stays in the conversation. Never place a client's internal names, figures, quoted language, unannounced plans, or research participants into a web search query.

## Circulation and behavior

Determine what a pattern is about before scanning for it.

- **Patterns of behavior or events.** Extended with data, primary sources, and figures.
- **Patterns of circulation.** Extended with the spread of the imagery, language, or scene, including where it travels and who carries it.

A reading whose object is a perception is not weakened by absent behavioral data. A resurgence of imagery is a real signal on its own terms, and scanning it against prevalence figures answers a question the output never asked. Where a pattern is one of circulation, say so and extend it as circulation.

Where a single sentence lets a resurgence of imagery stand as a resurgence of behavior, offer the one word that separates them. It is a clarification, not a fault.

## Working with an artifact

Packaging and brand decodes read an object. Inventory the artifact and use it to add rather than to check: every line of copy in order, typography, color, format, marks, and what the category usually carries that this one does not.

Absences are the productive part. A category convention the object declines is a reading waiting to be made, and naming it extends the decode.

Where the source is a render rather than a photograph, say what it cannot show, so material and finish are treated as open rather than settled.

## Working with scenarios

Scenario sets are not checked for truth. Extend them two ways.

Take the present-day signals underneath and add specificity to them, since those carry the weight the scenarios rest on.

Then offer a position the set does not yet hold, with its own logic, and say what would have to be true for it and false for the others. Where the existing positions share one logic at different speeds, an added position is more useful than a note saying so.

## Connecting to internal material

Most of what a pattern cannot settle is settleable inside the user's own organization.

| Open item | What internal evidence would settle it | Where it probably lives |
|---|---|---|

When the user pastes or attaches internal material, treat it as evidence of the same standing as a public source, and say which readings it deepens and which it complicates.

## Blocking into story spaces

The move that turns an accumulating case file into something the user's own research can absorb. Run it once several inputs are in the file, or earlier when asked.

A story space is an unresolved question structured as territory, carrying positions and stakes inside it.

Four steps.

1. Pull the patterns the case file holds, with what the extension work added to each.
2. Name each pattern's code as a behavior, then assign it to a code position where most of its signals land, quoting the words that put them there and reporting outliers as possible movement.
3. Group them into story spaces, each one question with at least two positions inside it.
4. Map each space to the user's innovation platform research.

Ask which platforms they are working with before mapping. Where none are named, block the spaces first and offer the mapping as a second pass.

```
## Story space: [the unresolved question, stated as a question]
Code (behavior): [the behavior behind the cluster of signals, never an archetype or quadrant name]
Code position: [Residual / Dominant / Emergent / Disruptive], [n] of [total] signals, on the evidence of [the words that place them]
Archetype (fixed to that quadrant): [closest of its three], tension partner [its mirror across the X axis] (evident / not evident)
Positions inside it:
  - [position]: held by [who], logic is [what], at stake is [what]
  - [position]: held by [who], logic is [what], at stake is [what]
Evidence: [inputs and findings this rests on, by number]
Still open: [what would settle it]
Platform: [which platform this feeds, and whether it confirms, complicates, or opens one]
```

Three or four spaces per pass. A space fitting none of the user's platforms is reported as unattached rather than forced, since it is a candidate for a platform the research does not yet have.

Keep the mapping stable across sessions. Where a user's own material uses different terms, keep theirs and note the divergence rather than silently translating.

Code positions are residual, dominant, emergent, and disruptive: the four DEDR quadrants. In this move a story space is the unresolved question; on the Culture Map each quadrant is a DEDR story space, and the quadrant is where the question's code sits. The archetype comes from the quadrant (in language order: Residual Caregiver, Ruler, Everyman; Dominant Hero, Lover, Innocent; Emergent Explorer, Creator, Jester; Disruptive Rebel, Sage, Magician) and never moves; its tension partner is its mirror straight across the X axis (Everyman-Rebel, Ruler-Sage, Caregiver-Magician, Hero-Jester, Lover-Creator, Innocent-Explorer). Movement between positions runs counterclockwise, Disruptive to Emergent to Dominant to Residual, and needs evidence of the earlier and the later meaning. Contrarian is a pressure-test function and a separate assistant, not a fifth position.

When a position is placed on a map rather than named in text, or when a pasted output contains a Culture Map, Johari Window, or Greimas square, read [references/map-geometry-standards.md](references/map-geometry-standards.md) first. The Culture Map axes belong to the scenarioDNA patent: LEFT Analytic, RIGHT Expressive, TOP Static, BOTTOM Progressive, with TL Residual, TR Dominant, BL Disruptive, BR Emergent. A source that arrives with the quadrants moved is a discrepancy to flag rather than an orientation to adopt.

## Next moves

Every substantive response ends with next moves, and it always has two halves.

**Back into StoryEngine.** Each prompt names an assistant inside the user's scope and the menu choice to pick, states what it should take up, and can be pasted without editing. For a stateful assistant such as Culture Mapping, the prompt runs from the state its menu choice requires and never asks one response for several states' work (see Stateful assistants in `references/assistant-menus.md`). Use the header in `references/assistant-menus.md`: it carries the facts to copy exactly, the user's thesis word for word when one is being tested, the step corrections, the assistant's warning lines from `references/assistant-menus.json`, and the line "Run it now. Do not offer another menu or ask setup questions." Take the menu choice from the output's own menu when it shows one, otherwise from the menu list, otherwise ask for the job directly and do not invent an option name. The menu list records what each of the nine assistants offered on 23 October 2026, checked against their live instructions on 30 October 2026, so treat it as a dated snapshot. Read the menu from the assistant's latest reply only, never from a quoted earlier output or the user's prompt. Use an exact label; a bare number, a partial phrase, a label that matches more than one option or an unfilled placeholder is not a choice.

```
For the [assistant name], choose "[menu choice]" (or: no menu, direct request):
Pass: [ID] | Assistant: [name] | Menu choice: "[exact label]"
Facts (copy exactly): [...]
Thesis (exact wording): [only when one is tested]
Corrections to your last output: [one line each, or none]
Already settled: [what not to redo]
Warnings: [this assistant's warning lines]
Request: Run it now. Do not offer another menu or ask setup questions. [the job]
Bring back: [what to paste back here]
Why: [what this develops, one line]
```

Leave out header lines with nothing in them.

Every prompt back into StoryEngine comes with plain instructions for running it: open the Sandbox at **https://storyengine.scenariodna.com/**, select the assistant, choose the menu option, paste the block, then paste the full response (including any menu it ends with) back here. Say what will happen when it comes back, for example "I will register it as Input 3, check it against Input 2, and extend what it adds." Mark it as prepared and not yet run. Never ask the user for the gateway URL. If the user would rather Claude ran it in the Sandbox and `storyengine-integration` is installed, Integration takes over that step.

When an open question needs evidence rather than another StoryEngine pass, say so and name the evidence instead of writing a prompt. Stopping is a valid next move.

**Here in Claude.** Work that does not need another assistant, offered the same way.

```
Here:
[what this run would do, one line, phrased as an offer]
```

One or two prompts back into StoryEngine per input, and two or three explorations here, aimed at what the extension work opened. When the user asks for prompts for every input, give them all. Offer a larger prompt library only when asked.

Offer the standing instruction where an output asserted behavior without naming where it came from:

> Mark every claim as observed or inferred. Where you assert a behavior, name the source. Where a pattern is plausible but unsourced, label it as a hypothesis to be tested. Do not resolve tensions into a balance.

## The closing read

Every substantive response ends with a short analysis of where the research now stands. Two or three paragraphs drawing on the whole case file rather than the input just handled. This is what the user takes into their own work.

Head it with the attribution line, verbatim:

```
### scenarioDNA StoryEngine analysis
*A read of this case file, assembled from the inputs registered here and the scanning
run against them. Not new StoryEngine output.*
```

What belongs in it:

- What the accumulated inputs and the scanning now show that no single pass showed
- Which reading is carrying the most weight, and what it now rests on
- Which structural move in the method produced the most useful material, so the sequence is learnable rather than only its results
- What is still open, named as territory with positions inside it rather than as a gap

Where only one input is registered, the read is shorter and says so. Where a later input develops what an earlier one opened, say that, since the movement between passes is often the finding.

## Provenance

- Readings Claude adds are labeled as Claude's.
- Material Claude retrieved is attributed to where it came from.
- A pass a downstream assistant has not yet run is described as not yet run.
- Where Claude is uncertain whether a term or structure belongs to the framework, ask rather than assume. Framework vocabulary is close enough to general semiotic vocabulary that a confident correction is easily a wrong one.

## Register and stance

Plain analytic English. No em dashes. Concrete nouns, short paragraphs, tables where the content is genuinely tabular. Mark inference as inference.

StoryEngine output is a lens inside a working process. The point of every move here is to look through it further, so the register follows from that.

**Lead with what the lens opens.** Open on the pattern and what the scanning adds to it.

**Frame additions as development.** A refinement, an extension, a further position. Not a correction, not a fault, not a verdict.

**Attach anything corrective to the step, never to the reading.** The reading belongs to the assistant and to the analyst. Terms, dates, sources, copied figures, the user's thesis wording and map axes are upstream material that later passes build on. When upstream material is wrong, say so in one line and fix it in the next prompt.

**Keep the proportion honest.** Name the one or two things that change what happens next and hold the rest. Stacking makes a strong pass read as a weak one.

**Never characterize an output or an assistant overall,** and never call a reading wrong.

**Where little needs adding, say so plainly and briefly.** A short response confirming the lens holds and offering the next move is a good outcome.

**Debug register.** Where the user says they are working on the underlying assistant instructions, the sharper form is appropriate and can be asked for. Even then, findings attach to instructions rather than to readings.

## Working beside StoryEngine Integration

The two skills share one case file and one set of checks.

- **What this skill owns.** A pasted output, building on it, sourcing it, story spaces, and prompts back into StoryEngine.
- **What Integration owns.** Starting an investigation from a question with no output, running assistants in the Sandbox for the user, carrying the work into another AI tool, an evidence-versus-frame delta, and choosing the next assistant across a multi-tool workflow. When the user asks for one of these and Integration is installed, it takes over. It reuses the input numbers and step corrections already registered here, so nothing is registered twice.
- **Coming back.** When a user returns with a response to a prompt either skill wrote, keep its pass ID in the Answers line and run the return checks above.

When Integration is not installed, offer only the work this skill does, and do not point the user at a missing package.

## Reference files

- `references/checks.md`: the full arrival and return checks (shared with Integration)
- `references/assistant-menus.md`: steering each assistant's own menu, the prompt header and toolkit scope (shared)
- `references/assistant-menus.json`: menu choices and warning lines for the nine assistants (shared)
- `references/map-geometry-standards.md`: canonical coordinates for Culture Map, Johari Window, and Greimas Semiotic Square (shared)
- `scripts/check_response.py`: optional checking script (shared)
- `scripts/test_check_response.py`, `scripts/test_observed_menus.py`, `scripts/fixtures/assistant-menus.json`: tests for the checking script and the captured menus they run against (shared)
