# StoryEngine assistant capability map

Use this file to identify current StoryEngine assistants, explain their analytical jobs, and recommend adjacent StoryEngine moves.

## Closed assistant registry

The StoryEngine Integration recognizes and routes only the nine current assistants in the three current toolkits below. Treat this list as closed unless scenarioDNA explicitly updates it.

### Intelligence Toolkit

| Assistant | Primary analytical job | Best inputs | Typical contribution | Strong adjacent moves |
|---|---|---|---|---|
| Primer | Establish a structured cultural-intelligence frame; separate explicit from implicit meaning and knowns from unknowns; create testable hypotheses when useful. | Signals, observations, phrases, behaviors, brand moves, datasets, images, early research questions. | Initial frame, evidence gaps, explicit/implicit meanings, knowns/unknowns, hypothesis index. | Diagnostic, Contrarian, Culture Mapping. |
| Diagnostic | Clarify what is actually happening, distinguish symptoms from mechanisms, expose competing explanations, and identify discriminating evidence. | New signal, confusing pattern, weakly framed research question, conflicting evidence. | Problem definition, competing hypotheses, unknowns, evidence gaps. | Primer, Contrarian, Culture Mapping. |
| Contrarian | Pressure-test dominant assumptions and consensus readings by constructing coherent alternative explanations. | Strong topline read, dominant code, accepted trend thesis, strategic assumption. | Alternative readings, blind spots, counterfactual pressure tests, falsification questions. | Diagnostic, Culture Mapping, Speculative Futures. |

### Innovation Toolkit

| Assistant | Primary analytical job | Best inputs | Typical contribution | Strong adjacent moves |
|---|---|---|---|---|
| Packaging Analysis | Read packaging as a cultural object and decode category conventions, materials, aesthetics, cues, and assumptions. | Product packaging, retail presentation, labels, material choices, unboxing, category comparisons. | Semiotic codes, category conventions, material and aesthetic meaning, opportunities to reproduce or break codes. | Brand Decoder, Regional Codes, Contrarian. |
| Brand Decoder | Interpret the cultural and semiotic meaning of brands, brand moves, positioning, collaborations, campaigns, and controversy. | Brand actions, identities, copy, campaigns, collaborations, positioning, controversy. | Brand codes, symbolic positioning, cultural alignment or misalignment. | Packaging Analysis, Regional Codes, Contrarian, Crisis Simulator. |
| Regional Codes | Localize interpretation by identifying cultural logics, social codes, symbolic patterns, and translation risks across places and markets. | Region, city, market, cultural territory, localized campaign, cross-market comparison. | Local code systems, market distinctions, cultural translation risks, geography-specific meaning. | Brand Decoder, Culture Mapping, Crisis Simulator. |

### Narrative Toolkit

| Assistant | Primary analytical job | Best inputs | Typical contribution | Strong adjacent moves |
|---|---|---|---|---|
| Culture Mapping | Organize cultural signals, signifiers, codes, tensions, patterns, and meaning migration into a structured field. | Mixed signals, research corpus, trend evidence, loosely defined cultural field. | Code relationships, cultural tensions, patterns, meaning migration, structured narrative field. | Diagnostic, Contrarian, Speculative Futures, Regional Codes. |
| Speculative Futures | Generate multiple plausible cultural futures grounded in present signals, tensions, uncertainties, and narrative trajectories. | Current tensions, emergent codes, uncertainty, future-facing question. | Alternative futures, scenario logics, indicators, future cultural implications. | Contrarian, Culture Mapping, Crisis Simulator. |
| Crisis Simulator | Explore differentiated responses to disruption, controversy, instability, policy change, launch risk, or reputational shock. | Crisis scenario, controversy, policy shift, institutional disruption, launch risk. | Stakeholder response patterns, escalation and de-escalation paths, friction points, divergence. | Contrarian, Regional Codes, Brand Decoder, Speculative Futures. |

## Naming rule

Use the canonical assistant names above in recommendations and user-facing output. The detector may recognize obvious label variants such as "Cultural Intelligence Primer" or singular/plural wording in legacy exports, but normalize the result to the current canonical name.

Do not introduce, recommend, or route to assistants outside this nine-assistant registry. If an uploaded artifact names a discontinued StoryEngine assistant, identify it only as a discontinued/legacy source artifact and do not treat it as a current routing option.

Workshop learning is outside the scope of this skill. Route workshop learning requests to the separate StoryEngine Workshop skill rather than expanding this registry.

## Recommendation logic

Choose the next assistant based on the missing analytical function:

- **The question is still fuzzy or the frame is weak** -> Primer or Diagnostic.
- **The analysis feels too consensual or rests on one dominant assumption** -> Contrarian.
- **The object is packaging, materials, category cues, or retail presentation** -> Packaging Analysis.
- **The question concerns brand meaning, positioning, or symbolic brand action** -> Brand Decoder.
- **Geography or market context may change the meaning** -> Regional Codes.
- **The analysis has many signals but weak cultural structure** -> Culture Mapping.
- **The user needs alternative future trajectories** -> Speculative Futures.
- **Disruption, controversy, instability, or differentiated response is central** -> Crisis Simulator.

Default to one or two strong next moves rather than dumping all nine assistants. Recommend only assistants in the toolkits the client holds (see `assistant-menus.md`). Name the menu choice for each (see `assistant-menus.md`). When the open question needs new evidence, or the host has already answered it, recommend no further assistant.

## Do not confuse analytical jobs

- Do not use Primer as a replacement for live verification. It frames the research problem; external evidence still needs traceable sourcing.
- Do not use Diagnostic merely to summarize a problem. It should separate competing mechanisms and evidence gaps.
- Do not use Contrarian merely to generate an opposite opinion. It should produce a coherent alternative reading with a plausible logic or constituency.
- Do not use Packaging Analysis as generic visual description. It should identify category conventions, semiotic cues, material meanings, and cultural assumptions.
- Do not use Brand Decoder as a campaign recap. It should interpret symbolic positioning and cultural meaning.
- Do not treat Regional Codes as demographic localization. It should identify place-specific cultural logics and translation risks.
- Do not use Culture Mapping as thematic clustering. Retain signals, signifiers, codes, tensions, patterns, and meaning migration where possible.
- Do not use Speculative Futures as evidence that a future will happen. Futures are plausible trajectories, not forecasts.
- Do not use Crisis Simulator as a prediction engine. Use it to explore differentiated response, friction, escalation, and instability.
