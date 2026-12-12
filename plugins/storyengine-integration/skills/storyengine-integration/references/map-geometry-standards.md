# Canonical Map Geometry Standards

Use this reference whenever a named analytical map is constructed, interpreted, compared, taught, assessed, or visualized. This file is the single source for that geometry and is byte-identical across every scenarioDNA skill that touches a named map. When it changes, it changes in all of them together.

## Mandatory geometry rule

Spatial placement is part of the method, not a presentational preference. The Culture Map axes are specific to the scenarioDNA patent, so a placement that looks arbitrary is load-carrying and cannot be adjusted for a cleaner narrative.

1. Classify the content semantically first. Apply the fixed coordinate second.
2. Never rotate, mirror, transpose, or reorder a named map.
3. Never infer screen direction from arrow notation alone. An expression such as `Progressive -> Static` names a conceptual polarity, not a drawing direction.
4. Always label axis endpoints or relational positions when rendering a map.
5. Before output or image generation, run the coordinate self-check at the end of this file.
6. If supplied source material conflicts with the canonical geometry, preserve the source as evidence, flag the discrepancy, and use the canonical geometry for any new map. Reproduce a noncanonical orientation only when the user explicitly asks for an exact reproduction, and label it noncanonical.

When a map is rendered rather than described, use `scripts/render_map.py` where the package includes it. The coordinates below are locked inside that script, so placement cannot drift during generation.

## scenarioDNA Culture Map

The scenarioDNA Culture Map has fixed axes and fixed story-space coordinates.

|  | LEFT: Analytic | RIGHT: Expressive |
| --- | --- | --- |
| **TOP: Static** | **RESIDUAL** | **DOMINANT** |
| **BOTTOM: Progressive** | **DISRUPTIVE** | **EMERGENT** |

Canonical coordinates:

- **Top-left (TL): Residual**
- **Top-right (TR): Dominant**
- **Bottom-left (BL): Disruptive**
- **Bottom-right (BR): Emergent**

Canonical semantic anchors:

| Story space | Position | Half | Core orientation | Archetypes (fixed, language order) |
| --- | --- | --- | --- | --- |
| Residual | TL: Static + Analytic | Mainstream | inherited rules, policy, tradition, legacy structures, stability | Caregiver, Ruler, Everyman |
| Dominant | TR: Static + Expressive | Mainstream | community, cohesion, shared identity, normalized ritual | Hero, Lover, Innocent |
| Emergent | BR: Progressive + Expressive | Subculture | experimentation, new techniques, new rituals, creative practice | Explorer, Creator, Jester |
| Disruptive | BL: Progressive + Analytic | Subculture | dissent, critique, ethics, counter-narratives, new systems | Rebel, Sage, Magician |

Do not substitute **Contrarian** for **Disruptive**. Disruptive is the fourth story space and belongs to the patent's code designations: residual, dominant, emergent, disruptive. Contrarian is an analytical pressure-test function and a separate assistant in the Sandbox. It is not a Culture Map quadrant, and a four-code set reading residual, dominant, emergent, contrarian is a drift to correct wherever it appears.

For the Y dimension:

- top = Static
- bottom = Progressive

For the X dimension:

- left = Analytic
- right = Expressive

Do not use "Y-axis: Progressive to Static" as a drawing instruction. It names a spectrum and can invert the visual. State the display orientation explicitly: Static at the top, Progressive at the bottom.

### Poles and halves

Static, Progressive, Analytic and Expressive are the endpoints (poles) of the two axes. Poles are never archetypes, codes, signals, types or traits: "the Progressive archetype" or "an Expressive code" is a layer error to flag.

The X axis divides the map into two halves. Above it (Static) is **Mainstream**; below it (Progressive) is **Subculture**. Mainstream and Subculture name the halves, not the poles. Use them for halves in new output; label the axis endpoints Static and Progressive. When a source labels the Y axis endpoints Mainstream and Subculture, read them as Static and Progressive, keep the placements, and note that the poles should carry the pole names. Norm affirmation and norm resistance are old wording: read them as Static and Progressive, flag them and do not use them in new output.

