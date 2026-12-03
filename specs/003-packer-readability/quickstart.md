# Quickstart: Verify Packer List Readability (A4-CR-4)

## Prerequisites

- Node.js and npm; Python 3 with the dependencies of the group's measurement script.
- The group repository's `docs/a4/baseline/measure_packing.py` (not part of this branch).

## Run the branch

```bash
cd frontend
npm install
npm test        # existing domain tests must still pass (FR-015/016/017 unchanged)
npm run dev     # note the local URL, e.g. http://localhost:5173/
```

## Automated checks (SC-008..SC-011)

```bash
python3 docs/a4/baseline/measure_packing.py http://localhost:5173/ out-branch
```

Read `out-branch/summary.txt`:

| Block | Expect (minimum → target) |
|---|---|
| First lines | ≥ 2 member cards fully visible |
| AC-1 | smallest line/button target ≥ 44 × 44 → 48 × 48; axe 0 WCAG 2.2 A/AA violations |
| AC-2 | ≥ 1 non-color differing property besides checkbox → text differs ("Packed") + `text-decoration` |
| AC-3 | item text ≥ 16 px → 18 px |
| AC-4 | marker contains "Swap" and "Potatoes", size ≥ item text, before item name |

Open `out-branch/packing-gray.png`: ticked lines (struck through, "✓ Packed") and the swap marker are
visible in grayscale.

## Manual spot checks

1. Packer view: tap the text of a line (not the checkbox) → it ticks; tap again → it unticks.
2. With one line unticked, "Mark box checked" is disabled.
3. Tick a line: no line moves.
4. Switch OS to dark mode: text still readable, cues still visible.
5. Planner, Member and Requests views look as in V2.

## Manual gloved test (SC-012)

Follow the spec's SC-012 procedure: two runs on V2 (https://jyeh2.github.io/ReqsforInfoSys/v2/) and two
on the branch, same person and device, recording wrong taps, errors left and time.
