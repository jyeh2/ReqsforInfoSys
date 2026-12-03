# Tasks: Packer List Readability (A4-CR-4)

**Input**: Design documents from `specs/003-packer-readability/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/ui-packer.md, quickstart.md

**Tests**: Not requested. No test tasks are generated; the existing domain tests must still pass
unchanged.

**Organization**: Tasks are grouped by user story. Only two files change:
`frontend/src/components/PackingView.tsx` and `frontend/src/styles.css` (new Packer-scoped `pack-*`
classes only; shared classes `.tag`, `button.small`, `.cards`, `.check-list` keep their definitions
for the other views). Because both stories touch the same two files, tasks are sequential (no [P]).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)

---

## Phase 1: Setup

- [X] T001 Confirm the baseline: `cd frontend && npm install && npm test` passes and `npx tsc --noEmit` reports no errors before any change (frontend/)

---

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T002 Restructure each line's markup in frontend/src/components/PackingView.tsx: keep `<li key={l.itemId}>` and the `<label>` wrapping the native `<input type="checkbox">` (same `checked` / `onChange` → `toggleCheck`), give `<ul>` the class `pack-list`, `<label>` the class `pack-line` (plus `is-packed` when `checked.has(l.itemId)`), and wrap the quantity/unit/name in `<span className="pack-item">`; give the card grid wrapper `className="cards pack-cards"`. Do not change the order of `state.members` or `list`, the `packingList`/`allLinesChecked`/`isBoxChecked` calls, or any dispatched action (FR-015, FR-016, FR-017 unchanged)

**Checkpoint**: Packer view renders the same lines in the same order with the same behavior.

---

## Phase 3: User Story 1 - Gloved packer ticks lines reliably (Priority: P1) 🎯 MVP

**Goal**: Every line and box button is a ≥ 44 × 44 CSS px target (target 48 × 48) — FR-025.

**Independent Test**: At 1280 × 800, every `.pack-line` and box button measures ≥ 48 px tall and wider
than 48 px; tapping a line's text toggles it; "Mark box checked" disabled until all lines ticked.

- [X] T003 [US1] Add Packer-scoped CSS in frontend/src/styles.css: `.pack-list { list-style: none; padding: 0; margin: 8px 0; display: grid; gap: 4px; }`; `.pack-line { display: flex; align-items: center; gap: 10px; min-height: 48px; width: 100%; padding: 4px 8px; border: 1px solid var(--border); border-radius: 6px; cursor: pointer; }`; `.pack-line input[type="checkbox"] { width: 24px; height: 24px; margin: 0; flex: none; accent-color: var(--accent); }`
- [X] T004 [US1] In frontend/src/components/PackingView.tsx replace `className="small"` on the box button with `className="pack-box-button"`, keeping the existing `disabled` expression and `onClick` exactly; add CSS in frontend/src/styles.css: `.pack-box-button { width: 100%; min-height: 48px; font-size: 1rem; font-weight: 600; }`

**Checkpoint**: FR-025 met; US1 independently verifiable with the AC-1 block of summary.txt.

---

## Phase 4: User Story 2 - Ticked lines are obvious without color (Priority: P1)

**Goal**: Ticked lines show two non-color cues besides the checkbox, with no layout shift and contrast
≥ 4.5:1 — FR-026.

**Independent Test**: Compare a ticked line with the unticked line at the same position in another
card: text differs ("Packed") and `text-decoration` differs; lines do not move when ticked.

- [X] T005 [US2] In frontend/src/components/PackingView.tsx add, as the last child of each `.pack-line` label, an always-rendered status slot `<span className="pack-status">` that contains `<span aria-hidden="true">✓</span> Packed` only when the line is ticked (empty otherwise)
- [X] T006 [US2] Add CSS in frontend/src/styles.css: `.pack-status { margin-left: auto; min-width: 6.5rem; flex: none; text-align: right; }`, `.pack-line.is-packed .pack-status` content styled as a bordered pill (`display: inline-block` inner via `.pack-status:not(:empty)` with `border: 2px solid var(--text); border-radius: 999px; padding: 2px 10px; font-weight: 700; text-align: center;`), and `.pack-line.is-packed .pack-item { text-decoration: line-through; text-decoration-thickness: 2px; }`. Keep text color `var(--text)` on ticked lines (no fading, no font-weight change on the item text) so contrast and line positions do not change

**Checkpoint**: FR-026 met; ticked lines stand out in grayscale (packing-gray.png).

---

## Phase 5: User Story 3 - Item text and swaps readable at arm's length (Priority: P2)

**Goal**: Item text 18 px; swap marker "Swap for <original>:" before the item name at item text size;
≥ 2 cards fully visible at 1280 × 800 — FR-027, FR-028.

**Independent Test**: Item text font size is 18 px; Raj's line reads "Swap for Potatoes: 2 lb Sweet
potatoes" with marker font size = item text size; the first row of 2 cards ends within 800 px.

- [X] T007 [US3] In frontend/src/components/PackingView.tsx move the swap marker before the item text inside the label: render `{l.swappedFrom && <span className="pack-swap">Swap for {item(l.swappedFrom).name}:</span>}` immediately before `<span className="pack-item">`; remove the old trailing `<span className="tag">swap for …</span>` (the marker still appears only when `l.swappedFrom` is set, i.e. approved swaps — FR-015)
- [X] T008 [US3] Add CSS in frontend/src/styles.css: `.pack-line { font-size: 1.125rem; }`, `.pack-item { font-size: 1.125rem; }`, `.pack-swap { font-size: 1.125rem; font-weight: 700; padding: 0 8px; border: 2px solid var(--info-text); border-radius: 4px; background: var(--info-bg); color: var(--info-text); white-space: nowrap; }`, and `.pack-line` content wrapping via an inner flex-wrap so long lines wrap without breaking the target
- [X] T009 [US3] Add CSS in frontend/src/styles.css: `.cards.pack-cards { grid-template-columns: repeat(2, minmax(0, 1fr)); }` and tighten the Packer card header (`.pack-cards .card h3` keeps `margin: 0`) so the first row of 2 cards fits within 800 px at 1280 × 800 (FR-027 boundary)

**Checkpoint**: FR-027 and FR-028 met.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T010 Update the header comment of frontend/src/components/PackingView.tsx to cite FR-025..FR-028 (A4-CR-4) alongside FR-015..FR-017
- [X] T011 Run `npm test` and `npx tsc --noEmit` in frontend/ and a production build to a scratch folder (`npx vite build --outDir <scratch>`; there is no plain `build` script, and `build:v2` would overwrite the deployed `v2/` folder) and confirm they pass; confirm `git diff --stat` touches only frontend/src/components/PackingView.tsx, frontend/src/styles.css and specs/003-packer-readability/ (specs/001-* and specs/002-* untouched)
- [X] T012 Follow specs/003-packer-readability/quickstart.md manual spot checks (tap text toggles, disabled rule, no line movement, dark mode, other views unchanged)

---

## Dependencies & Execution Order

- T001 → T002 → US1 (T003, T004) → US2 (T005, T006) → US3 (T007, T008, T009) → Polish (T010–T012).
- US1, US2 and US3 are logically independent (each delivers one FR group) but share the same two
  files, so they run sequentially to avoid edit conflicts.

## Parallel Opportunities

- None inside a story (same files). Within a story, the TSX edit and its CSS edit could be done by two
  people in parallel only if coordinated on class names, which are fixed in this document.

## Implementation Strategy

- **MVP**: Phase 1–3 (US1: tap targets) — removes the gloved-finger miss problem.
- **Increment 2**: US2 (ticked cues) — answers "which lines are already ticked".
- **Increment 3**: US3 (text size, swap marker, 2-column layout) — answers "which ones are swaps".
- After each increment, run the measurement script and read the matching AC block.
