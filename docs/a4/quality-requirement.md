# Quality requirement (Step 3)

Each member pastes sections 1 to 3 of this file as the first message of the Claude Code session.

## 1. Selected change request

**ID:** A4-CR-4

**From:** Hank, farm owner

**Request:** "Out in the shed the crew squint at the tablet and keep asking me which lines are already
ticked and which ones are swaps. Some of them can't tell the colours apart, and gloved fingers miss the
little boxes. The packing list has to be readable and usable for everybody on the crew."

**Stated reason:** Packers who cannot read the list skip or double-pack lines, so an approved swap can
miss the member's box.

## 2. Requirement

We refined Hank's words in three steps.

1. Hank's words: "The packing list has to be readable and usable for everybody on the crew."
2. Each packer can see which lines are ticked and which lines are swaps, and can tick a line. The packer
   works on a tablet in the shed, wears gloves, and may not tell colors apart.
3. The testable requirement:

> **QR-1.** WHEN a packer opens a member's packing list on a tablet (a 1280 × 800 CSS px touch
> screen), THE SYSTEM SHALL give each line and each box button a tap target of at least 44 × 44 CSS px.
> THE SYSTEM SHALL show whether a line is ticked with a cue other than the checkbox, and that cue
> SHALL NOT depend on color. THE SYSTEM SHALL mark each swap line with a text marker that contains the
> word "swap" (in any letter case) and is at least as large as the item text. THE SYSTEM SHALL show item
> text at 16 px or larger. The lines on each list, their order and the packing rules (FR-015, FR-016,
> FR-017) SHALL stay the same.

The change concerns only the Packer view. It does not change the planner, the member view or the swap
rules. FR-015, FR-016, FR-017 and SC-004 are defined in `specs/002-csa-box-swaps-v2/spec.md`.

## 3. Acceptance criteria

All automated checks use one script. The script lives in the group repository at
`docs/a4/baseline/measure_packing.py`. The coding agent does not need it. A teammate runs these commands
from the group repository. The script needs internet, because it loads the axe audit from a CDN.

```
pip install playwright
playwright install chromium     # or set CHROME=/usr/bin/google-chrome to use an installed Chrome
python3 docs/a4/baseline/measure_packing.py <app url> <output folder>
```

For V2, the app URL is `https://jyeh2.github.io/ReqsforInfoSys/v2/`. For a branch, the teammate serves
the branch in a second terminal with `cd frontend && npm install && APP_VERSION=v2 npm run dev`. The app
URL is then `http://localhost:5173/ReqsforInfoSys/v2/`.

The script opens the app in a 1280 × 800 touch viewport and resets the demo. It publishes the box as
Lucia, requests Potatoes → Sweet potatoes as Raj, then approves and confirms as Lucia. In the Packer
view it ticks Raj's first three lines and leaves Raj's box open. It also ticks every line of Mei's box
and marks Mei's box checked. It then measures the list and writes `summary.txt`, `measurements.json`
and two screenshots. The script finds elements by role and text, so it still works when a branch
changes the markup of the packing list.

### AC-1: Tap targets fit a gloved finger

- **What is measured:** The tap target of each line's tick control, and of each box button ("Mark box
  checked", "Unmark box"). The actor is a packer. The conditions are a confirmed box with 4 members and
  1 approved swap, in a 1280 × 800 touch viewport. The tap target of a line is the whole area where a
  click ticks that line and no other line.
- **How the criterion is measured:** Automated. Read the "AC-1" block of `summary.txt`. For each line of
  Sam's card and for Raj's swap line, the script clicks outward from the centre of the tick control. It
  finds how far up, down, left and right a click still ticks that line alone. It uses mouse clicks, so
  the browser's touch adjustment does not enlarge the result. It reports the smallest width and height of
  these areas, and the smallest box button.
- **Target:** 48 × 48 CSS px or larger for each line and each box button.
- **Minimum acceptable:** 44 × 44 CSS px (WCAG 2.2 SC 2.5.5, Target Size (Enhanced)).
- **Boundary:** A tap on a ticked line still unticks it, so an accidental tick takes one tap to undo.
  "Mark box checked" still stays disabled until each line is ticked (FR-016). The axe audit in the script
  still reports 0 WCAG 2.2 A and AA violations.

### AC-2: A ticked line looks different without color and without the checkbox

- **What is measured:** The difference between a ticked line and an unticked line in the Packer view,
  apart from the checkbox itself. The conditions are the same as AC-1. The check uses lines in boxes
  that are not yet marked checked, so a cue that appears only on a finished box does not count.
- **How the criterion is measured:** Automated. Read the "AC-2" block of `summary.txt`. For each of
  Raj's three ticked lines, the script finds the same item unticked in another open card. It compares
  the line and every element inside it, including `::before` and `::after` content and the text. It
  counts the cues that differ. A change in color, background, opacity, filter or border color does not
  count as a cue. A change in text, strike through, font weight, font style, border width, an added
  element or added `::before` or `::after` content counts. The block reports the cues for each line.
