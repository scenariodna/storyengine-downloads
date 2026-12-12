# Coexistence and triggering

Use this file when the bridge is installed beside other StoryEngine skills or when persistent project instructions could cause multiple StoryEngine workflows to compete for the same input.

## System ownership

Three systems sit behind these skills, and they have different users. Sort by system first, then by job. Whether the source text mentions StoryEngine is not the test.

| System | What it is | Who uses it | Owning skills |
| --- | --- | --- | --- |
| Commercial StoryEngine Sandbox | The nine assistants in the Intelligence, Innovation, and Narrative toolkits | Clients and analysts running live work | `storyengine-inputs`, `storyengine-integration`, `storyengine-scan-report` |
| Workshop assistants | The teaching layer that demonstrates the concepts | Workshop participants and instructors | `storyengine-workshop` |
| Analyzing Trends course | Final project brief, 16-page template, assessment | Students | `develop-final-futures-project` |

A student should never see the bridge menu. A Sandbox client should never be routed into a learning menu.

## Functional ownership

Within a system, treat skills as disjoint by job.

| Job | Owning skill |
| --- | --- |
| Build, continue, or extend an interpretation from pasted StoryEngine output | `storyengine-inputs` |
| Produce a signal scan, sourcing pass, report, or op-ed | `storyengine-scan-report` |
| Map culture or decode a trend from raw material, with no StoryEngine output in hand | `culturemapping` |
| Teach techniques, guide workshop learning, or run a learning menu | `storyengine-workshop` |
| Coach the Analyzing Trends final project | `develop-final-futures-project` |
| Start a Sandbox investigation from a problem, continue a pending handoff, carry output into another AI environment, track the evidence delta, or route between StoryEngine assistants | `storyengine-integration` |

The bridge must not become the default handler for every pasted StoryEngine output when `storyengine-inputs` is installed. Its distinctive jobs are guided investigation and orchestration across systems. Since 1.3.0 it owns problem-first requests ("help me use StoryEngine to explore X") and any response pasted back against a packet it prepared.

## Trigger precedence

Use this precedence when several descriptions could match:

1. Explicit skill invocation or explicit phrase such as "StoryEngine Integration" or "bridge this into Claude/ChatGPT/Perplexity" wins.
2. A named system wins over a matching verb. Workshop, class, course, student, and instructor framing routes to the teaching or course skills even when the request also asks to deepen or source out an analysis.
3. A narrowly named deliverable wins over a generic StoryEngine mention: workshop learning, scan report, build-and-extend, or cross-tool bridge.
4. A generic StoryEngine paste with no cross-tool request should stay with the narrower StoryEngine workflow already in use.
5. If the user asks for both a narrow task and the bridge, run the bridge as orchestrator and make the narrow task one route inside the bridge.

## Installed skill descriptions

These are the installed skill descriptions, shared across hosts. Keep them disjoint. When two skills could both match, the narrower deliverable wins and the bridge yields unless a cross-tool verb or a routing question is present.

### `storyengine-integration`

Owns guided investigation from a new problem, continuation of its own handoffs, the cross-tool handoff, the unified A-D menu, the evidence-versus-frame delta, and next-assistant routing. For a plain paste, requires an investigation, routing or cross-tool request when `storyengine-inputs` is installed. When it is not installed, the bridge also takes a plain paste.

### `storyengine-inputs`

Owns pasted StoryEngine output: deepening a pattern, sourcing it out, blocking story spaces, checking an output against its source, writing follow-up prompts back into StoryEngine. This is the default handler for a paste and it should stay that way. From version 1.2.0 it shares the checks, the menu list and guide, the geometry standard and the checking script with the bridge, file for file, so a paste gets the same checks whichever skill takes it. Its description already claims follow-up prompts, which the bridge also offers as Route B. The distinction is scope: `storyengine-inputs` writes prompts to extend the current analysis, the bridge writes them as one route inside a tracked cross-tool pass. If that distinction proves too thin in practice, the cleaner fix is to fold bridge routes A, B, and C into `storyengine-inputs` and leave the bridge owning only Route D and the delta.

### `storyengine-scan-report`

Owns the analyst product: signal scans, cultural reads of a single institutional signal, op-eds and Substack pieces in the house voice. Does not own the cross-tool menu or next-assistant routing.

### `culturemapping`

Owns culture mapping from raw material: taxonomy, semiotic code mapping, archetype development, meaning migration, regional code comparison. Triggers when no StoryEngine output is in hand.

### `storyengine-workshop`

Owns the workshop assistants and their fixed A-E learning menu. This is the teaching layer, not the Sandbox. Route learning requests there rather than expanding the bridge assistant map.

### `develop-final-futures-project`

Owns Analyzing Trends final-project coaching: topic development and research approaches backed by the workshop-assistant concepts. It is downstream of `storyengine-workshop`, which teaches the technique the student is applying. A student invoking the coach should not see the bridge menu.

## Method tension: build versus challenge

Do not solve this by letting router ambiguity decide the methodology.

A build-and-extend workflow may intentionally preserve a StoryEngine reading and elaborate it without grading the reading. The bridge has a different contract: it can compare the frame with external evidence, mark Observed/Inferred/Hypothesis, identify a materially inverted factual frame, and record what changed or survived.

Therefore:

- Build mode asks, "What can this reading generate?"
- Bridge mode asks, "What survives contact with external evidence, and what should return to StoryEngine next?"

Both are valid. They must be activated by different user intents.

## Persistent-instruction environments

When the bridge prompt is installed at project level, keep it dormant until the activation condition is met. Do not force the bridge menu onto unrelated StoryEngine work in the same project.
