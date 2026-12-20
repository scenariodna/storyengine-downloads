# Detection and routing

Use this file when the StoryEngine assistant is not explicitly named or when several outputs are uploaded together.

## Closed detection universe

Detect only these nine current assistants:

- Primer
- Diagnostic
- Contrarian
- Packaging Analysis
- Brand Decoder
- Regional Codes
- Culture Mapping
- Speculative Futures
- Crisis Simulator

Do not classify an output as any other StoryEngine assistant. If a source is outside the current nine-assistant registry, label it as legacy/out-of-scope and continue from its content without inventing a current assistant match. Route workshop learning requests to the separate StoryEngine Workshop skill.

## Detection priority

1. **Explicit label** - title, assistant name, export metadata, heading, watermark, filename.
2. **Structural signature** - recurring headings, tables, frameworks, question sequence, code vocabulary.
3. **Analytical function** - infer from what the output is doing, not only the subject matter.
4. **Semantic resemblance** - last resort; never present a low-confidence resemblance as certain identification.

## Confidence language

- High: explicit current assistant name or uniquely identifying structure.
- Medium: multiple matching structural/function signatures but no explicit label.
- Low: subject and style resemble one of the nine current assistants but evidence is ambiguous.

For medium or low confidence, say: "Best current match: [assistant] ([confidence]). If this came from a different current StoryEngine assistant, tell me the name and I will reroute the next steps."

Do not stop the workflow solely because identification is uncertain.

## Distinctive cues

### Primer
Look for combinations of:
- Cultural Intelligence Primer label
- explicit vs implicit meaning
- knowns vs unknowns
- hypothesis index
- confidence ratings
- signals, observations, phrases, behaviors, datasets, or images used as intake

### Diagnostic
Look for:
- what is actually happening
- problem framing
- symptoms vs mechanisms
- competing explanations or hypotheses
- evidence gaps
- what evidence would change the assessment

### Contrarian
Look for:
- dominant assumption or consensus view
- challenge, inversion, or counterfactual
- alternative narrative or reading
- overlooked constituency
- coherent opposing code

### Packaging Analysis
Look for:
- packaging analysis label
- packaging materials, labels, shelf, retail presentation, unboxing
- category conventions
- semiotic cues and aesthetic codes attached to an object/package

### Brand Decoder
Look for:
- brand decoder label
- brand positioning
- brand moves, campaigns, collaborations, identity, copy
- symbolic positioning
- category or cultural code interpretation

### Regional Codes
Look for:
- Regional Codes label or obvious singular/plural variant in an older export
- region, city, geography, market, locality
- local cultural logics
- translation risk
- market-specific or place-specific meaning

### Culture Mapping
Look for:
- signal -> signifier -> code -> tension -> pattern -> meaning migration -> implication
- residual / dominant / disruptive / emergent Culture Map positions
- cultural tensions
- code movement or meaning migration

### Speculative Futures
Look for:
- multiple plausible futures
- future scenarios or trajectories
- uncertainty
- present signals extended forward
- indicators or disconfirming signals

### Crisis Simulator
Look for:
- disruption, controversy, instability, policy change, launch risk, or reputational shock
- differentiated stakeholder responses
- escalation and de-escalation pathways
- institutional or audience friction

## Multi-output sequencing

When several StoryEngine artifacts are present, infer their functional order rather than sorting by filename. Example:

Primer -> Diagnostic -> Culture Mapping -> Contrarian -> Speculative Futures

Explain the sequence as a research progression, for example:

- initial frame
- diagnostic clarification
- structured cultural field
- pressure test
- future extension

Then recommend the next move from the nine-assistant registry based on the missing analytical function.

## Skill-level routing boundary

Assistant detection answers which current StoryEngine assistant produced an artifact. It does not decide which host skill should own the user's request. For host-skill collisions, follow `coexistence-and-triggering.md`.
