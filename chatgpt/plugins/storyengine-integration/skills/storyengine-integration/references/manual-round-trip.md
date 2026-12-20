# Manual StoryEngine round trip

Use this reference when the user copies work between StoryEngine and the host (Claude, ChatGPT or Codex), asks for a prompt to take back, brings a response back, or has no verified direct assistant connection. This is the default until the client asks the host to run StoryEngine and access is verified; the two-path handoff in SKILL.md always offers both. Do not require a workspace, code, plugin, research subscription or connection.

## Two independent capability choices

Interaction: manual transfer is available whenever the host can read pasted or uploaded text. Direct execution is optional only when the appropriate connection is verified and the action is authorized.

Storage: a conversation can carry a copyable/downloadable handoff. A host with authorized project-file access can additionally persist the same information in files. Codex can still use manual transfer while saving files; ChatGPT with file access may also save them. Host branding alone does not establish either capability.

## Intake and work

Read existing supplied outputs without asking for them again. Preserve the original formulation, assistant identity and question, plus accumulated evidence and unresolved issues. If the user has already selected A, B, C, D or a combination, execute it directly. Offer the A-D menu only if a choice is needed.

For current research, use actual available research tools. Supplied artifacts may be assessed without live search, but label that scope accurately. If no current research or source access exists, report the limit, help define the evidence needed, and continue with the user's other requested routes. Do not turn unavailable research into a passed check.

## The return packet

Every packet names the gateway **https://storyengine.scenariodna.com/** (or the client's chosen destination), the assistant and menu choice, and a concrete instruction: open the Sandbox, select the assistant, choose the menu option, paste the prompt, then bring back the full response and any menu it ends with. Never ask the client for the known gateway URL, and never just ask for output when nothing has been run yet.

Give one primary next prompt per export by default for a manual round trip, and every prompt the user explicitly asked for. Provide more when the user wants a prompt library or several next moves. Keep the packet compact enough to copy into the named assistant:

- Pass ID, intended StoryEngine assistant, the menu choice to select (exact label, from the export or `assistant-menus.json`) and the analytical job.
- Original frame or hypothesis, unchanged.
- Relevant observed evidence and ordinary source URLs or supplied-artifact references, with scope/date limits.
- Contrary evidence, unknowns and competing hypotheses that matter to the job.
- Corrections from the arrival check in `checks.md`, one line each.
- The assistant's warning lines from `assistant-menus.json`.
- One exact copy-ready prompt that selects the menu choice and asks for the analytical movement needed, using the header in `assistant-menus.md`. When the export ended at a menu, this prompt answers it.
- What response to bring back and what would distinguish the competing readings.
- Status: awaiting the user's manual run; source response reference empty until returned.

The prompt must carry enough context to run from the state it targets: in a new Sandbox conversation, the startup inputs and the first required state; in a continuing one, the next state only. If the user continues an existing conversation, keep its reference when available. Do not imply the assistant can read this host's private files or fetch evidence without tools. Supply the relevant evidence summary with its provenance. StoryEngine can develop a structural response to supplied evidence; the host remains responsible for checking factual support.

Do not send the prompt to another chat or external assistant merely because you generated it. Manual means the user runs it. A prepared prompt is not a completed StoryEngine step.

## When the user returns

A pasted response that matches a pending packet is the signal to continue; do not ask the client to say "continue" or choose a route again. Run the return check and the credit check in `checks.md` before adopting anything. Identify which packet/pass the response answers. If the relationship is ambiguous, make the best supported match and ask only the clarification needed to avoid combining unrelated work. Preserve the raw response. Compare it with the original frame, evidence and prior accepted changes.

Report what was preserved, sharpened, split, localized, challenged or still unresolved. Apply `structural-pressure-test.md` before adopting material structural change. Keep any host-origin competing thesis separate unless explicitly adopted. Distinguish the assistant's structural confidence from the host's evidence assessment.

Check requested coverage. If incomplete, supply a targeted repair prompt for the missing part and leave that coverage partial; do not fill the gap under the assistant's name. Keep a pending step pending until the corresponding output is actually received and meets scope. Do not request a full rerun of completed work.

Keep the reply short: what changed, what is still uncertain and the next move, in about 600 words unless the user asks for more. Put the return packet in its own copyable block. End with the transition from SKILL.md: what the assistant contributed, the updated model, and the next move with its packet ready. When the return only repeats what the prompt supplied, or the open question now needs new evidence rather than another pass, say so and recommend that evidence step instead of preparing another prompt; a stop still names what the model supports and one bounded next investigation.

## Continuity handoff

Before a session ends or the user changes hosts, provide these fields in a compact copyable block or downloadable text file:

```text
StoryEngine Integration version:
Project/question/geography/evidence cutoff:
Originating assistant and input reference:
Original structural frame:
Claims and hypotheses with IDs when useful:
Evidence/source references and access limits:
Structural confidence / evidentiary confidence:
Changes adopted and their lineage:
Contrary evidence and unresolved questions:
Return packet ID / exact prompt / intended assistant:
Return status: awaiting_user_run / response_received / partial / complete
Response reference, if received:
Next action:
```

Avoid imposing IDs or a large schema on a one-question exchange. Use stable IDs once work has multiple claims, sources or passes. A small handoff should be enough to resume without reconstructing the whole conversation.

When no file writing is available, put the complete handoff in the response and tell the user to retain it. Do not claim to have saved it. On a later chat, read the handoff and the source material actually supplied; ask only for material genuinely missing.

When an existing Codex workspace is available, read `codex-workspace.md` and map the handoff to its records. If no workspace exists, continue in conversation mode or offer to initialize records when useful. Do not make a blank project folder a prerequisite for the manual loop.
