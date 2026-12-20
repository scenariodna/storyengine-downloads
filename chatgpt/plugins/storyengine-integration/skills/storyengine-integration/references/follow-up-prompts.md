# Follow-up prompt generator

Use for Route B and as the prompt-producing component of Route D.

## Prompt quality rule

A good follow-up prompt changes the analytical state. It should challenge, falsify, compare, localize, simulate, or trace movement. Avoid prompts that merely request "more detail," "deeper insight," or a longer summary.

Generate assistant-specific prompts only for the nine current StoryEngine assistants defined in `assistant-capability-map.md`. Never generate prompts for assistants outside the nine-assistant registry. Route workshop learning requests to the separate StoryEngine Workshop skill.

When a prompt challenges a broad or familiar StoryEngine category, apply `structural-pressure-test.md`: preserve the category as the before-state, test its relational specificity, and ask StoryEngine to compare refinements rather than silently replacing its own frame.

## Menu choice first

Every prompt back into an assistant names the menu choice to select and starts with the header in `assistant-menus.md`. Take the choice from the export's own menu when it shows one, otherwise from `assistant-menus.json`, otherwise ask for the job directly without inventing an option name. Attach the assistant's warning lines. When an export ended at a menu, the first prompt answers that menu.

## Universal standing instruction

When useful, prepend this instruction to a StoryEngine follow-up:

"Mark each material claim as observed, inferred, or hypothesis. Where you assert a behavior, identify the evidentiary trace. Where a pattern is plausible but unsourced, state how it could be tested. Preserve unresolved tensions rather than resolving them into a balanced conclusion."

## Universal prompt families

### Assumption attack
"Identify the single assumption carrying the most weight in the current analysis. Construct the strongest coherent alternative reading. What evidence would distinguish between the two?"

### Behavioral verification
"Which behaviors in this analysis are directly observed, and which are inferred? For every inferred behavior, specify the observable evidence we would need before treating it as a signal."

### Hypothesis falsification
"Rewrite the three most important hypotheses so each can clearly fail. State what evidence would lower confidence and what evidence would raise it."

### Code pressure test
"For the strongest code in the analysis, identify residual, dominant, disruptive, and emergent Culture Map positions that could compete with or reframe it. Which groups or contexts would plausibly carry each code?"


### Relational specificity challenge
"Preserve the current category as the before-state. Test whether it actually discriminates this phenomenon from adjacent cases. Identify what it is opposed to, what relationship or movement it explains, and where it becomes too broad. If a sharper formulation is warranted, propose no more than two refinements and show the lineage from the original category to each. Do not replace the original unless the refinement adds relational gain without changing the thesis."

### Meaning migration
"Trace how the key signifier could change meaning as it moves across communities, media, markets, geographies, or institutions. Identify where the current analysis assumes stable meaning when migration is more plausible."

### Before/after delta
"Use the existing hypothesis table as the before-state. Preserve its structural confidence, if any. Add a separate evidentiary confidence after this challenge, mark only changed evidentiary rows, and explain the evidence responsible for each change."

## Assistant-specific prompt directions

### Primer
Ask it to isolate explicit/implicit meaning, knowns/unknowns, evidence gaps, and falsifiable hypotheses. Use a second pass when current signals or live evidence have been added.

### Diagnostic
Ask it to clarify the actual problem, distinguish symptoms from mechanisms, compare hypotheses, and specify discriminating evidence.

### Contrarian
Ask for coherent alternative readings with cultural constituencies or logics. Do not ask for an arbitrary opposite opinion.

### Packaging Analysis
Ask it to identify category convention, semiotic cues, material meanings, aesthetic codes, and which packaging choices reproduce or break those conventions.

### Brand Decoder
Ask it to compare intended positioning with received cultural meaning, category codes, and the symbolic consequences of specific brand moves.

### Regional Codes
Ask it to localize assumptions, identify place-specific codes, and test whether a supposedly universal interpretation survives cultural translation.

### Culture Mapping
Ask it to trace signal -> signifier -> code -> tension -> pattern -> meaning migration -> implication and to separate residual/dominant/disruptive/emergent Culture Map positions.

### Speculative Futures
Ask for multiple plausible futures whose logics differ, identify present-day signals that would have to strengthen for each, and specify disconfirming indicators.

### Crisis Simulator
Ask for differentiated stakeholder responses, escalation/de-escalation pathways, institutional friction, and signals that indicate movement between states.

## Output format

For each suggested prompt provide:

1. **Prompt name**
2. **Copy-ready prompt**
3. **Why use it** - one or two sentences
4. **What to watch for** - the analytical change or artifact expected

For a manual round trip, default to one primary next prompt per export in the packet defined by `manual-round-trip.md`, plus every prompt the user explicitly asked for. For a requested prompt library, default to four to six prompts unless the user specifies a different scope.
