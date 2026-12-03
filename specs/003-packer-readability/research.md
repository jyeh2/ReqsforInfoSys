# Research: Packer List Readability (A4-CR-4)

No `NEEDS CLARIFICATION` items were left in the spec. The decisions below resolve design choices for
FR-025..FR-028.

## R-1: Shape of the line tap target (FR-025)

- **Decision**: Each line's `<label>` (which wraps the checkbox) is a full-width flex row with
  `min-height: 48px`; the checkbox itself is enlarged to 24 × 24 px. Lines are separated by a 4 px gap
  so adjacent targets do not touch.
- **Rationale**: A tap anywhere on the label toggles the native checkbox, so the checkbox and its label
  form one target (AC-1 definition). A native checkbox keeps keyboard and screen reader behavior and the
  existing one-tap untick (FR-016 boundary).
- **Alternatives considered**: Custom toggle button (re-implements checkbox semantics, axe risk);
  enlarging only the checkbox (label text would remain a separate small target in practice).

## R-2: Box buttons (FR-025)

- **Decision**: Replace `className="small"` on the box button with a Packer-only `pack-box-button`
  class: full card width, `min-height: 48px`, 1 rem text. The disabled rule (FR-016) is untouched.
- **Rationale**: `button.small` is shared with the header presets; changing it would alter other views.

## R-3: Ticked-state cues that do not use color (FR-026)

- **Decision**: Two cues: (1) a text label "✓ Packed" in a bordered pill shown in a reserved status slot
  on the right of the line; (2) a strike-through on the item text. Text color stays `var(--text)` (no
  fading), so contrast is unchanged from the unticked line.
- **Rationale**: Text and line-through survive grayscale and color-blindness; meets the AC-2 target of
  two cues. Not fading avoids any 4.5:1 risk.
- **No layout shift**: the status slot has a fixed minimum width and is always rendered (empty when
  unticked); strike-through and the pill do not change line height; font weight is not changed on tick.
- **Alternatives considered**: Background tint (color-only, fails FR-026); bolding (changes text width,
  can reflow); opacity fade (contrast risk).

## R-4: Item text size and fit on screen (FR-027)

- **Decision**: Item text 1.125 rem (18 px). The Packer view's card grid becomes 2 columns
  (`minmax(400px, 1fr)` within the 1000 px main column) instead of the shared 4-column `.cards` grid.
- **Rationale**: At 18 px in ~230 px wide cards, most lines would wrap to 2–3 rows and a card with 7
  lines would exceed the 800 px viewport. In ~460 px cards each line fits on one row. Budget: header
  ≈ 160 px, section top ≈ 70 px, card ≈ 7 × 52 + heading + button ≈ 500 px → the first row (2 cards)
  ends at an estimated ≈ 730 px, inside the 800 px viewport. This estimate is verified by the
  measurement script, not assumed.
- **Alternatives considered**: Keep 4 columns with 16 px text (meets minimum only, still wraps);
  widen `main` (affects all views).

## R-5: Swap marker (FR-028)

- **Decision**: Render the marker **before** the item text, as "Swap for Potatoes:", at the same
  1.125 rem size as the item text, bold, with a solid border (non-color cue) and the existing info
  colors. It appears only when `line.swappedFrom` is set, which the domain sets only for approved swaps
  (FR-015, unchanged).
- **Rationale**: Meets AC-4 target (word "Swap", replaced item, before the name, size ≥ item text).
- **Alternatives considered**: Keep the shared `.tag` style (0.72 rem, after the name: fails FR-028).

## R-6: Accessibility audit (boundary)

- **Decision**: Keep native `<input type="checkbox">` inside `<label>`; the status pill and swap marker
  are plain text inside the label, so the accessible name reads e.g. "Swap for Potatoes: 2 lb Sweet
  potatoes ✓ Packed". The "✓" glyph is `aria-hidden`. No new color pairs below 4.5:1 in light or dark
  theme (reuses `--text`, `--surface`, `--info-text`/`--info-bg`).