- **Target:** Each ticked line shows two cues that do not use color, for example a "Packed" label and a
  strike through.
- **Minimum acceptable:** Each ticked line shows one cue that does not use color, other than the
  checkbox.
- **Boundary:** Text on ticked and unticked lines keeps a contrast ratio of at least 4.5:1 (WCAG SC
  1.4.3). A faded ticked line must still meet that ratio. Lines do not move or reorder when a packer ticks
  them.

### AC-3: Item text is readable at arm's length

- **What is measured:** The font size of the item name (for example "Carrots") on each line of the
  Packer view, in the same conditions as AC-1.
- **How the criterion is measured:** Automated. Read the "AC-3" block of `summary.txt`. The script finds
  the text that holds each item name and reads the font size of the element around that text. It reports
  the smallest and largest size across all 28 lines.
- **Target:** 18 px or larger.
- **Minimum acceptable:** 16 px or larger.
- **Boundary:** The packing list still shows at least 2 member cards in full at 1280 × 800 without
  scrolling. The first lines of `summary.txt` report this count. The lines on each list stay the same
  (FR-015).

### AC-4: A swap line is easy to spot

- **What is measured:** The swap marker on the line for Raj's approved swap (2 lb Sweet potatoes in
  place of Potatoes), in the same conditions as AC-1.
- **How the criterion is measured:** Automated. Read the "AC-4" block of `summary.txt`. The script takes
  the largest visible element in the line whose own text contains "swap" in any letter case. It reports
  that marker's text and font size, whether the line names the replaced item (Potatoes), and whether the
  marker sits before the item name on screen. It prints "NO SWAP MARKER FOUND" when no marker exists.
- **Target:** The marker contains the word "swap" in any letter case, and the line names the replaced
  item. The marker's font size is at least the item text size. The marker sits before the item name.
- **Minimum acceptable:** The marker contains the word "swap" in any letter case, and its font size is at
  least the item text size.
- **Boundary:** Only approved swaps carry a marker. Declined, late and unreviewed requests never appear
  on a packing list (FR-015, FR-017, SC-004).

### AC-5: A gloved packer packs four boxes without mistakes

- **What is measured:** Mistakes and time while a packer ticks a full set of lists. The actor is a
  teammate wearing work gloves. The device is a touch tablet or touch laptop that shows the app at
  1280 × 800. We record the glove type and the device model, and we use the same gloves and device for
  every run.
- **How the criterion is measured:** Manual. A second teammate sets up the data by hand with the same
  steps as the script: Reset demo, publish as Lucia, request Potatoes → Sweet potatoes as Raj, approve and
  confirm as Lucia, then open the Packer view with no lines ticked. The packer ticks each line of the 4
  cards from top to bottom and taps "Mark box checked" on each card. The second teammate records three
  numbers:
  - Wrong taps. A wrong tap is any tap that does not tick the intended line: it ticks or unticks another
    line, or it does nothing. A tap that the packer makes on purpose to undo a wrong tap does not count
    again.
  - Errors left at the end: lines in the wrong state after the last "Mark box checked".
  - The time from the first tap to the last "Mark box checked".

  The same person runs the test three times on V2 and three times on the branch. We report each run and
  the median of the three.
- **Target:** 0 wrong taps and 0 errors left at the end, in each run.
- **Minimum acceptable:** At most 2 wrong taps per run, all corrected, and 0 errors left at the end.
- **Boundary:** The median time on the branch is no more than 20% above the median time on V2. Lucia
  needs the list to stay "quick to use in the shed".

## 4. Supporting analysis

We used two methods: WCAG 2.2 success criteria and a task analysis of the packer.

### WCAG 2.2 success criteria

We measured V2 with the script in section 3. The results are in
[`baseline/v2/summary.txt`](baseline/v2/summary.txt).

| Success criterion | Level | What it asks | V2 result | How we use it |
| --- | --- | --- | --- | --- |
| 1.4.1 Use of Color | A | Color is not the only cue | Passes. The check mark and the text "swap for Potatoes" are not color cues. | Boundary. AC-2 asks for more than this criterion. |
| 1.4.3 Contrast (Minimum) | AA | Text contrast of 4.5:1 | Passes. We computed 15.8:1 for item text and 10.4:1 for the swap tag. | Boundary in AC-2. |
| 1.4.11 Non-text Contrast | AA | Contrast of 3:1 against adjacent colors | Passes. The green border of a finished card has 6.3:1 against the white card surface. | Covered by the axe boundary. |
| 2.5.8 Target Size (Minimum) | AA | 24 × 24 px, or enough spacing | Passes through the spacing exception. axe reports its `target-size` rule as passed. | Too weak for gloves. We replaced it with 2.5.5. |
| 2.5.5 Target Size (Enhanced) | AAA | 44 × 44 px | Fails. The clickable area of a line is 19.2 px high at the smallest, and the box buttons are 27.7 px high. | AC-1. |

