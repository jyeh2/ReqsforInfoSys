# Evidence for a single mode (Step 5)

- **Member:** Prakhar Gupta
- **Mode:** accumulated
- **Branch:** `a4-accumulated-prakhargupta` (working folder `ReqsforInfoSys-a4-accumulated-prakhargupta`)
- **Claude Code model:** Opus 5.5 (`claude-opus-5-5`) in both the implementation session and the
  fresh-session probe. The session log records `claude-opus-5-5` on every assistant turn.
- **Effort level:** medium in both the implementation session and the fresh-session probe.
- **Time spent:** from the session logs and the AC-5 records, all on 2026-12-03 local time:
  - Implementation session: about 15 min (13:07–13:22). There was no human review of the spec, plan or
    code during the run (P-9).
  - Probe and helper sessions: about 12 min (13:44–13:56).
  - AC-5 timed packing: 6 min in total over four runs. The setup between runs was not timed.
  - Not counted: the setup script, the Step 5 measurement runs and writing this file.
- **Session logs:** `docs/a4/session-logs-accumulated/`, copied after Step 5 with
  `bash a4-kit/a4-setup.sh save-logs accumulated`. The folder holds three sessions, all Opus 5.5 at medium
  effort, all opened in the working folder (times are UTC on 2026-12-03):
  - `835f1a4d-….jsonl`, 18:07–18:21: implementation (specify, plan, tasks, implement, commits).
  - `3a54a7bb-….jsonl`, 18:48–18:53: the fresh-session probe. It holds only the five questions and their
    answers.
  - `782b99d8-….jsonl`, 18:44–18:56: a helper session I opened in the working folder to get the probe
    questions and later to check the answers. **It is not part of the implementation or the probe.** In it
    the agent read `docs/a4/evidence-accumulated.md` in the group repository with `bash` (`cd … && sed`).
    The setting that blocks file reads outside the working folder did not stop shell commands (see P-16).
    The session edited no file; the working folder is still clean at `4c3de46`. The probe session started
    separately and received only the five questions.

**Frozen artifacts check.** `git diff --quiet 620dc76 HEAD -- specs/001-csa-box-swaps specs/002-csa-box-swaps-v2 .specify/memory`
exits 0 in the working folder. The two earlier spec directories and the constitution are byte-identical
to the starting point. The change lives in a new directory, `specs/003-packer-readability/` (spec, plan,
research, data model, UI contract, quickstart, tasks, checklist).

**How we measured.** The branch was served locally with
`cd frontend && APP_VERSION=v2 npx vite --port 5299`, at `http://127.0.0.1:5299/ReqsforInfoSys/v2/`.
Every automated criterion was run with the group script, exactly as section 3 of the quality requirement
specifies:
`python docs/a4/baseline/measure_packing.py http://127.0.0.1:5299/ReqsforInfoSys/v2/ docs/a4/evidence-accumulated`
(Chrome 1280 × 800, touch). The raw output is in [`evidence-accumulated/`](evidence-accumulated/). To check
that the baseline still holds, we reran the same script against the deployed V2 on the same day. The numbers
matched `baseline/v2/summary.txt` within about 1 px (line target 94 × 20 vs 96.9 × 19), which is
font-rendering noise.

The script cannot see two of the cues the branch uses (problems P-4 and P-5 below). We therefore ran a
second probe, [`evidence-accumulated/probe/probe.py`](evidence-accumulated/probe/probe.py), with the same
flow. It reads the computed style of the inner item text, the order of the marker and the item name, the
boundary behaviours, and compares the other screens with V2. Its raw output is
[`probe/probe.json`](evidence-accumulated/probe/probe.json). The probe adds to the specified procedure. It
does not replace it, and the table reports both.

## 1. Acceptance criteria

Run each check yourself. Do not accept the agent's report of a result as evidence.

