# Implementation Plan: Packer List Readability (A4-CR-4)

**Branch**: `a4-accumulated-prakhargupta` | **Date**: 2026-12-03 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/003-packer-readability/spec.md` (delta on
`specs/002-csa-box-swaps-v2`).

## Summary

Make the Packer view's packing lists usable by a gloved, possibly color-blind packer on a 1280 × 800
touch tablet (QR-1 → FR-025..FR-028), without changing which lines appear, their order, or the packing
rules (FR-015, FR-016, FR-017). The change is presentation only: `PackingView.tsx` markup plus new
Packer-scoped CSS classes. Each line becomes a full-width ≥ 48 px tall tap target, ticked lines get a
"✓ Packed" text label and a strike-through, swap lines get a "Swap for <original>" marker before the
item name at the item text size, item text goes to 18 px, and the Packer cards use a 2-column grid so
lines stay on one row and 2 cards fit on screen.

## Technical Context

**Language/Version**: TypeScript 5 / React 18 (unchanged)

**Primary Dependencies**: Vite, React (unchanged; no new dependencies)

**Storage**: Browser localStorage via the existing store (unchanged)

**Testing**: Existing domain unit tests (`npm test`) must still pass; no new tests are written for this
change (instruction from the group). Verification is by the group's
`docs/a4/baseline/measure_packing.py` script and the manual gloved test (SC-012).

**Target Platform**: Modern browser on a touch tablet, 1280 × 800 CSS px viewport

**Project Type**: Static web frontend (Constitution VI)

**Performance Goals**: Branch median packing time ≤ 120% of V2 median (SC-012 boundary)

**Constraints**: Tap targets ≥ 44 × 44 CSS px (target 48); item text ≥ 16 px (target 18); text
contrast ≥ 4.5:1; ≥ 2 cards fully visible at 1280 × 800; no layout shift on tick; 0 WCAG 2.2 A/AA axe
violations; light and dark color schemes both keep these properties.

**Scale/Scope**: 1 component (`PackingView.tsx`) and Packer-only rules in `styles.css`. Planner,
Member, Requests and Header are untouched; shared classes (`.tag`, `button.small`, `.cards`,
`.check-list`) keep their current definitions for other views.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Gate | Status |
|---|---|---|
| I. Traceability | New FRs cite SG goals and the change request | PASS — FR-025 [SG-15], FR-026 [SG-15], FR-027 [SG-14, SG-15], FR-028 [SG-14]; all tagged [A4-CR-4]; scenarios cite FR IDs |
| II. Sprint scope | Change stays inside the SG-13 (Packing) subtree; nothing new built | PASS — presentation of the existing Packer view only |
| III. Spec before code | Spec 003 written before plan and code; V1/V2 specs untouched | PASS |
| IV. Conflicts preserved | Potential tension: larger targets/text vs. Lucia's "quick to use" and the 2-cards-visible boundary — recorded as SC-010/SC-012 boundaries, not dropped | PASS |
| V. Assumptions explicit | "Packed" wording, 1280 × 800 viewport, 48 px / 18 px targets labeled in spec Assumptions | PASS |
| VI. Simplicity | No new dependencies, no backend, no state change | PASS |
| VII. Honest claims | No safety claims added; banner unchanged | PASS |

**Post-design re-check**: PASS (design below changes no domain, state or data file).

## Project Structure

### Documentation (this feature)

```text
specs/003-packer-readability/
├── spec.md              # Delta spec (what changes / what must not change)
├── plan.md              # This file
├── research.md          # Phase 0 decisions
├── data-model.md        # Phase 1: no data change (stated explicitly)
├── quickstart.md        # Phase 1: how to verify
├── contracts/
│   └── ui-packer.md     # Phase 1: Packer view UI contract delta
├── checklists/
│   └── requirements.md
└── tasks.md             # /speckit-tasks output
```

### Source Code (repository root)

```text
frontend/src/
├── components/
│   └── PackingView.tsx   # CHANGED: line markup (status slot, swap marker, item text span, box button class)
├── styles.css            # CHANGED: new Packer-scoped classes appended (pack-*), shared classes untouched
├── domain/               # UNCHANGED (packing.ts rules FR-015/016/017)
├── state/                # UNCHANGED (reducer toggleCheck / markChecked)
└── data/                 # UNCHANGED (mockWeek.ts)
```

**Structure Decision**: Existing single static frontend. Only the two files marked CHANGED are edited.

## Complexity Tracking

No constitution violations; nothing to justify.
