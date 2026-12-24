# Fast path: an automatic first pass in about 2 minutes

Read this file before sending a pass. It holds everything needed to send. The reply layout (`pass-pack.md`) is read while StoryEngine writes, never before the send.

## Order of work

1. **One round before sending, all calls in parallel in the same turn:** read the instructions in one command (`cat references/fast-path.md; sed -n '/^## Open the assistant/,/^## After you press send/p' references/storyengine-browser-run.md`), load the browser skill, and load the browser tools in one tool search. Nothing else before the send: no second round of reading, no other skill files, no menu lookups (the labels are below), no web searches, no memory or past-chat lookups, no reading earlier StoryEngine chats.
   If a script reports a problem (signed out, not confirmed, no reply), read `sed -n '/^## After you press send/,/^## What StoryEngine/p' references/storyengine-browser-run.md` and follow it. After an attempted send, follow "After you press send" in `storyengine-browser-run.md` and `scripts/run_state.py`: no automatic resend once Submit may have been pressed (silence, an empty chat after a reload, a sign-out, an error line or a Copy button prove nothing); wait at most eight times (about five minutes); then keep the chat and its link and let the person choose to wait, resend once in a new chat, or paste it themselves.
2. **Write the prompt and send it** in the same turn: load the browser tools in one search, get the tab context, open the assistant's page (addresses below), run the send script.
3. **While StoryEngine writes, do four things in one step, as parallel calls:** run the wait script, read `references/pass-pack.md` (the reply layout and evidence rules) in one command, load the Visualizer guidance once (`read_me` with the interactive module), and send the first evidence batch: up to four searches as parallel calls on the artifacts named in the prompt.
4. **One wait at a time, then read at once.** Run the wait script alone; never queue a second wait or the page read in the same batch, because the batch holds everything until its last call returns. When a wait returns done, read the page in the next call. Then post one interim message of one or two sentences, with no table: StoryEngine's central split in its own words.
5. **One search batch is the default.** Send a second batch of up to four only when a row of StoryEngine's structure has no evidence at all from the first. If it is cut off before a section the reply needs, send the request for the rest in that same step.
6. **One command for the drawn card, then the reply.** Write `pass.json` from the template below and render it in the same command; pass the printed output to the Visualizer exactly as printed, once. Never re-render to improve wording, never open the scripts to learn the shape. Then write the reply in the skeleton order in SKILL.md: about 1,300 words in all, with the research record as markdown tables. Speed comes from fewer steps and a reply at ChatGPT's length, never from dropping a part.

```
cat > pass.json <<'JSON'
{"card": {"pass": "P1", "assistant": "Primer", "menu": "Search for news and social signals", "host": "Claude",
  "status": "complete", "question": "...", "step": 2, "frame": "StoryEngine's central structure, one line", "frame_note": "what it lets the client tell apart",
  "result": "Split", "supported": 3, "complicated": 2, "countered": 0, "open": 1,
  "evidence_note": "the one finding that moved the model", "use": "what the client can act on", "use_note": "its limit",
  "se_did": "what StoryEngine contributed", "claude_did": "what this session added", "decision": "what this supports deciding"},
 "map": {"map": "culture", "storyengine_material": true, "key": "StoryEngine: its placement · ◐ this session's provisional placement, to test",
  "cells": {"residual": ["◐ name, place, year: \"placing words\""], "dominant": ["..."],
            "emergent": ["StoryEngine: name, place, year: \"placing words\""], "disruptive": ["Open: search target"]}},
 "options": {"heading": "Pathways", "cards": [
  {"title": "A · Test the explanation", "suggested": true, "why": "one clause", "outcome": "what it returns",
   "items": [{"name": "Diagnostic → \"Diagnostic Techniques\"", "note": "up to 8 words"}, {"name": "Contrarian → \"Contrarian Setup\"", "note": "..."}], "grows": "competing hypotheses"},
  {"title": "B · Code book and platforms", "items": [{"name": "...", "note": "..."}], "grows": "Culture Map"},
  {"title": "C · Futures and stress tests", "items": [{"name": "...", "note": "..."}], "grows": "scenarios"}]}}
JSON
python3 scripts/render_pass_widget.py pass.json
```

