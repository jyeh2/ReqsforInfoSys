# Feature Specification: Packer List Readability (A4-CR-4)

**Feature Branch**: `a4-accumulated-prakhargupta`

**Created**: 2026-12-03

**Status**: Draft

**Input**: Change request A4-CR-4 from Hank (farm owner): "Out in the shed the crew squint at the
tablet and keep asking me which lines are already ticked and which ones are swaps. Some of them can't
tell the colours apart, and gloved fingers miss the little boxes. The packing list has to be readable
and usable for everybody on the crew." Stated reason: packers who cannot read the list skip or
double-pack lines, so an approved swap can miss the member's box.

**Baseline**: This is a **delta specification** on top of
[`specs/002-csa-box-swaps-v2/spec.md`](../002-csa-box-swaps-v2/spec.md) (V2). Everything in V2 stays
in force unless this document says it changes. This document states only (a) what changes and
(b) what must not change. `specs/001-*` and `specs/002-*` are not edited.

## Scope of the Change

| | In scope | Out of scope (unchanged) |
|---|---|---|
| View | Packer view (packing lists) | Planner view, Member view, Requests view, header |
| What changes | How each line and each box button is presented: size of tap targets, ticked-state cues, swap marker, item text size | Which lines appear, their order, quantities, the packing rules FR-015, FR-016, FR-017, swap rules FR-010–FR-014 |
| Data | None | Mock data, state, rules in the domain layer |

Goal trace: SG-13 subtree (Packing), specifically SG-14 (packing list reflects approved swaps) and
SG-15 (packers check off each item). The change is a **quality requirement** on goals already in
sprint scope; it adds no new goal.

## What Changes

### Quality requirement QR-1 (from A4-CR-4)

> **QR-1.** WHEN a packer opens a member's packing list on a tablet (a 1280 × 800 CSS px touch
> screen), THE SYSTEM SHALL give each line and each box button a tap target of at least 44 × 44 CSS px.
> THE SYSTEM SHALL show whether a line is ticked with a cue other than the checkbox, and that cue
> SHALL NOT depend on color. THE SYSTEM SHALL mark each swap line with a text marker at least as large
> as the item text. THE SYSTEM SHALL show item text at 16 px or larger. The lines on each list, their
> order and the packing rules (FR-015, FR-016, FR-017) SHALL stay the same.

QR-1 is refined into the new functional requirements FR-025 to FR-028 below.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Gloved packer ticks lines reliably (Priority: P1)

A packer in the shed, wearing work gloves, works through each member's packing list on a touch tablet.
Every line and every box button is large enough to hit with a gloved finger on the first try, and a
tap anywhere on a line ticks or unticks it.

**Why this priority**: Missed or wrong taps are the direct cause of skipped and double-packed lines
(A4-CR-4 stated reason).

**Independent Test**: In a 1280 × 800 touch viewport, measure the tap target of each line and each box
button; tap a line's text (not the checkbox) and confirm it toggles.

**Acceptance Scenarios**:

1. **Given** a confirmed box with 4 members and 1 approved swap, **When** the packer opens the
   packing lists at 1280 × 800, **Then** every line's tap target (checkbox together with its label)
   and every "Mark box checked" / "Unmark box" button is at least 44 × 44 CSS px (target 48 × 48).
   (FR-025)
2. **Given** a ticked line, **When** the packer taps anywhere on that line, **Then** the line becomes
   unticked with that single tap. (FR-025, FR-016 unchanged)
3. **Given** a list with at least one unticked line, **When** the packer looks at the box button,
   **Then** "Mark box checked" is still disabled. (FR-016 unchanged)

---

### User Story 2 - Ticked lines are obvious without color (Priority: P1)

A packer who cannot tell colors apart can still see at a glance which lines are already ticked,
without having to look at the small checkbox.

**Why this priority**: Hank's crew "keep asking which lines are already ticked"; some cannot tell
colors apart.

**Independent Test**: Tick a line in one card and compare it with the unticked line in the same
position in another card, in grayscale.

**Acceptance Scenarios**:

1. **Given** a ticked line and an unticked line, **When** the packer compares them, **Then** the
   ticked line shows at least one cue that is neither color nor the checkbox (target: two, e.g. a
   "Packed" text label and a strike-through). (FR-026)
2. **Given** any line, ticked or unticked, **When** its text contrast is measured, **Then** it is at
   least 4.5:1. (FR-026)
3. **Given** a list, **When** the packer ticks a line, **Then** no line moves or changes order.
   (FR-026, FR-015 unchanged)

---

### User Story 3 - Item text and swaps are readable at arm's length (Priority: P2)

A packer holding produce at arm's length from the tablet can read each line's quantity, unit and name,
and can spot the swap line before reading the item name.

**Why this priority**: Without a readable swap marker, the approved swap — the whole point of SG-14 —
can miss the member's box.

**Independent Test**: Measure the item text font size on each line; read the marker on Raj's approved
swap (2 lb Sweet potatoes in place of Potatoes).

**Acceptance Scenarios**:

1. **Given** the packing lists at 1280 × 800, **When** item text is measured, **Then** quantity, unit
   and name are 16 px or larger (target 18 px). (FR-027)
2. **Given** Raj's approved swap, **When** the packer views Raj's list, **Then** the line carries a
   text marker that contains the word "Swap" and a font size at least that of the item text (target:
   it also names the replaced item, "Potatoes", and comes before the item name). (FR-028)
3. **Given** the packing lists at 1280 × 800, **When** the page first loads, **Then** at least 2
   member cards are fully visible without scrolling. (FR-027)
4. **Given** a declined, late or not-reviewed request, **When** the packer views that member's list,
   **Then** it does not appear and no line carries a swap marker for it. (FR-028, FR-015, FR-017
   unchanged)

