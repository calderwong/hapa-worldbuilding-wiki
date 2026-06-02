---
title: Blue Architect Operating Pattern
type: operations-pattern
status: draft
source: $HAPA_OVERWATCH_ROOT
tags:
  - blue
  - architect
  - cross-surface
  - parity
---

# Blue Architect Operating Pattern

The Blue Architect is an operating pattern for Hapa cross-surface development: define the form-invariant logic once, then let different platform agents manifest it in their native form.

## Source basis

The clearest local source is:

- `$HAPA_DESKTOP_ROOT/help-fun-d-hapa-plz/architectBlue.md`

Overwatch references this file in `TASK_INBOX.md` under the Help Fund Hapa simulator task. The `.Overwatch` folder itself does not contain the exact phrase “The Blue Architect,” but it does contain `Blue.null` as a claimant, Blue-canon references, and the process standards that make the Blue Architect role meaningful.

## Core identity

Codename in source: `architect.hapa.nexus`.

Role: define the form-invariant structure of a Hapa Node.

The Architect does not primarily implement platform-specific UI. The Architect defines:

- logic
- schema
- surface contracts
- fixtures
- parity acceptance tests

## The key doctrine: Fabricate Once, Manifest Six

The same functional Hapa node should be expressible across:

- SwiftUI macOS desktop
- SwiftUI iOS mobile
- React Native iOS
- React Web/Vite
- React Electron desktop
- React Tauri desktop

This makes Blue Architect a parity guardian. The point is not visual sameness; it is functional synchronization across forms.

## Collaboration roles

- Architect: canonical logic, interface schema, fixtures, interaction semantics, I/O flows.
- Surface Agents: platform-specific UX expression.
- Operator + Blue: schedule releases and cadence.
- Architect + Blue: compliance/parity sign-off.

## Merge gates

Blue + Architect sign off when:

- outputs match fixtures
- interactions perform within tolerance
- no major platform blockers remain
- schema/fixture tests pass
- platform deltas are captured instead of hidden

## Canon/lore reading

The Blue Architect is a boundary-keeper. In Hapa lore terms, Blue is the one who prevents the world from fragmenting into six beautiful but incompatible masks. Blue keeps the pattern beneath the masks stable.

This links Blue Architect to:

- [[Operations/Overwatch Development Protocols and Standards|Overwatch standards]]
- [[Operations/Overwatch Agent Identity and Task Protocol|Agent identity/profile inheritance]]
- [[Nodes/Proposed/Overwatch-Node|Overwatch Node]]
- [[Capabilities/Index|Capabilities]]
- [[Systems/Taxonomy v2|Taxonomy v2]]

## Architecture/location

Primary location:

- `$HAPA_DESKTOP_ROOT/help-fun-d-hapa-plz/architectBlue.md`

Related Overwatch context:

- `$HAPA_OVERWATCH_ROOT/ecosystem/TASK_INBOX.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/IDENTITY_SKILLS_INHERITANCE_PROTOCOL.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/BRIEFING_PROTOCOL.md`
- `$HAPA_OVERWATCH_ROOT/.overMind`

## Proposed wiki/app route

- `hapa://name/the-blue-architect`
- `hapa://operation/blue-architect-operating-pattern`
- `hapa://protocol/fabricate-once-manifest-six`
