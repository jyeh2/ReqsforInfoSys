# Feature Specification: Packer list usable with gloves and without color (A4-CR-4)

**Feature Branch**: `a4-discarded-haozhe`

**Created**: 2026-12-03

**Status**: Implemented

**Input**: Change request A4-CR-4 from Hank (farm owner): "Out in the shed the crew squint at the tablet and keep asking me which lines are already ticked and which ones are swaps. Some of them can't tell the colours apart, and gloved fingers miss the little boxes. The packing list has to be readable and usable for everybody on the crew."

**Discarded-spec note**: Earlier project specifications were removed for Assignment 4. This spec is written only from the current code (`frontend/src`), its unit tests, and the CR-4 requirement (QR-1) and acceptance criteria (AC-1 to AC-5). Identifiers FR-015, FR-016, FR-017 and SC-004 are used only as labels, quoted from the code comments and the change request. The behavior listed under "Existing behavior to preserve" was taken from the code and tests, not from the old spec.

## Scope

- **In scope**: The Packer view (`PackingView`) only: layout, tap targets, text size, ticked-line cue, swap marker.
- **Out of scope**: The planner view, the member view, the swap rules, the domain logic (`domain/`), and the state reducer.

## Existing behavior to preserve (from code and tests)

- **P-1 (FR-015, `domain/packing.ts`)**: A packing list exists only once the box plan is `confirmed`. Before that the view shows "Packing lists are available after the box is confirmed."
- **P-2 (FR-015, `domain/memberBox.ts`)**: Each member's list is the plan lines in plan order, with that member's *approved* swaps applied in place: the substitute item and quantity replace the original line, which keeps `swappedFrom`. Pending, declined and not-reviewed requests never change a list (`packing.test.ts`, `memberBox.test.ts`).
- **P-3 (FR-016, `domain/packing.ts`, `state/reducer.ts`)**: Tapping a line toggles its tick (`toggleCheck`), so a ticked line is unticked with one tap. "Mark box checked" is disabled until every line is ticked. Once marked it reads "Unmark box". A box counts as "Checked" only while it is marked *and* every line is ticked.
- **P-4 (FR-017)**: From packing start the view shows "Lists locked — packing has started, no further changes."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Tick lines reliably with gloves (Priority: P1)

A packer in the shed, wearing work gloves, uses a 1280 × 800 touch tablet. The packer ticks each line of a member's list and then marks the box checked, without hitting the wrong line.

**Why this priority**: If a tap misses or ticks the wrong line, a line can be skipped or double-packed. That is the failure Hank reported.

**Independent Test**: Measure each line's tap area and each box button at 1280 × 800 (AC-1), and run the gloved packing trial (AC-5).

**Acceptance Scenarios**:

1. **Given** a confirmed box with 4 members and 1 approved swap, **When** the packer taps anywhere on a line's row, **Then** that line, and only that line, toggles. The area that does this is at least 44 × 44 CSS px (target 48 × 48).
2. **Given** a ticked line, **When** the packer taps it again, **Then** it is unticked.
3. **Given** a list with some lines unticked, **When** the packer looks at the box button, **Then** "Mark box checked" is disabled. The button is at least 44 × 44 CSS px (target 48 × 48).

---

### User Story 2 - See which lines are ticked without relying on color (Priority: P1)

A packer who cannot tell colors apart can see, at a glance, which lines are packed.

**Why this priority**: A packer who misreads ticked lines skips or double-packs them.

**Independent Test**: Compare a ticked line with the same item unticked in another open box (AC-2).

**Acceptance Scenarios**:

1. **Given** an open box with some lines ticked, **When** the packer views the list, **Then** each ticked line differs from an unticked line by at least one non-color cue besides the checkbox (target: two cues, here a "✓ Packed" / "To pack" text label and a strike-through of the item text).
2. **Given** a line, **When** the packer ticks it, **Then** no line moves or reorders. All text keeps a contrast ratio of at least 4.5:1.

---

### User Story 3 - Read items and spot swaps at arm's length (Priority: P2)

A packer reads item names from arm's length and can tell at once which line is a member's approved swap and what it replaces.

**Why this priority**: A missed swap means the member's approved substitute does not reach their box.

