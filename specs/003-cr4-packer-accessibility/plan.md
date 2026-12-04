# Implementation Plan: Packer list usable with gloves and without color (A4-CR-4)

**Branch**: `a4-discarded-haozhe` | **Date**: 2026-12-03 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/003-cr4-packer-accessibility/spec.md`. This plan is based only on the current code, its tests and CR-4. No earlier spec or plan was consulted.

## Summary

Rework the Packer view so that each packing line is one large touch target with 18 px text. A ticked line shows a fixed-size "✓ Packed" / "To pack" status label and a strike-through, so it reads without color. An approved swap shows a bordered "SWAP" marker before the item, and the line says what the swap replaces. The change is limited to the view component and new, scoped CSS. Domain rules and state are not touched.

## Technical Context

**Language/Version**: TypeScript 5.6, React 18.3

**Primary Dependencies**: React, Vite 5 (build/dev), Vitest 2 (unit tests)

**Storage**: In-memory React state (`state/store.tsx`), with no persistence change

**Testing**: `npm test` (Vitest, domain and reducer unit tests). `tsc --noEmit` for type-checking. A browser check of AC-1 to AC-4 at 1280 × 800 with a touch viewport and axe-core (the group's `docs/a4/baseline/measure_packing.py`, not in this repo)

**Target Platform**: Static web app on GitHub Pages, used on a 1280 × 800 touch tablet

**Project Type**: Single front-end web application (`frontend/`)

**Performance Goals**: N/A. AC-5 sets a time limit for the packing task: the median is no more than 20% above V2.

**Constraints**: Tap targets at least 44 px (target 48). Item text at least 16 px (target 18). No color-only cues. Contrast at least 4.5:1. 0 axe WCAG 2.2 A/AA violations. No change to the packing rules or to the other views.

**Scale/Scope**: 1 component and 1 stylesheet. Demo data has 4 members × 7 lines = 28 lines.

## Constitution Check

No constitution file exists in this repository (`.specify/memory/constitution.md` is absent). The gates below come from the CR-4 constraints:

- [x] Only the Packer view changes. `PlannerView`, `MemberView`, `RequestsView`, `domain/` and `state/` are untouched.
- [x] The packing rules P-1 to P-4 are unchanged. The existing unit tests still pass without edits.
- [x] The new CSS is scoped to new class names (`.pack-*`, `.swap-*`, `.box-button`), so other views are not restyled.

## Design

### Current code (before)

`components/PackingView.tsx` renders each line as `<li><label><input type=checkbox/> qty unit name <span class="tag">swap for X</span></label></li>`. Shared styles make this 0.9 rem text (≈14 px) and a 0.72 rem tag (≈11.5 px). Only the line's text area is clickable, and the `.small` button is ≈ 28 px tall. A ticked line differs only by its checkbox. The `.check-list` rules served only this markup and are removed.

### Changes

| Area | Change | Requirement |
|---|---|---|
| Line markup | `<label class="pack-line [ticked]">` holds the checkbox, a `pack-text` span (optional `swap-marker`, `item-name`, optional `swap-note`) and a `pack-status` span | CR4-FR-001, 003, 005 |
| Tap target | The label is a full-width flex row, `min-height: 52px`, `padding: 8px 10px`, with its border inside the label so there are no dead gaps. The checkbox is 28 × 28 px | CR4-FR-001 |
| Ticked cue | `pack-status` reads "To pack" (dashed outline, muted) or "✓ Packed" (bold, solid outline). The item text and swap note are struck through. The background tint is an extra, color-only aid | CR4-FR-003 |
| Stability | `pack-status` has a fixed width (`6.5em`) and `nowrap`. The strike-through does not affect layout. The card header has a `min-height`, so the "Checked" badge does not push the lines down | CR4-FR-004 |
| Swap marker | `<span class="swap-marker">Swap</span>` (uppercase, bold, 2 px border, inherits the 18 px size) before the item, then "(replaces Potatoes)" | CR4-FR-005 |
| Text size | `.pack-list { font-size: 1.125rem }` (18 px) | CR4-FR-006 |
| Layout | `.pack-cards` uses `minmax(380px, 1fr)` (2 columns in the 1000 px main area, 1 on narrow screens) | CR4-FR-007 |
| Box button | `.box-button`: full width, `min-height: 48px`, 1 rem semibold. Its enable/disable logic is unchanged | CR4-FR-002, 008 |
| Accessibility | `pack-status` is `aria-hidden`, because the checkbox state already conveys it. Colors use the existing theme variables in light and dark mode | CR4-FR-009 |

### Source Code

```text
frontend/src/
├── components/PackingView.tsx   # line markup, status label, swap marker, box button class
└── styles.css                   # appended, scoped Packer-view rules
specs/003-cr4-packer-accessibility/
├── spec.md
└── plan.md
```

**Structure Decision**: Keep the existing single front-end layout and change only the files above.

## Verification

1. Run `cd frontend && npx tsc --noEmit && npm test`. The existing domain and reducer tests must pass unchanged, which confirms P-1 to P-3.
2. Build to a temporary folder (`APP_VERSION=v2 npx vite build --outDir <tmp>`). Do not run `npm run build:v2`, because it would overwrite the deployed `v2/` baseline used for comparison.
3. Run a browser check in a 1280 × 800 touch viewport with the AC data setup. Measure the tap areas (including clicks at the row edges), box buttons, cue text, font sizes, swap marker, fully visible cards, and line movement on tick. Run axe for WCAG 2.2 A/AA in light and dark mode.
4. A teammate runs `docs/a4/baseline/measure_packing.py` for the official AC-1 to AC-4 numbers, and runs the manual AC-5 trial.

## Complexity Tracking

None. There are no gate violations.