## Signals, codes, archetypes and taxonomy

This section follows Global Method Layer Section 1.1.3 of the live StoryEngine instructions, which every assistant now anchors to. The layers are distinct. Never merge them.

- **Signal:** a finding, one piece of evidence that holds language (phrasing, imagery, ritual, object, behavior as described in the source). Keep its language verbatim. Signals are what get read on the axes.
- **Code:** the underlying behavior behind a cluster of signals, named as a behavior ("rebuilding trust through visible repair"). A code needs a cluster; one signal alone is not a code. Never name a code with an archetype ("Rebel code", "Sage pattern") or a quadrant name: a code sits in a quadrant, and a Code column is never filled with Residual, Dominant, Emergent or Disruptive. Do not call codes or signals "archetypal".
- **Archetype:** one of twelve Jungian archetypes, fixed to its quadrant (table above). The quadrant gives the archetype: choose the closest of its three. Never add, rename, merge or move an archetype, and never assign one to another quadrant.
- **Taxonomy:** the vocabulary of an archetype, built from the language of the signals placed in its quadrant. It grows; the archetype never changes. Taxonomy terms are not new archetypes or sub-archetypes. Each project builds its taxonomy fresh from its own signals. A term or code that also appears in earlier project material the user has shared is flagged as **crossover** with the project named. Crossover is a pattern to watch, not evidence, and never changes a placement on its own.

### Tension partners

### Archetype order

The twelve archetypes sit on a wheel. Language moves through them counterclockwise, starting at bottom left: Rebel, Sage, Magician (Disruptive); Explorer, Creator, Jester (Emergent); Hero, Lover, Innocent (Dominant); Caregiver, Ruler, Everyman (Residual); then back to Rebel. Lists in text follow this language order.

Each archetype has a tension partner: its mirror straight across the X axis, on the same side of the Y axis, joining a mainstream archetype to its subculture counterpart.

| Side | Mainstream | Subculture |
| --- | --- | --- |
| Analytic | Everyman | Rebel |
| Analytic | Ruler | Sage |
| Analytic | Caregiver | Magician |
| Expressive | Hero | Jester |
| Expressive | Lover | Creator |
| Expressive | Innocent | Explorer |

When an archetype is chosen, name its tension partner and say whether the signals show that tension. Never move an archetype to make a tension fit.

### Drawing order

When a map is drawn, place archetypes by position, not list order. Top row, left to right: Everyman, Ruler, Caregiver | Innocent, Lover, Hero. Bottom row, left to right: Rebel, Sage, Magician | Explorer, Creator, Jester. Each archetype then sits directly above or below its tension partner. Along the top row, language moves right to left.

### Order of operations

1. Quote each signal verbatim.
2. Read each signal's language on both axes and name the words that place it. Static / Progressive sets the half; Analytic / Expressive sets the side.
3. Cluster the signals.
4. Name the code: the behavior behind the cluster.
5. Place the code where most of its signals land; report outliers as possible movement.
6. Take the archetype from the quadrant: the closest of its three.
7. Add the signals' language to that archetype's taxonomy for this project and flag any crossover.

Never go from topic to archetype ("this is about rebellion, so Rebel"). If a code seems to fit an archetype in another quadrant, re-read its signals' language; never move the code or the archetype to make them match.

## Signal attributes and cultural placement

Treat the four story spaces as a relational cultural analysis. Explain how codes coexist, conflict or change meaning across contexts.

### Movement runs counterclockwise

Time starts at bottom left: Disruptive, then Emergent, then Dominant, then Residual. Within the quadrants, language follows the archetype order above.

- Disruptive to Emergent: a subculture behavior gains form and followers.
- Emergent to Dominant: the code crosses the X axis into the mainstream.
- Dominant to Residual: still mainstream, turning into legacy or habit.