Map cells: up to three items per quadrant, each one short line in the form shown. Every quadrant gets an item or an `Open:` search target.

When the client asks to time the run, read the clock (`date +%T`) at each mark below, inside a call you are already making where possible (add it to that command), and end the reply with one line, every mark counted from the client's message:

`Timing: instructions read [m:ss] · sent [m:ss] · first searches back [m:ss] · StoryEngine done [m:ss] · reply read [m:ss] · second searches back [m:ss or none] · card command done [m:ss] · card drawn [m:ss] · reply finished [m:ss]`

Take the last mark with one `date +%T` call after the reply text is written. Never estimate a mark: write "not taken" if it was missed.

Time budget: send within about 30 seconds of the client's message; StoryEngine's structure on screen within about 1.5 minutes; the finished reply within about 2 minutes. About eight tool steps after the send: wait, pass-pack, Visualizer guidance and the first search batch together; read the reply; at most one second batch; one card command; the widget; then the reply.

## Assistant pages (observed 19 December 2026)

Open `https://storyengine.scenariodna.com/gpt5/<address>` directly. If a page does not load, open the gateway and match the assistant by its visible name.

| Assistant | Address | Main menu labels (exact) | Warnings line for the prompt |
| --- | --- | --- | --- |
| Primer | cultural-intel-primer | "Search for news and social signals"; "Generate a Cultural Research Framework" | Keep the observed local act, its possible meaning and any wider pattern separate, each with its scope. A wider pattern from one case is a hypothesis. Missing data is unknown, not evidence of the opposite. Why an organization acted and why people respond are separate questions. |
| Diagnostic | diagnostic-toolkit | "PESTELE Signal Collection"; "Signal Clustering"; "Subculture Identification"; "Culture Mapping"; "Diagnostic Techniques"; "Insight Synthesis"; "Action Plan + Innovation Strategy"; "Speculative Futures / Bayesian Layer" | Copy facts exactly; put calculations on their own lines with the formula. Mark any PESTELE category without evidence as unknown. Do not invent priors or numerical confidence. |
| Contrarian | contrarian-toolkit | "Contrarian Setup"; "PESTELE Signal Collection"; "Cognitive Dissonance Mapping"; "Subculture Analysis (Live Sociolinguistic Signal Search)"; "Outside-In Thinking"; "Red Teaming + Semiotic Inversion"; "Decolonization Framework"; "Afrofuturism Lens + Counterfactual Simulation"; "Queer Futurism Lens + Minority Report Analysis" | Quote the thesis exactly and keep its quantifier, mechanism, time frame and scope. Label each counter-reading as contradicts, compatible or boundary condition. Do not rank causes without evidence of their size; missing records do not show concealment. |
| Culture Mapping | culture-mapping-toolkit | "Run Contextual Signal Scan"; "Build Culture Map"; "Run Archetype Analysis"; "Generate Speculative Design Futures"; "Ground with Real-World Examples"; "Activate Interactive Archetypes" | Axes: left Analytic, right Expressive; top Static, bottom Progressive. For each placement give the X cue and the signifier and norm; list candidate quadrants, or Unplaced, when the cue is unclear. Novelty, commerce, popularity or a product attribute is not a cue. Empty quadrants are fine. |
| Brand Decoder | brand-decoder | "Brand Signal Collection"; "Meaning System Extraction"; "Code Classification"; "Tension & Contradiction Analysis"; "Strategic Readout"; "Brand Scene Render" | Keep the brand claim, production, product behavior and reception separate. Missing reception data is unknown. Possible reactions go in a section labeled hypotheses. Do not fill a signal count with invented examples. |
| Packaging Analysis | packaging-analysis-toolkit | "Generate a Code Book"; "Scan for news and social signals"; "Generate an Innovation Render"; "Generate Innovation Platforms" | State whether you inspected an image, a text description or both. Not visible is not absent; a cue does not show buyer response. Use a Greimas square only when the terms are true opposites. |
| Regional Codes | regional-code-toolkit | "Contextual Signals"; "Hofstede Analysis"; "Semiotic Code Analysis"; "Regional Codebook"; "Political and Social Influencers"; "scenarioDNA Culture Mapping Analysis" | Describe the sample exactly; some stays some. Check recruitment, tenure, occupation and practice before crediting place. No national frameworks such as Hofstede for fictional or sub-national units. |
| Speculative Futures | speculative-futures-toolkit | "Utopia vs. Dystopia Mapping"; "Speculative Histories"; "Scan-to-Horizons"; "Science Fiction Narrative Scan"; "Futures Cone Builder"; "Design Fiction & Speculative Prototyping" | List assumptions before scenarios: fact, inference, unknown or introduced. Make branches differ by mechanism, each with a sign to watch and a disconfirming observation. No probable or most likely label without a stated basis; outcomes stay conditional. |
| Crisis Simulator | crisis-simulator | "Initial Contextual Scan"; "Meaning Structure"; "Crisis Simulation"; "Current System Condition"; "Interpretation & Stress Test"; "Trajectory & Action" | Keep what each stakeholder knows, is reported to believe, is inferred to care about and might do separate. An unverified allegation stays unresolved. Label every invented action simulated, including in summaries. Do not claim a signal count is met without listing each signal. |