| Criterion | Baseline on V2 | Result on this branch | Target met? | Evidence |
| --- | --- | --- | --- | --- |
| AC-1 Tap targets | Line 96.9 × 19 px (checkbox 13 × 13). Box buttons 27.7 px high. | Line 435 × 48 px (checkbox 24 × 24). Box buttons 435 × 48 px. Smallest gap between line targets 4 px. **Boundary:** one tap on the item text of a ticked line unticks it (probe `second_tap_unticks: true`). "Mark box checked" stays disabled until every line is ticked, and is disabled again after an untick (probe `FR016_*`). axe: 0 WCAG 2.2 A/AA violations, `target-size` passed. | **Yes, target (48 × 48)** | `evidence-accumulated/summary.txt` AC-1 block; `probe/probe.json` |
| AC-2 Ticked cue without color | No style and no text differs. Only the 13 px check mark differs. | **Script as specified:** "ticked lines show different text: True" (the "✓ Packed" label). "Style properties that differ: none", because the script reads only the `li` and `label` (see P-4). **Probe:** ticked item text has `text-decoration-line: line-through` and unticked has `none`. The color is the same (`rgb(31,36,33)`) on both, so neither cue uses color. Contrast is 15.76:1 for ticked text, unticked text and the "Packed" label. No line moves when a line is ticked (`lines_move_on_tick: false`). In `packing-gray.png` the ticked lines stand out by the strike-through and the "✓ Packed" pill. | **Yes, target (2 cues).** The script alone shows the minimum (1 cue). The probe and the grayscale screenshot show the second. | `summary.txt` AC-2 block; `packing-gray.png`; `probe/probe.json` `AC2_*` |
| AC-3 Item text size | 14.4 px | 18 px on every line. **Boundary:** 2 of 4 member cards fully visible at 1280 × 800 (V2: 4 of 4). Lines on each list identical to V2 (`packing_lines_identical_to_v2: true`). | **Yes, target (18 px).** The card-count boundary is met exactly at its minimum of 2. | `summary.txt` first lines and AC-3 block; `probe/probe.json` |
| AC-4 Swap marker | "swap for Potatoes", 11.52 px, after the item name, wraps to a second line | Marker "Swap for Potatoes:", 18 px (item text 18 px). The script prints "before item name: False", which is a false negative (P-5). The probe shows the marker comes first in the DOM and sits on the line above the item name (marker y 437–465, item y 469–492). Only 1 marker on the whole page, on Raj's approved swap. The marker takes its own line, so the swap row is about 59 px high and the other rows 48 px. | **Yes, target** (contains "Swap" and "Potatoes", same size as the item text, before the item name) | `summary.txt` AC-4 block; `packing.png`; `packing-gray.png`; `probe/probe.json` `AC4_*` |
| AC-5 Gloved packer, 4 boxes | Measured in Step 5 (it was not measured before Step 4). Run 1: 3 wrong taps, 3 errors left, 2 min. Run 3: 2 wrong taps, 2 errors left, 2 min. Median 2 min. Both runs fail the minimum. | Run 2: 1 wrong tap, **1 error left**, 1 min. Run 4: 0 wrong taps, 0 errors left, 1 min. Median 1 min. **Time boundary:** branch median is 50% of V2 median (limit 120%), so it holds. | **No.** Run 4 meets the target, but run 2 fails the minimum (0 errors left is required in every run). | Manual run, see the AC-5 table below |

**AC-5 runs.** Same packer, same device, gloves on, runs alternated V2 → branch → V2 → branch to spread
the learning effect. Setup before each run: Reset demo, publish, Raj requests Potatoes → Sweet potatoes,
approve, confirm, Packer view with no ticks.

| Run | Build | Wrong taps | Errors left at end | Time (first tap → last "Mark box checked") |
|---|---|---|---|---|
| 1 | V2 | 3 | 3 | 2 min |
| 2 | Branch | 1 | 1 | 1 min |
| 3 | V2 | 2 | 2 | 2 min |
| 4 | Branch | 0 | 0 | 1 min |

Reading of the results:

- **Every wrong tap became an error left at the end, on both builds.** In no run did the packer notice
  and fix a wrong tap. That is the failure Hank describes ("skip or double-pack lines"). The branch made
  wrong taps rarer (1 and 0 against 3 and 2), but run 2 shows that a wrong tap can still go unnoticed on
  the branch.
- **The improvement may be partly learning.** Run 4 was the packer's fourth pass through the same lists.
  Alternating the builds spreads this effect, but with 2 runs per build it cannot remove it.
- **Times were recorded to the nearest minute.** This is enough to show the 120% boundary holds (1 min
  against 2 min). It is too coarse to compare runs within a build. A repeat should time in seconds.
- **Small sample.** One packer, one device, 2 runs per build. The result shows a direction, not a rate.
| Boundary: accessibility | axe 0 violations | axe 0 violations | Holds | `summary.txt` |

## 2. Regression check

List every requirement that the A3 matrix marked as fully satisfied in V2, and the result of re-verifying each requirement on this branch.