**Independent Test**: Measure item font sizes on all 28 lines (AC-3) and inspect Raj's swap line (AC-4).

**Acceptance Scenarios**:

1. **Given** the Packer view at 1280 × 800, **When** the packer reads any line, **Then** the item text is at least 16 px (target 18 px), and at least 2 member cards are visible in full without scrolling.
2. **Given** Raj's approved swap Potatoes → Sweet potatoes, **When** the packer views Raj's list, **Then** the line shows a marker containing the word "swap". The marker is at least as large as the item text and sits before the item name, and the line names the replaced item (Potatoes).
3. **Given** a pending, declined or not-reviewed request, **When** the packer views that member's list, **Then** the original line appears with no swap marker.

### Edge Cases

- A long item name or a swap line wraps onto two text rows. The line grows taller, and its tap area still fills the whole row.
- A box is marked checked and the "Checked" badge appears. The lines below the card header do not shift.
- Dark color scheme: all cues still work, and contrast still meets 4.5:1.
- A narrow viewport (below about 800 px): cards stack in one column, and the tap areas stay full width.

## Requirements *(mandatory)*

### Functional Requirements

- **CR4-FR-001 (QR-1, tap targets)**: In the Packer view, each line's tap target MUST be the whole line row, at least 44 × 44 CSS px (target 48 × 48). A tap anywhere on it toggles that line only. Rows MUST NOT leave dead gaps between them.
- **CR4-FR-002 (QR-1, tap targets)**: "Mark box checked" and "Unmark box" MUST be at least 44 × 44 CSS px (target 48 × 48).
- **CR4-FR-003 (QR-1, ticked cue)**: A ticked line MUST show at least one cue other than the checkbox that does not depend on color (target: two). This implementation uses (a) a status label that reads "To pack" when unticked and "✓ Packed" when ticked, and (b) a strike-through of the item text.
- **CR4-FR-004 (ticked cue stability)**: Ticking or unticking MUST NOT move, resize or reorder any line. The status label MUST keep a fixed size.
- **CR4-FR-005 (QR-1, swap marker)**: Each approved-swap line MUST show a text marker containing "swap" (any case), before the item name, at a font size at least that of the item text. The line MUST name the replaced item.
- **CR4-FR-006 (QR-1, text size)**: Item text MUST be at least 16 px (target 18 px).
- **CR4-FR-007 (layout)**: At 1280 × 800, at least 2 member cards MUST be visible in full without scrolling.
- **CR4-FR-008 (no rule change)**: The lines, their order, and the behavior P-1 to P-4 MUST stay unchanged. No change to `domain/` or `state/`.
- **CR4-FR-009 (accessibility)**: The Packer view MUST have 0 axe WCAG 2.2 A/AA violations. All text MUST keep a contrast ratio of at least 4.5:1, including on ticked lines.

### Key Entities

- **Packing line**: One `MemberLine` (item, quantity, optional `swappedFrom`) plus its ticked state from `packingChecks[memberId]`. The data is unchanged by this feature.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **AC-1**: The smallest line tap area and the smallest box button are at least 44 × 44 CSS px (target 48 × 48).
- **AC-2**: Each of Raj's three ticked lines shows at least 1 non-color cue besides the checkbox (target 2).
- **AC-3**: Item font size is at least 16 px on all 28 lines (target 18 px). At least 2 cards are fully visible at 1280 × 800.
- **AC-4**: Raj's swap line has a "swap" marker at least as large as the item text, before the item name, and naming Potatoes.
- **AC-5 (manual)**: A gloved packer packs 4 boxes with at most 2 corrected wrong taps per run and 0 errors left at the end (target 0 and 0). The median time is no more than 20% above V2.

## Assumptions

- The cards change from 4 per row (220 px minimum width) to 2 per row (380 px minimum width), so that 18 px lines fit with a status label. The crew must scroll once to reach the last 2 cards. AC-3 requires only 2 fully visible cards. AC-5 measures whether the scroll costs too much time.
- The status label is `aria-hidden`, because the checkbox already exposes its ticked state to screen readers. The swap marker and the "(replaces …)" text are part of the checkbox's accessible name.
- AC-5 is a manual trial and is not run as part of this change.