A label in the assistant's own latest menu wins over this table. Culture Mapping is stateful: in a new chat, ask only for the state its menu choice requires.

## The prompt

Use this template in a code block with no language label. Leave out empty lines. Keep it under about 2,000 characters.

```
Pass: [ID] | Assistant: [name] | Menu choice: "[exact label]"
Question: [the working question]
Artifacts: [the concrete objects, words, surfaces or rituals to read, with date and place]
Evidence: [leave out on a first scan, so StoryEngine searches; on later passes: "Work from the artifacts and facts supplied here; do not run new searches. The evidence is checked in a separate step after this pass."]
Depth: standard
Facts (copy exactly): [at most three, one line each: claim; source name, date. No web addresses.]
Corrections to your last output: [numbered C1, C2…, one line each]
Already settled: [what not to redo]
Warnings: [the assistant's warnings line from the table]
Request: Run it now. Do not offer another menu or ask setup questions. [the job in two or three sentences; mark any idea this session introduced as "introduced by the host"]
Bring back: [the analysis, then "This reading would be wrong if…", the scenarioDNA Analysis, and Next Steps with a "Recommended:" option]
```

Facts lines never carry a web address: StoryEngine needs the claim, the source name and the date. Links go only in the reply's evidence table, copied from the search result chips, never typed or rebuilt. A reprint or aggregator copy (aol.com, Yahoo, MSN, a wire story on another site) is named as a reprint of its original publisher and not linked.

## Before you send the reply: five checks

Run these on the finished reply to a StoryEngine response, every time, and fix anything that fails before sending. They are the parts most often dropped.

1. **The next prompt is the template, line for line.** It opens with the header line `Pass: [ID] | Assistant: [name] | Menu choice: "[exact label]"`. On every pass after the first it carries the Evidence line exactly: "Work from the artifacts and facts supplied here; do not run new searches. The evidence is checked in a separate step after this pass." Its Warnings line is the assistant's own line from the table above, copied, never written fresh. Without the Evidence line StoryEngine searches again and the pass runs slower.
2. **StoryEngine's three closing lines sit under What StoryEngine structured,** one line each, in StoryEngine's words: Falsifier ("This reading would be wrong if…"), scenarioDNA Analysis, and Recommended. The first column of that table quotes StoryEngine's own wording for each signal or code, not a summary label.
3. **What this means for your question answers the client's question in the client's terms.** It says what the client can now act on at the stated scope, what that rests on, and what would change it. It gives no advice to brands, operators or an industry unless the client asked for that.
4. **Links carry no tracking tags.** Remove any `utm_` part from every link before sending; keep the rest of the address exactly as found.
5. **Nothing from earlier in the chat is repeated as new,** and every part of the layout in `pass-pack.md` section 3 is present.