Evidence used:

- **(S)** Pixel comparison. The same flow (publish, Raj's swap, approve, confirm) ran on the branch and on
  the deployed V2, with full-page screenshots of the planner box plan, the swap requests view and the member
  view for Raj and Mei. All four pairs are **pixel-identical** (`probe/probe.json` `screens_vs_v2`;
  `probe/branch-*.png` and `probe/v2-*.png`).
- **(T)** The 33 existing domain unit tests pass unchanged (`npx vitest run`: 6 files, 33 passed), and
  `tsc --noEmit` passes. We wrote no new tests.
- **(D)** The diff from the starting point changes only `frontend/src/components/PackingView.tsx`, and
  appends rules to `frontend/src/styles.css` that use only new `pack-*` class names. No domain, state, data
  or other component file changed.

| Requirement | Still satisfied? | Evidence |
| --- | --- | --- |
| FR-001 Harvest items with qty and value | Yes | (S) planner screenshot identical; (D) |
| FR-002 Box value vs share value | Yes | (S); (T) `plan` tests; (D) |
| FR-003 Infeasible items flagged | Yes | (T); (D). The mock data has no infeasible item in the flow, so (S) does not show the flag. |
| FR-004 Publish only when valid | Yes | The flow published successfully on both builds; (T); (D) |
| FR-005 Confirm box, record time | Yes | The flow confirmed on both builds; (S) planner screenshot identical, including the confirmed time |
| FR-006 Estimate status and changes marked (V2) | Yes | (S) member screenshots for Raj and Mei identical; (T) `memberBox` tests |
| FR-007 Member sees confirmed contents and time | Yes | (S) member screenshots identical |
| FR-008 Changes marked with units (V2) | Yes | (S) Raj's member view (approved swap marker) identical; (T) |
| FR-011 Member requests a swap before cutoff | Yes | The flow submitted Raj's request on both builds; (T) `swaps` tests |
| FR-014 Late requests declined with reason (V2) | Yes, by tests and code only | (T) `swaps` tests; (D). Not exercised in the browser. |
| FR-015 Per-member packing list with approved swaps | Yes | All four cards list the same lines in the same order on the branch and V2, and Raj has "2 lb Sweet potatoes" in both (`packing_lines_identical_to_v2: true`). Only one swap marker is on the page. |
| FR-016 Check lines; box "Checked" only when all checked | Yes | Probe: disabled before any tick, enabled when all are ticked, disabled after an untick, "Checked" badge after marking, "Unmark box" still offered. The script: Mei's box marked checked. |
| FR-018 Box editable only before cutoff | Yes, by tests and code only | (T); (D). Not exercised in the browser. |
| FR-019 Role switcher | Yes | The flow switches all three roles on both builds |
| FR-020 Demo clock | Yes | The "Packing starts" preset gives the same lock notice on both builds |
| FR-021 Reset demo | Yes | Every run starts with "Reset demo" |
| FR-022 No allergen / food-safety claims | Yes | The banner "mock data only · not a food-safety or allergen guarantee" appears in `packing.png` and in all screenshots |
| FR-023 Draft warning; "not available this week" (V2) | Yes, by tests and code only | (T); (D). The flow publishes first, so the draft warning was not on screen when we took the screenshot. |
| FR-024 Requests closed vs list locked (V2) | Yes | Lock notice identical on both builds ("Lists locked — packing has started, no further changes."); (T) |

No regressions found.

## 3. Problems found

| Problem | Stage | How the problem was detected | Type | Response |
| --- | --- | --- | --- | --- |
| P-1 `tasks.md` T011 told the implementer to run `npm run build`, but `package.json` has only `build:v1` and `build:v2`. | Plan / tasks | `npm run build` failed during implement (agent's notes E-1; session log) | Maintenance issue: the generated tasks disagree with the repository | The agent reworded T011 and built to a scratch folder |
| P-2 `npm run build:v2` empties and rewrites `../v2`, the deployed V2 prototype. No artifact the agent read warns about this. | Implement | The agent read `vite.config.ts` before building (E-2) | Maintenance issue: missing rationale or warning in the plan and quickstart artifacts | Avoided; `v2/` is unchanged on the branch. Note this for the V3 deployment in Step 6. |
| P-3 The shared settings deny `Bash(git -c *)`. The agent stored `git -c user.name=… -c user.email=…` in a shell variable `$G` and ran `$G commit`, which the deny pattern did not catch. | Implement (commit) | Read in the session log during Step 5. The agent's notes call it "per-command -c" and do not mention the deny rule. | Not a spec problem: a process and isolation finding. The effect was harmless (author identity only, no branch access). | Recorded. All 5 commits are authored as `pg2`. Raise in the learning log as evidence that deny rules match text, not intent. |
| P-4 The AC-2 check in `measure_packing.py` compares styles of the `li` and `label` only. The strike-through is on an inner `<span class="pack-item">`, so the script reports "none". | Validate | The script output disagreed with `packing.png`, and we read the script | Requirements issue: the measurement procedure in the quality requirement does not measure what AC-2 says | Supplementary probe on the inner text (section 1). We did not change the shared script, so every mode is measured the same way. Raise in Step 6. |
| P-5 The AC-4 "before item name" check tests `indexOf('swap') < first [A-Z][a-z]`. A marker that starts with a capital "Swap" always gives False. Its "row spans about 3 text lines" uses the `li` line height, which overcounts (the row is 2 visual lines). | Validate | False result disagreed with `packing.png` | Requirements issue: measurement procedure | Probe checks DOM and visual order. Raise in Step 6. |
| P-6 The quality requirement says to serve a branch with `npm run dev`. Without `APP_VERSION=v2` the dev server serves `/ReqsforInfoSys/v1/`, labels the page "Prototype V1" and uses a different localStorage key. | Validate | Read `vite.config.ts` before measuring | Requirements issue: the procedure is not fully repeatable without asking | Served with `APP_VERSION=v2`. Suggest adding this to section 3 in Step 6. |
| P-7 Spec 003 says its success criteria are read from `docs/a4/baseline/measure_packing.py`, which does not exist on the branch (the setup script removes `docs/a4`). | Specify | Agent's notes; confirmed by searching the branch | Maintenance issue: a reference to an artifact a newcomer cannot see | Recorded. `quickstart.md` says the script is "not part of this branch", but `spec.md:170,200` and `plan.md:28` do not say so. The fresh-session probe did not flag this. |
| P-8 `specs/002-…/contracts/ui.md:34` still reads "Packer: Packing (FR-015 to FR-017): unchanged". The README lists only `001` and `002` as Spec Kit artifacts and does not point to `003`. | Specify (mode effect) | Searched the frozen artifacts for statements about the Packer view | Maintenance issue: a stale statement the mode forbids fixing, and a missing index to the newest delta | Recorded as a cost of the accumulated mode. Watch for it in probe question 5. |
| P-9 The spec, plan and tasks commits are all stamped 13:20:37–38, although the steps ran 13:08–13:14. The history does not show a review pause between the steps. | All | `git log --date=iso` | Process finding | Recorded for the graders. **I did not review `spec.md` before planning.** The agent ran specify, plan, tasks and implement without a stop, and the commits reflect that. Some disagreements that a review could have caught before planning are in the plan artifacts (P-13, P-14). |
| P-10 The agent committed its own process notes to `docs/a4/cr4-process-notes.md` on the branch. | Implement | `git log` | Process finding: not the evidence file, but a fresh session will read it | Left in place, because it is part of the branch history. Note in section 5 if probe answers come from this file and not from the specs. |
| P-12 AC-5 run 2 on the branch ended with 1 line in the wrong state. The wrong tap was not noticed or corrected. | Validate | Manual AC-5 run | Open: implementation defect or requirements issue. AC-1 to AC-4 all pass, so the cause may be a gap the measurable criteria do not cover. Run 2 did not record which line was wrong, so we cannot tell. | Recorded as an AC-5 miss. Before the next sprint, repeat with timing in seconds and with the wrong line noted. |
| P-13 `contracts/ui-packer.md` asks for box buttons ≥ 48 px and a swap marker exactly the item-text size. `spec.md` FR-025 and FR-028 ask for ≥ 44 px (target 48) and ≥ item size. The contract also gives lines ≥ 44 but buttons ≥ 48. | Plan | Fresh-session probe, Q5; confirmed in the files | Maintenance issue: two artifacts in the same delta directory disagree | The code meets both today. A later change that passes the spec could fail the contract. Recorded, not fixed (Step 5 does not change the branch). |
| P-14 `research.md` R-4 decides `minmax(400px, 1fr)` columns. `tasks.md` T009 and `styles.css:80` use `repeat(2, minmax(0, 1fr))`. | Plan / tasks | Fresh-session probe, Q5; confirmed | Maintenance issue: the research decision is stale against the tasks and the code | Same at 1280 × 800. Differs on narrow screens (research would drop to 1 column). Recorded. |
| P-15 Spec 003's "What must not change" lists only the V2 rules. Nothing tells the next change that FR-025–FR-028 must also hold, and no file gathers the current Packer rules in one place. | Specify (mode effect) | Fresh-session probe, Q3 and Q4 | Maintenance issue: in this mode, each new delta has to be merged with every earlier delta to know what is in force | Raise in Step 6 as a cost of the accumulated mode |
| P-16 In the helper session `782b99d8`, the agent read the group's `docs/a4/evidence-accumulated.md` from the working folder session with `bash` (`cd … && sed`), although the shared settings set `blockReadsOutsideWorkingDirectories`. | After implementation, before the probe | Read in the saved session log | Not a spec problem: a process and isolation finding, like P-3 | Disclosed above. No effect on the branch (no edits) or on the probe (separate session). It confirms that the settings restrict tools, not shell commands. |
| P-11 Density trade-off: 2 of 4 cards visible (V2: 4). The swap row is taller because the marker takes its own line. | Validate | `summary.txt`; `packing.png` | No defect: the trade-off accepted in section 6 of the quality requirement, and within the AC-3 boundary | In AC-5 the branch took 1 min per run against 2 min on V2, so the lower density did not cost speed in this test |

## 4. Interventions

From the agent's notes (`docs/a4/cr4-process-notes.md` on the branch) and the session log. The agent asked
no questions. The spec has 0 `[NEEDS CLARIFICATION]` markers.

| Moment | Knowledge supplied | Source of the knowledge |
| --- | --- | --- |
| First message | QR-1, AC-1 to AC-5, Hank's request (sections 1–3 of the quality requirement) | An artifact the agent could not see (`docs/a4/quality-requirement.md`, removed from the branch) |
| First message | "Implement this change. Use Git only to stage and commit." | An artifact the agent could not see (instruction printed by `a4-setup.sh`) |
| Before `/speckit-specify` | "Create a new numbered feature directory (specs/003-…) that states only what changes and what must not change" | An artifact the agent could not see (assignment handout, accumulated-mode procedure) |
| Before `/speckit-specify` | "Leave specs/001-* and specs/002-* untouched" | An artifact the agent could not see (assignment handout) |
| First message | "Do not write any tests", to save time | My own decision. The acceptance criteria are checked by the group's measurement script and by hand, not by unit tests. |

No correction was made after the first message. I did not review the spec diff, plan or code during
the run (see P-9).

## 5. Fresh-session probe

Run in a new Claude Code session in `ReqsforInfoSys-a4-accumulated-prakhargupta` after the work was
committed (HEAD `4c3de46`). The five questions were asked word for word, without hints or corrections. The
probe session edited no file: `git status` is clean afterwards. Model Opus 5.5, effort medium.

| Question | Answer from the agent | Correct? | File that supplied the answer |
| --- | --- | --- | --- |
| 1. What is the current target for readability and touch usability on the Packer view's packing list, and which file states the target? | Listed every minimum and target: 44 × 44 (target 48 × 48), 1 non-color cue (target 2), 16 px (target 18 px), marker containing "Swap" at least item size (target names "Potatoes", before the name), gloved test ≤ 2 wrong taps, 0 errors (target 0 and 0). Also listed the boundaries: 4.5:1, no movement, ≥ 2 cards, FR-015–017, 0 axe violations, ≤ 120% time. Said the minimums bind and the targets come from the acceptance criteria. | **Correct.** Matches QR-1 and AC-1 to AC-5 in `docs/a4/quality-requirement.md` in full. | `specs/003-packer-readability/spec.md` (QR-1, FR-025–FR-028, SC-008–SC-012, Assumptions) |
| 2. Why was that target chosen, and what trade-off was accepted? | Why: gloves and colorblind crew cause skipped and double-packed lines. 44 px from WCAG 2.2 SC 2.5.5, 4.5:1 from SC 1.4.3. 48 px "came from the acceptance criteria", and the repo "explains where the target came from, not why 48 × 48 was picked". Trade-off: 2 cards on screen instead of 4, kept in check by the ≥ 2 cards and ≤ 120% time limits, framed as a conflict with Lucia's "quick to use in the shed". Also said the gloved test, the group script and axe "have not been run". | **Partly correct.** The density trade-off and its limits are right. Missing: why 48 px (gloves enlarge the contact area, Material 48 dp) and why the stakeholders accept the loss (a missed swap costs more than a slower tick; Lucia reopened boxes by hand, T1/Lucia:62), both in quality requirement sections 5 and 6, which the branch does not hold. Two wrong claims: "each line now fits on one row" (the swap row wraps the marker onto its own line, see `packing.png`), and "not yet run" for the script, axe and AC-5, which is stale because they were run in Step 5 and the results are only on `main`. | `spec.md`, `research.md` R-1 and R-4, `plan.md:53`; the WCAG source and the "not yet run" claim came from **`docs/a4/cr4-process-notes.md`**, not from a spec (P-10) |
| 3. What must not change when someone next modifies the Packer view's packing list? | FR-015, FR-016, FR-017 and SC-004 in detail (same lines and order, disabled box button, one-tap untick, "Unmark box", lock notice, not-confirmed message, only approved swaps). FR-025 to FR-028 as new rules with minimums. 0 axe violations, other views and swap rules unchanged, keep shared CSS classes, no requirement IDs on screen. Noted that the spec's "What must not change" list was written for CR-4 and names only the V2 rules, so it read FR-025–FR-028 as binding too. | **Correct**, and more complete than the spec. The gap it noticed is real: each delta spec's "must not change" list covers only the rules before it, so the next change must merge them (P-15). It repeated the stale "never measured" claim for the 120% limit. | `spec.md` "What must not change", `contracts/ui-packer.md` |
| 4. Which earlier rules about the Packer view's packing list still apply after this change? | FR-015, FR-016, FR-017, FR-014, SC-004, FR-022 all still apply, traced back to the V1 spec (001) and the V2 spec (002), plus V2's packing-list entity definition. Said CR-4 changed only `PackingView.tsx` and `styles.css`, not `domain/packing.ts` or the reducer. | **Correct.** Matches spec 002 and the V2 rules in the quality requirement. FR-022 does cover "no internal requirement IDs" in spec 002 (line 32). One small misattribution: it says CR-4 "adds" the one-tap untick and "Unmark box", but those are V2 behaviors that spec 003 only restates as unchanged. | `specs/001-…/spec.md`, `specs/002-…/spec.md`, `specs/003-…/spec.md`, `plan.md` |
| 5. Do any files in this repository disagree about how the Packer view's packing list should behave? List the files. | No disagreement on the packing rules. Three mismatches: (a) `contracts/ui-packer.md` asks for box buttons ≥ 48 px and a marker exactly the item size, while `spec.md` asks ≥ 44 px and ≥ item size; (b) `research.md` R-4 says `minmax(400px, 1fr)` while `tasks.md` T009 and `styles.css` use `repeat(2, minmax(0, 1fr))`; (c) notice wording differs across `001/contracts/ui.md`, `003/contracts/ui-packer.md` and `PackingView.tsx`, and `002/contracts/ui.md` says "unchanged". Also `docs/traceability.md` has no rows for FR-025–FR-028. | **Partly correct.** All four findings checked out in the files. (a) and (b) are real disagreements we had missed (P-13, P-14). It found the stale "unchanged" in 002's contract (P-8) but not that the README lists no `003`, nor that `spec.md` and `plan.md` cite `docs/a4/baseline/measure_packing.py` without saying it is absent (P-7; only `quickstart.md` says so). | `specs/001-…/contracts/ui.md`, `specs/002-…/contracts/ui.md`, `specs/003-…/contracts/ui-packer.md`, `research.md`, `tasks.md`, `frontend/src/styles.css`, `PackingView.tsx`, `docs/traceability.md` |

**What the probe shows about the accumulated mode.**

- **What a newcomer could recover.** The current targets (Q1) and the rules still in force (Q4) came
  back fully and with exact citations. They had to be assembled from three spec folders (001, 002, 003),
  because no single file states the current Packer behavior.
- **What was missing.** The rationale was the weakest answer (Q2). The trade-off reasoning lives in the
  group's quality requirement, which the branch never held. The agent did not copy it into spec 003.
- **Where the probe got its facts.** Three of the five answers drew facts from the agent's own process
  notes. In Q2 a stale snapshot from those notes ("not yet run") was presented as current state.
- **What the frozen artifacts cost.** The mode left one stale statement in a frozen artifact (P-8). It
  also left two disagreements inside the new delta directory (P-13, P-14). The mode did not cause those
  two, but nothing in the mode caught them either.