Codes move as the language of their signals shifts and keep their own names. Archetypes never move; a code entering a new quadrant takes on that quadrant's archetype logic. A claimed migration needs evidence of the meaning at both an earlier and a later state; without both it is a possible migration. Any claimed movement names its start quadrant, end quadrant and the axis crossed. Never describe movement clockwise. A backward or skipped step is an exception that needs evidence. Recent evidence alone does not make a code Emergent.

### An attribute is not a position

A signal can have analytic qualities, such as detail, measurement, engineering or technical performance, while taking part in an Emergent or Dominant cultural position. An analytic development process does not by itself place its cultural expression in Residual or Disruptive. An expressive object does not by itself establish Dominant or Emergent placement.

Determine placement the way the Sandbox does. The axes read language: how something is said, its wording, phrasing and vocabulary.

- Analytic / Expressive: is the language reasoned, measured, explanatory, or emotive, sensory, declarative? In Culture Mapping's Signal Conversion + Axis Tagging this is the X cue: how the practice is organized. Analytic means rules, measures, procedures or explicit criteria. Expressive means identity, ritual, affect or shared symbols.
- Static / Progressive: does the language preserve, affirm or repeat what is established, or push, propose, change? In the Sandbox table this is the signifier and the norm it affirms (Static) or reworks, bypasses or departs from (Progressive).
- Name the words that place each signal on each axis. A placement needs no behavioral data and is provisional by default. Candidate quadrants, or Unplaced when no signifier and norm can be named, are valid outputs. An empty quadrant is never filled to complete the map. Record why it is empty (not addressed in the output, not yet analyzed, searched with nothing placed, or deliberately left open) and never treat it as evidence that a phenomenon is absent.
- An audience or stakeholder response strengthens a placement when present. When absent it is "not established", never a defect.

Do not assign a quadrant from novelty, age, commerce, self-organization, institution type, popularity, a material property or an isolated attribute. Being fringe, new, technological, premium, healthy or popular does not set a quadrant. Place practices, not whole groups; one group may appear in more than one quadrant when its practices differ.

### Reviewing a placement

When an output tags a signal "Analytic" but places it in Emergent or Dominant, first determine what the tag describes:

1. an attribute of the signal or its process; or
2. its intended horizontal position on the Culture Map.

Do not declare a contradiction from the label alone. If the tag describes an attribute, keep the distinction and assess the placement through the language that places it: its X cue and its signifier and norm. If it explicitly describes a plotted coordinate that conflicts with the stated quadrant, flag that specific inconsistency. Do not prescribe a replacement quadrant from the attribute alone. Where the rationale is incomplete, ask: "Which words, signifier and norm establish the vertical position, and what organizing logic establishes the horizontal one?"

An archetype outside its quadrant, a code named with an archetype or quadrant, a pole named as an archetype or code, a single signal called a code, or movement described clockwise is a method error against the canonical rule, not a matter of interpretation. Flag it and correct it in the next pass.

### Evidence and interpretation

Distinguish observed signifiers and responses from inferred meanings and hypothetical responses. Missing reception evidence stays unknown. It does not invalidate a provisional cultural reading, but state its limits.

### Return-check rule

Preserve a defensible placement and refine its explanation when needed. Require remapping only when a demonstrated methodological or spatial error changes the interpretation, never because a signal contains analytic or expressive attributes.

## Other 2x2 tools are not DEDR quadrants

The Johari Window and the Greimas or semiotic square are separate tools. Their four positions (Arena, Blindspot, Facade, Unknown; S1, S2, not-S1, not-S2) are not DEDR story spaces. Never label them Residual, Dominant, Emergent or Disruptive, never place archetypes on them by position, and never read their layout as the Static / Progressive or Analytic / Expressive axes. Lowercase "dominant", "emergent" or "residual" in these tools, or in Raymond Williams's dominant, residual and emergent codes, is ordinary English, not a quadrant. Where a tool asks for "codes" made of concrete signifiers (Status and Taboo Codes, explicit codes), those items are signals in Section 1.1.3 terms; when something is called a code, name the behavior behind them. If a reading needs the DEDR map, map the signals separately.