We first drafted the criteria from 1.4.1, 1.4.3 and 2.5.8. The V2 baseline passed all three, and axe
found 0 violations. These criteria could not show the problem Hank describes. We therefore wrote AC-1
to AC-4 against what V2 fails: target size for gloves, a ticked cue beyond the 13 px check mark, text
size, and the size and place of the swap marker.

### Task analysis of the packer

| Step | Packer action | Obstacle in V2 | Criterion |
| --- | --- | --- | --- |
| 1 | Finds the member's card | None found. Four cards fit on one screen. | Boundary in AC-3 |
| 2 | Reads the next unticked line | Ticked and unticked lines differ only by a 13 px check mark. | AC-2 |
| 3 | Reads the item and quantity | Item text is 14.4 px. | AC-3 |
| 4 | Sees whether the line is a swap | The marker is 11.5 px, sits after the item name and wraps to a second line. | AC-4 |
| 5 | Ticks the line with a gloved finger | The clickable area of a line is 19.2 px high. | AC-1, AC-5 |
| 6 | Checks that each line is ticked | Same obstacle as step 2. | AC-2 |
| 7 | Taps "Mark box checked" | The button is 27.7 px high. | AC-1, AC-5 |

## 5. Assumptions

| Assumption | Reason | Evidence that would overturn the assumption |
| --- | --- | --- |
| A 1280 × 800 touch viewport stands for the shed tablet. | Hank names a tablet. Lucia wants the list to work "on a phone or tablet" (T3/Lucia:86, T3/Lucia:90). 1280 × 800 is a common 10 inch tablet size in landscape. | The crew uses phones, or a tablet with a much smaller screen. |
| Gloved fingers need 44 px at least and 48 px ideally. | WCAG SC 2.5.5 sets 44 px for bare fingers. Material Design uses 48 dp. Gloves make the contact area larger. | AC-5 shows wrong taps at 48 px, or no wrong taps at a smaller size. |
| Item text of 16 px at least and 18 px ideally is readable at arm's length. | 16 px is the default browser text size. The tablet lies on the packing table about an arm's length away. | Packers in AC-5 still misread items at 18 px. |
| A grayscale view is a fair test for packers who cannot tell colors apart. | Grayscale removes all hue. It is stricter than a red and green simulation. | A crew member reports a problem that the grayscale view does not show. |
| The 13 px check mark alone is not enough to show a ticked line. | Hank says the crew keeps asking which lines are ticked. | Packers in AC-5 identify ticked lines reliably on V2. |
| Packing may take up to 20% longer. | A missed swap costs more time than slower ticking. Lucia had to find and correct a box by hand after a stale list (T1/Lucia:62). | Lucia says that slower packing is not acceptable. |
| The mock data (4 members, 7 lines each) is enough to test the change. | All data in the prototype is mock data (spec A-3). | Real lists are much longer, so scrolling becomes the main problem. |

## 6. Trade-off

The packing list gives up density and some speed. Larger rows and text make each card taller, so a
packer sees fewer lines at once and scrolls more. The packer view will also look different from the
planner and member views.

Lucia and Hank can accept this loss. Hank asked for the change because packers already lose time
asking him which lines are ticked. A missed swap also costs more than a slower tick. Lucia described
reopening and correcting boxes by hand (T1/Lucia:62, T3/Lucia:63). The boundary in AC-5 caps the loss at
20% of the V2 packing time, and the boundary in AC-3 keeps at least 2 cards on screen.

## 7. Baseline on Prototype V2

We measured the deployed V2 at https://jyeh2.github.io/ReqsforInfoSys/v2/ on 2026-12-03. The raw
output is in [`baseline/v2/`](baseline/v2/).

| Criterion | Result on V2 | Passes? | Evidence |
| --- | --- | --- | --- |
| AC-1 | Smallest clickable area of a line 97.9 × 19.2 px (checkbox 13 × 13 px). Box buttons 27.7 px high. | No | `baseline/v2/summary.txt`, AC-1 block |
| AC-2 | 0 of 3 ticked lines show a cue. Only the 13 px check mark differs. | No | `baseline/v2/summary.txt`, AC-2 block; `baseline/v2/packing-gray.png` |
| AC-3 | Item names are 14.4 px on all 28 lines. | No | `baseline/v2/summary.txt`, AC-3 block |
| AC-4 | The marker "swap for Potatoes" is 11.52 px (item text 14.4 px). It names the replaced item but sits after the item name and wraps to a second line. | No | `baseline/v2/summary.txt`, AC-4 block; `baseline/v2/packing.png` |
| AC-5 | Not yet measured. A teammate with gloves and a touch device must run it on V2 before Step 4. A simulation of off target taps on V2 gave 0 wrong taps per run with a 4 px spread, 1 to 2 with 7 px and 0 to 6 with 10 px. V2 may therefore meet the minimum of at most 2 wrong taps with thin gloves. If the V2 runs meet it, we tighten the minimum before Step 4. | To be measured | Simulation only, not evidence for the criterion |
| Boundaries | axe: 0 WCAG 2.2 A and AA violations. 4 of 4 cards in full view at 1280 × 800. Item text contrast 15.8:1. | Reference values | `baseline/v2/summary.txt` |
