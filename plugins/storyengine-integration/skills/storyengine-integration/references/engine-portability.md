# Host portability

The method in this skill and its references is vendor-neutral. Generate host packages from this source; no vendor adapter is the canonical method. The standalone workspace, skill ZIP and portable instruction kit are delivery forms of the same method.

## Method invariants

Preserve StoryEngine's structural-relational role, the nine-assistant registry, original formulations, the A-D routes, Observed/Inferred/Hypothesis, separate structural/evidentiary confidence, canonical map geometry, the non-drift checkpoint for material structural change, source provenance, copy-ready return prompts and the before/after delta. Preserve uncertainty and contrary evidence.

A skill does not reproduce the Sandbox assistants or establish access to them. Start with supplied output, or prepare a Sandbox prompt when the user has no output. Run a live assistant only through verified and authorized access. Execute an already specified task without inserting a route-choice menu.

## Adapt only the runtime

Adapt skill discovery, persistent instructions, file access, research tools, citation syntax, optional code/image generation and durable storage. Inspect actual runtime capabilities or current official documentation before relying on a feature. Do not hard-code model names or claim feature parity across hosts.

## Manual interaction in ChatGPT and Codex

Use `manual-round-trip.md`. Paste/upload the original output, research and challenge it, return one primary copy-ready packet, then reconcile the response the user brings back. A copyable/downloadable handoff preserves continuity without a local folder. Codex can use the same manual interaction while saving files. Connection and storage capabilities are independent.

## Codex local workspace

The optional full Client Workspace contains AGENTS.md and .agents/skills/storyengine-integration/. The standalone skill can also be used in an existing Codex project or conversation without that folder layout. Open that folder as a local project and use the setup prompt. If discovery is unavailable, read SKILL.md directly. Read `codex-workspace.md` for the project record contract. Keep only short project-wide rules in AGENTS.md; load the method through the skill.

Use available research tools for current evidence, and save the brief, originals, handoffs, evidence registers, delta and next action in the local project. A fresh chat resumes from those records. Use actual host citations in the response and ordinary URLs in saved source records.

## Claude or another skill-capable host

Install the standalone skill directory only through that host's supported mechanism, after checking current requirements. Keep SKILL.md, references, scripts and assets together; agents/openai.yaml is optional OpenAI metadata and is not part of the method. Do not assume a ZIP attached to a chat becomes an executable skill. If no native skill mechanism is available, use the portable kit. Native installation on these hosts is not established by the local package tests.

## Instruction-and-files fallback

Use portable-system-prompt.md as project instructions where appropriate. Load the full references supplied in the portable kit. The workflow remains dormant for unrelated requests. If a named sibling skill is absent, handle the relevant work directly instead of routing the client to a missing package. The portable kit adds an explicit client setup entry point and includes all method references rather than a partial minimum list.

A host may retrieve reference files only when relevant; ask it to confirm which references it could actually read. If instructions exceed the host's instruction limit, attach the method file as knowledge and keep a short instruction directing the host to it for explicit Integration requests. A host that cannot reliably retrieve the method references has reduced capability; state the limit instead of claiming full equivalence.

When changing hosts, carry the brief, checkpoint, original exports, claims/sources, delta and next action. Preserve stable IDs. If a host cannot write to the project folder, provide updated downloadable records or a complete saveable handoff; the user must retain and re-upload them. Chat memory is not the durable research record.

## Perplexity research versus installed workflow

Calling Perplexity API/MCP research from another host does not establish that instructions in a Perplexity project or plugin were loaded. Verify the selected context separately if the user requires it, and preserve observed thread references for continued work. Research through another provider is a labeled fallback only when the user allows it. An unavailable required-provider check is not a passed evidence gate. See `automation-and-evidence-gates.md`.

## Rendering by capability

With code execution and access to the script, use scripts/render_map.py for canonical SVG, or its --ascii mode for text. Without code execution or script access, use a coordinate-labeled text grid based on map-geometry-standards.md. A designed image is optional only when generation exists; use the deterministic geometry as its reference and inspect the result. No host is universally SVG-only or ASCII-only.

## Capability check

- Can the host read the actual input files and required method references?
- Can it search current sources and inspect originals? If not, record that limit and work with supplied sources.
- Can it cite sources and save ordinary source URLs?
- Can it write or export research records and resume them in a new chat?
- Can it execute optional standard-library Python scripts?
- Can it distinguish private client files from public evidence?
- If an external connection is required, has its actual access been verified?

Test these on the target surface. Successful package validation is not a live host acceptance test.