## Johari Window

Use the standard Johari geometry. Define whose self-knowledge and whose outside knowledge are being compared before populating the cells.

|  | LEFT: Known to self | RIGHT: Not known to self |
| --- | --- | --- |
| **TOP: Known to others** | **OPEN / ARENA** | **BLIND / BLINDSPOT** |
| **BOTTOM: Not known to others** | **HIDDEN / FACADE** | **UNKNOWN** |

Canonical coordinates:

- **Top-left (TL): Open / Arena** = known to self and known to others
- **Top-right (TR): Blind / Blindspot** = not known to self, known to others
- **Bottom-left (BL): Hidden / Facade** = known to self, not known to others
- **Bottom-right (BR): Unknown** = not known to self and not known to others

Do not swap Blindspot and Facade. Do not treat the four cells as generic known/unknown buckets without specifying who knows what.

## Greimas Semiotic Square

Treat the Greimas square as a relational logical structure, not as a generic 2x2 segmentation grid. It does not use the Culture Map or Johari axes.

|  |  |
| --- | --- |
| **Top-left: S1 / A** | **Top-right: S2 / B** |
| **Bottom-left: not-S2 / not-B** | **Bottom-right: not-S1 / not-A** |

Canonical relations:

- **Top horizontal:** S1 and S2 are contraries.
- **Bottom horizontal:** not-S2 and not-S1 are subcontraries.
- **Diagonal contradictions:** S1 vs not-S1; S2 vs not-S2.
- **Vertical implication/complementarity:** S1 -> not-S2; S2 -> not-S1.

Do not place not-S1 in the bottom-left or not-S2 in the bottom-right. Do not relabel the square as four independent quadrants without preserving the relations among the terms.

## Visual-generation rule

When a map appears in an infographic, slide, diagram, or generated image, pass the exact coordinates into the production specification. For a Culture Map that shows archetypes, pass the drawing order (top row left to right Everyman, Ruler, Caregiver | Innocent, Lover, Hero; bottom row Rebel, Sage, Magician | Explorer, Creator, Jester), not the language order. Do not prompt only "draw a Culture Map," "draw a Johari Window," or "draw a Greimas square." A generation instruction that names the framework without the coordinates will produce a plausible map with the quadrants moved.

## Coordinate self-check

Before returning any named map or map-based visualization, verify all applicable checks:

- Culture Map: `TL Residual | TR Dominant | BL Disruptive | BR Emergent`
- Culture Map axes: `left Analytic | right Expressive | top Static | bottom Progressive`
- Culture Map halves: `above the X axis Mainstream (Static) | below Subculture (Progressive)`
- Culture Map archetypes (drawing order, left to right): `TL Everyman, Ruler, Caregiver | TR Innocent, Lover, Hero | BL Rebel, Sage, Magician | BR Explorer, Creator, Jester`
- Culture Map tension partners (straight across the X axis): `Everyman-Rebel, Ruler-Sage, Caregiver-Magician, Hero-Jester, Lover-Creator, Innocent-Explorer`
- Culture Map placements: each rests on the words that place it, its X cue and a named signifier and norm; response strengthens a placement but is not required
- Culture Map layers: codes named as behaviors from a cluster of signals; archetypes only from their own quadrant, with tension partner named; movement counterclockwise
- Johari: `TL Open/Arena | TR Blindspot | BL Hidden/Facade | BR Unknown`
- Greimas: `TL S1 | TR S2 | BL not-S2 | BR not-S1`

If any check fails, correct the map before output. If the user supplies a noncanonical orientation for comparison or critique, label it explicitly as noncanonical rather than silently adopting it.