---

### Edge Cases

- **Box marked checked, then a line unticked**: unchanged V2 behavior — the "Unmark box" button stays
  available; the larger tap target must not change this rule. (FR-016 unchanged)
- **Lists locked (packing started)**: the "Lists locked" notice and all V2 locking rules are unchanged;
  only presentation of lines changes. (FR-017 unchanged)
- **Box not confirmed**: the "available after the box is confirmed" message is unchanged. (FR-015
  unchanged)
- **Long item names or swap markers**: text may wrap onto a second line; the whole line remains one tap
  target and still meets the minimum size.
- **Ticked and faded line**: if a ticked line is visually de-emphasized, its text still meets 4.5:1
  contrast.

## Requirements *(mandatory)*

### Functional Requirements — what changes

All new requirements apply to the **Packer view only**.

- **FR-025** [SG-15] **[A4-CR-4]**: Each packing-list line MUST be a single tap target (the tick
  control together with its label text) of at least 44 × 44 CSS px, and each box button ("Mark box
  checked", "Unmark box") MUST be at least 44 × 44 CSS px, at a 1280 × 800 touch viewport. Target:
  48 × 48 CSS px.
- **FR-026** [SG-15] **[A4-CR-4]**: A ticked line MUST differ from an unticked line by at least one cue
  that does not depend on color and is not the checkbox (target: two, e.g. a visible "Packed" text
  label and a strike-through of the item text). Text on ticked and unticked lines MUST keep a contrast
  ratio of at least 4.5:1. Ticking a line MUST NOT move or reorder any line.
- **FR-027** [SG-14, SG-15] **[A4-CR-4]**: Item text (quantity, unit, name) on each line MUST be at
  least 16 px (target 18 px). At 1280 × 800, at least 2 member cards MUST be fully visible without
  scrolling.
- **FR-028** [SG-14] **[A4-CR-4]**: Each swap line MUST carry a text marker containing the word "Swap",
  with a font size at least that of the item text. Target: the marker also names the replaced item
  and appears before the item name. Only approved swaps carry a marker.

### What must not change

- **FR-015, FR-016, FR-017** stay exactly as in V2: the same lines appear on each list, in the same
  order, with the same quantities; "Mark box checked" stays disabled until every line is ticked; a
  tap on a ticked line unticks it; locking at packing start is unchanged.
- **SC-004** (V2) still holds: 100% of approved swaps appear; 0 declined, late or unreviewed requests
  appear.
- The planner view, member view, requests view, header, swap rules (FR-010–FR-014, FR-018, FR-023,
  FR-024) and mock data are unchanged.
- Accessibility does not regress: an automated audit reports 0 WCAG 2.2 Level A and AA violations on
  the Packer view.

## Success Criteria *(mandatory)*

Automated criteria are read from the `summary.txt` written by
`python3 docs/a4/baseline/measure_packing.py <app url> <output folder>` (1280 × 800 touch viewport; the
script publishes the box, requests Potatoes → Sweet potatoes as Raj, approves and confirms, ticks two of
Raj's lines and all of Mei's, and marks Mei's box checked).

### Measurable Outcomes

| ID | Criterion | Minimum acceptable | Target | Boundary (must still hold) |
|---|---|---|---|---|
| **SC-008** (AC-1) | Smallest tap target across all lines and box buttons | 44 × 44 CSS px | 48 × 48 CSS px | One tap unticks a ticked line; FR-016 disabled rule; 0 WCAG 2.2 A/AA violations |
| **SC-009** (AC-2) | Non-color cues on a ticked line besides the checkbox | 1 | 2 (e.g. "Packed" label + strike-through) | Text contrast ≥ 4.5:1 on ticked and unticked lines; no line moves when ticked; ticked lines stand out in `packing-gray.png` |
| **SC-010** (AC-3) | Item text font size | 16 px | 18 px | ≥ 2 member cards fully visible at 1280 × 800; lines unchanged (FR-015) |
| **SC-011** (AC-4) | Swap marker on Raj's approved swap | Contains "Swap"; size ≥ item text | Also names "Potatoes" and comes before the item name | Only approved swaps carry a marker (FR-015, FR-017, SC-004) |
| **SC-012** (AC-5, manual) | Gloved packer packs 4 boxes: wrong taps / errors left at end | ≤ 2 wrong taps per run, all corrected; 0 errors left | 0 wrong taps; 0 errors left | Branch median time ≤ 120% of V2 median (Lucia: "quick to use in the shed") |

SC-012 procedure: a teammate wearing work gloves, on a touch device showing the app at 1280 × 800,
starting from the script's state with Raj's and Mei's ticks cleared, ticks each line of the 4 cards in
order and marks each box checked; a second teammate records wrong taps, errors left, and time from the
first tap to the last "Mark box checked". Two runs on V2 and two on the branch, same person and device;
every run is reported.

## Assumptions

- The tablet is represented by a 1280 × 800 CSS px touch viewport (from A4-CR-4 refinement step 2).
  Other screen sizes are not a requirement of this change.
- "Item text" means the quantity, unit and item name of a line; the swap marker and "Packed" label are
  separate elements measured separately.
- The 48 × 48 target and the two-cue target come from the acceptance criteria, not from stakeholders;
  the minimums (44 × 44, WCAG 2.2 SC 2.5.5; one non-color cue; 16 px) are the binding requirement.
- The wording "Packed" for the ticked-state label is an analyst assumption (the acceptance criteria
  give it as an example); any non-color text cue satisfies FR-026.
- The measurement script `docs/a4/baseline/measure_packing.py` is provided by the group repository and
  is not part of this branch; it is not written or changed by this feature.
- SC-001–SC-007 from V2 are unchanged; this change adds SC-008–SC-012.
