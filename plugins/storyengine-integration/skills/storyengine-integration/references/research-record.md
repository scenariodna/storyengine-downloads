# The research record

Shared by StoryEngine Integration and StoryEngine Workshop; keep the copies identical.

Every inquiry keeps one record of three structures, updated by each pass or lesson: competing hypotheses, the Johari Window and the Culture Map. The record is this session's synthesis of the evidence. StoryEngine's own hypotheses and placements keep its words and are labeled StoryEngine.

## Starting it

On the first pass or lesson of an inquiry, ask once, in Your turn or How to continue: "Keep this record as a notebook you can add to and share? Reply yes." The record is already drawn above the question, so ask about keeping it, never about starting it. On yes, create it as a document the user owns, titled with their inquiry, which they can rename, edit, share and export: the skill's research notebook (Integration: `references/pass-pack.md`, Saving the case; Workshop: `references/research-notebook.md`). After that, every reply that changes the record updates that document in the same turn and ends with one line, *Added to your record:* what changed, and the link. Do not ask again in that conversation. On no, or where no document or file can be made here, the record lives in the replies only, and the notebook can be built from them later.

## Competing hypotheses

The first row is always the user's own prior, in their words, marked "your prior". Then StoryEngine's hypotheses or codes in its words, then any the evidence adds; four to six rows in all. Columns are the evidence rows by number, with two or three words each. Marks: ● consistent, ◐ mixed, ✕ inconsistent, – no bearing, ? open. Name the leading hypothesis and, in one line, what evidence would change the lead. Never turn the marks into probabilities.

| Hypothesis | E1 [two or three words] | E2 … |
| --- | --- | --- |
| H1 [the user's prior] (your prior) | ● | ✕ |

## Johari Window

"Self" is the subject of inquiry: the institution, brand, technology, policy, scene or category the question is about, never the researcher, learner or client. Name it above the window ("Self: museums. Others: visitors and the public."). Arena: what the subject and the public both know. Façade: what the subject knows and keeps from the public. Blind spot: what the public or others see that the subject does not. Unknown: what neither knows yet. Each entry cites an evidence row, or reads Open with a search target. A public search cannot establish anyone's knowledge state, so each entry is sourced, a hypothesis about knowledge, or open. Façade and Blind spot are where the inquiry's questions sit: aim the next evidence searches there first.

| | Known to the subject (self) | Not known to the subject (self) |
| --- | --- | --- |
| **Known to others** | Arena: … | Blind spot: … |
| **Not known to others** | Façade: … | Unknown: … |

Keep this geometry exactly: Arena top left, Blind spot top right, Façade bottom left, Unknown bottom right (`references/map-geometry-standards.md`). Self is the subject of inquiry (the brand or institution, such as McDonald's), never a team inside it or the researcher.

## Culture Map

The record's Culture Map is the map already drawn with the pass card or lesson card, kept cumulative across passes: the canonical layout and colors in `references/map-geometry-standards.md`. StoryEngine's placements start with "StoryEngine:" and quote its placing words; this session's carry ● sourced or ◐ inference. An empty quadrant reads Open with a search target, never a guess. Do not draw a second map for the record.

## Showing it

The record is drawn by code, inside the one widget the skill already draws (Workshop: `render_lesson_widget.py` with `lesson.json`; Integration: `render_pass_widget.py` with `pass.json`). Fill the `record` slot (shape: the docstring of `scripts/render_record.py`) and the script draws the competing hypotheses table and the Johari Window under the card and map, headed Your research record. Never write the record again as prose, tables or a paragraph in the reply. Without the Visualizer, use the same content as two compact markdown tables.

On the first pass or lesson, draw both. After that, set `show` to the structure that changed and put one line for each other structure in `status` ("Johari: unchanged since lesson 1"). Show the full record when asked ("show my research record"). Keep cells short: the record never pushes out a required part of the reply.

## Option cards

Where a reply offers next routes as cards (Integration: Pathways; Workshop: Other directions), fill the widget's `options` slot (shape: the docstring of `scripts/render_options.py`): two or three cards, one suggested with why in one clause, each naming the record it grows. The script draws them at the end of the widget. Never list the routes again in prose. Without the Visualizer, use a markdown table with one column per card. `scripts/render_options.py` alone draws the cards for a reply that has no card widget.
