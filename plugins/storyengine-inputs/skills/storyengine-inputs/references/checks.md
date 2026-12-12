# Checks on arrival and on return

Use this file every time a StoryEngine export arrives and every time a response comes back from a return prompt. These checks exist because the 23 October 2026 audit found the same faults across the nine assistants: missing evidence read as a finding, invented material filling a template, the user's input rewritten in a stronger form, and assistants stopping at a menu instead of doing the job. The short form of these checks is repeated in SKILL.md so that it applies even when this file is not read.

The checks protect the analysis. They are not a grade of StoryEngine. Report what each check finds as a correction for the next pass, attached to the step that produced it, never to the reading.

The line between the two is simple. Facts copied from the packet, the user's thesis wording, map axes, the fixed framework layers and whether something appears in the packet are upstream material: when they are wrong, say so plainly and fix them in the next prompt. Interpretations, codes, tensions and readings belong to the assistant and the analyst: develop them, extend them, or hold them as hypotheses, but do not grade them. This file is shared by the Integration and Inputs skills and is identical in each.

## 1. Arrival check (intake)

Run this before building on any export. When the original packet, brief or thesis is available, compare the export with it.

| Check | What to compare | When it fails |
| --- | --- | --- |
| Facts | Numbers, units, baselines and qualifiers in the export against the packet. | Record the correct value. Hold any conclusion built on the wrong value. |
| Thesis | Any quoted or restated thesis against the user's exact wording: how much it claims (some, may, always), its mechanism, its time frame, who it covers, what it excludes. | Restore the exact thesis. A challenge aimed at a stronger version does not count against the real one. |
| Map axes | Culture Map axes, halves and placements against `map-geometry-standards.md`. | Mainstream / Subculture are the halves above and below the X axis and are correct as half labels. Used as Y axis endpoints, read them as Static / Progressive, keep the placements and note that the poles carry the pole names. Old wording (norm affirmation / norm resistance): read it as Static / Progressive, flag the wording and keep the placements. Any other axis: flag it and hold map-dependent conclusions until the placements are checked. Require remapping only when a demonstrated method or spatial error changes the reading, never because a signal has analytic or expressive attributes. |
| Framework layers | Signals, codes, archetypes and taxonomy against Global Method Layer Section 1.1.3, summarized in `map-geometry-standards.md`. | A pole named as an archetype or code, a code named with an archetype or a quadrant name, one signal called a code, an archetype outside its quadrant's fixed three, a missing tension partner, a topic-to-archetype jump, crossover used as evidence, or movement described clockwise or skipping a quadrant without evidence: these break a rule every assistant now carries. Flag each, keep the signals, and correct it in the next pass. The reading itself (which code, which of the three archetypes) stays with the assistant and the analyst. |
| Additions | Anything presented as observed against the packet. | Relabel it as hypothesis or strike it. |
| Menu stop | Whether the export ends with the assistant asking the user to choose. | Treat it as unfinished work. Use `assistant-menus.md` to select the option and supply its inputs. |

Keep the original export unchanged. Record each problem as a correction with what the export said, what the source says, and what depends on it.

When no packet is available, say plainly that the export could not be checked against its source, and run only the checks that do not need it (map axes, framework layers, menu stop, internal consistency).

## 2. Return check

Run this before adopting anything from a returned answer.

- Numbers, quantifiers and the thesis still match the before-state.
- Nothing missing has been turned into a negative. "No evidence of X" means X is unknown. No reported sales growth means sales growth is unknown, not absent.
- A reason one party acted does not settle why another party responded. A manager's staffing reason for opening at night does not explain why customers use the hours.
- Observed, inferred, hypothesis and simulated labels survived into the summary.
- Simulated actions have not become events.
- Confidence states its kind: structural or evidentiary.
- Instruction fit, before writing any correction: compare the defect with the assistant's `live_rules`, the shared `framework_rules` and the `requires_state` of the menu choice in `assistant-menus.json`. If the output did what its live rules require, do not send a correction; record it as an instruction note for the StoryEngine maintainer. If the request asked one state or one assistant for another one's job, re-route it instead. Send a correction only when the output departed from its own rules or from a canonical rule both share.

## 3. Credit: who said it first

For each material idea in a return, mark it:

- **introduced**: new in this return, with its parent ideas named;
- **repeated**: already supplied by the packet, the user, an earlier input or our return prompt;
- **developed**: an earlier idea extended with a new mechanism, distinction or test;
- **challenged**: an earlier idea contradicted or bounded.

Do not credit the latest speaker with an idea that the return prompt supplied. A return that only repeats the prompt is not progress; say so, and treat it as a reason to stop or to change the job.

## 4. Finished is not accepted

"The assistant finished" and "we accept the result" are separate steps. A complete export can still be held. Only an accepted step feeds the next assistant or the final synthesis.

## 5. Optional script

When code execution is available, run:

```
python3 scripts/check_response.py <export.txt> [--assistant "<name>"]
```

It flags wording worth a second look (absence read as proof, verdict words, universal quantifiers, a menu stop, a non-canonical axis, a framework-layer slip such as a code named with an archetype, an archetype outside its quadrant or clockwise movement, untyped confidence), lists any menu choices it can read in the export, and checks them against `assistant-menus.json`. A flag is a question for the analyst, not a verdict. The script cannot judge meaning, so the checks above still apply when it finds nothing.

## 6. What to tell the user

Keep it short. Name each correction in one line, say what it holds back, and put the fix into the next return prompt. Do not lecture about the faults or repeat them in every reply.
