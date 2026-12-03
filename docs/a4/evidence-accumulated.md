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

**Which version of the criteria.** On 2026-12-03 at 12:58 a teammate committed a revised quality
requirement and measurement script to `main` (`559bb92`, "fix CR-4 measurement script and clarify
acceptance criteria"). My local `main` did not have it when I started Step 4. The first message to my
agent therefore held the **earlier** sections 1–3 (`435d39e`). Problem P-18 covers how they differ. This
section reports the branch against the **revised** criteria now on `main`, because those are what every
member is compared on. The earlier-script results are kept in
[`evidence-accumulated/old-script/`](evidence-accumulated/old-script/).

**How we measured.** The branch was served as the revised procedure says:
`cd frontend && APP_VERSION=v2 npx vite --port 5173`, at `http://127.0.0.1:5173/ReqsforInfoSys/v2/`. The
revised script was run without changes:
`python docs/a4/baseline/measure_packing.py http://127.0.0.1:5173/ReqsforInfoSys/v2/ docs/a4/evidence-accumulated`
(installed Chrome through `CHROME`, 1280 × 800, touch). The raw output is
[`summary.txt`](evidence-accumulated/summary.txt), [`measurements.json`](evidence-accumulated/measurements.json),
[`packing.png`](evidence-accumulated/packing.png) and [`packing-gray.png`](evidence-accumulated/packing-gray.png).
The V2 baseline is the revised `baseline/v2/summary.txt` from `559bb92`.

Two additional checks were made, and the table always names which result comes from them:

- **AC-1 with scrolling** ([`ac1-scrolled.json`](evidence-accumulated/ac1-scrolled.json)). The revised
  script's own `probe_target`, with the same flow, but each card is scrolled into view before its lines are
  probed (P-17).
- **Boundary and regression probe** ([`probe/probe.py`](evidence-accumulated/probe/probe.py),
  [`probe/probe.json`](evidence-accumulated/probe/probe.json)). Run with the earlier flow: contrast, line
  movement, one-tap untick, the FR-016 button rule, and screen comparison with V2.

## 1. Acceptance criteria

Run each check yourself. Do not accept the agent's report of a result as evidence.

| Criterion | Baseline on V2 | Result on this branch | Target met? | Evidence |
| --- | --- | --- | --- | --- |
| AC-1 Tap targets | Clickable area of a line 97.9 × 19.2 px (checkbox 13 × 13). Box buttons 27.7 px high. | **Script as specified:** Raj's swap line 435.9 × 64.7. **All 7 of Sam's lines 0.0 × 0.0.** Box buttons 435 × 48. Tick control 24 × 24. The zeros are a script defect, not a missing target. Sam's card lies below the 800 px fold on the branch, and the script clicks there without scrolling (P-17). **With scrolling:** Sam's 7 lines are 435.9 × 48.3 each. Across all 28 lines the smallest is 435.9 × 47.8 (Mei's last line). **Boundary:** one tap unticks a ticked line; the FR-016 button rule holds; axe 0 WCAG 2.2 A/AA violations, `target-size` passed. | **Minimum met (44 × 44). Target met for the lines the criterion names** (Sam's lines 48.3, swap line 64.7, buttons 48). Over all 28 lines the smallest height is 47.8, which is 0.2 px under 48 and inside the 0.5 px resolution of the script's search. The script's own summary cannot show either result. | `summary.txt` AC-1 block; `ac1-scrolled.json`; `probe/probe.json` |
| AC-2 Ticked cue without color | 0 of 3 ticked lines show a cue | 3 of 3 of Raj's ticked lines show 3 cues each: an added element, `span.textDecorationLine` (strike-through) and different text ("✓ Packed"). **Boundary:** text contrast 15.76:1 on ticked text, unticked text and the "Packed" label; no line moves when ticked (probe). Ticked lines stand out in `packing-gray.png`. | **Yes, target** (at least 2 cues on each line) | `summary.txt` AC-2 block; `packing-gray.png`; `probe/probe.json` `AC2_*` |
| AC-3 Item text size | 14.4 px on all 28 lines | 18 px on all 28 lines. **Boundary:** 2 of 4 member cards fully visible (V2: 4 of 4). Lines identical to V2 (probe). | **Yes, target (18 px).** The card boundary is met exactly at its minimum of 2. | `summary.txt` first lines and AC-3 block; `probe/probe.json` |
| AC-4 Swap marker | "swap for Potatoes", 11.52 px (item 14.4 px), names the replaced item, after the item name | Marker "Swap for Potatoes:", 18 px (item 18 px, at least item size: True). Names the replaced item: True. Before the item name: True. Only one marker on the page (probe). | **Yes, target** | `summary.txt` AC-4 block; `packing.png` |
| AC-5 Gloved packer, 4 boxes | Measured in Step 5 (not before Step 4). Runs 1 and 3: 3 and 2 wrong taps, 3 and 2 errors left, 2 min each. Both fail the minimum. | Runs 2 and 4: 1 and 0 wrong taps, **1** and 0 errors left, 1 min each. **Time boundary:** branch 1 min against V2 2 min (limit 120%), so it holds. | **No.** Run 2 fails the minimum (0 errors left in every run). The test also departs from the revised procedure: 2 runs per build, not 3, and the glove type and device were not recorded (P-19). | Manual runs, see below |
| Boundary: accessibility | axe 0 violations | axe 0 violations | Holds | `summary.txt` |

**AC-5 runs.** Same packer, same device, gloves on, runs alternated V2 → branch → V2 → branch to spread
the learning effect. Setup before each run: Reset demo, publish, Raj requests Potatoes → Sweet potatoes,
approve, confirm, Packer view with no ticks. These runs followed the earlier AC-5 text (two runs per build).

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
| P-4 The AC-2 check in `measure_packing.py` compares styles of the `li` and `label` only. The strike-through is on an inner `<span class="pack-item">`, so the script reports "none". | Validate | The script output disagreed with `packing.png`, and we read the script | Requirements issue: the measurement procedure in the quality requirement does not measure what AC-2 says | Found with the earlier script (`old-script/summary.txt`). **Resolved in the revised script** (`559bb92`), which compares every element in the row. It now reports 3 cues on each ticked line. |
| P-5 The AC-4 "before item name" check tests `indexOf('swap') < first [A-Z][a-z]`. A marker that starts with a capital "Swap" always gives False. Its "row spans about 3 text lines" uses the `li` line height, which overcounts (the row is 2 visual lines). | Validate | False result disagreed with `packing.png` | Requirements issue: measurement procedure | Found with the earlier script. **Resolved in the revised script**, which reports "marker before item name: True". |
| P-6 The quality requirement says to serve a branch with `npm run dev`. Without `APP_VERSION=v2` the dev server serves `/ReqsforInfoSys/v1/`, labels the page "Prototype V1" and uses a different localStorage key. | Validate | Read `vite.config.ts` before measuring | Requirements issue: the procedure is not fully repeatable without asking | Served with `APP_VERSION=v2`. **Resolved in the revised quality requirement**, which now gives `APP_VERSION=v2 npm run dev`. |
| P-7 Spec 003 says its success criteria are read from `docs/a4/baseline/measure_packing.py`, which does not exist on the branch (the setup script removes `docs/a4`). | Specify | Agent's notes; confirmed by searching the branch | Maintenance issue: a reference to an artifact a newcomer cannot see | Recorded. `quickstart.md` says the script is "not part of this branch", but `spec.md:170,200` and `plan.md:28` do not say so. The fresh-session probe did not flag this. |
| P-8 `specs/002-…/contracts/ui.md:34` still reads "Packer: Packing (FR-015 to FR-017): unchanged". The README lists only `001` and `002` as Spec Kit artifacts and does not point to `003`. | Specify (mode effect) | Searched the frozen artifacts for statements about the Packer view | Maintenance issue: a stale statement the mode forbids fixing, and a missing index to the newest delta | Recorded as a cost of the accumulated mode. Watch for it in probe question 5. |
| P-9 The spec, plan and tasks commits are all stamped 13:20:37–38, although the steps ran 13:08–13:14. The history does not show a review pause between the steps. | All | `git log --date=iso` | Process finding | Recorded for the graders. **I did not review `spec.md` before planning.** The agent ran specify, plan, tasks and implement without a stop, and the commits reflect that. Some disagreements that a review could have caught before planning are in the plan artifacts (P-13, P-14). |
| P-10 The agent committed its own process notes to `docs/a4/cr4-process-notes.md` on the branch. | Implement | `git log` | Process finding: not the evidence file, but a fresh session will read it | Left in place, because it is part of the branch history. Note in section 5 if probe answers come from this file and not from the specs. |
| P-11 Density trade-off: 2 of 4 cards visible (V2: 4). The swap row is taller because the marker takes its own line. | Validate | `summary.txt`; `packing.png` | No defect: the trade-off accepted in section 6 of the quality requirement, and within the AC-3 boundary | In AC-5 the branch took 1 min per run against 2 min on V2, so the lower density did not cost speed in this test |
| P-12 AC-5 run 2 on the branch ended with 1 line in the wrong state. The wrong tap was not noticed or corrected. | Validate | Manual AC-5 run | Open: implementation defect or requirements issue. AC-1 to AC-4 all pass, so the cause may be a gap the measurable criteria do not cover. Run 2 did not record which line was wrong, so we cannot tell. | Recorded as an AC-5 miss. Before the next sprint, repeat with timing in seconds and with the wrong line noted. |
| P-13 `contracts/ui-packer.md` asks for box buttons ≥ 48 px and a swap marker exactly the item-text size. `spec.md` FR-025 and FR-028 ask for ≥ 44 px (target 48) and ≥ item size. The contract also gives lines ≥ 44 but buttons ≥ 48. | Plan | Fresh-session probe, Q5; confirmed in the files | Maintenance issue: two artifacts in the same delta directory disagree | The code meets both today. A later change that passes the spec could fail the contract. Recorded, not fixed (Step 5 does not change the branch). |
| P-14 `research.md` R-4 decides `minmax(400px, 1fr)` columns. `tasks.md` T009 and `styles.css:80` use `repeat(2, minmax(0, 1fr))`. | Plan / tasks | Fresh-session probe, Q5; confirmed | Maintenance issue: the research decision is stale against the tasks and the code | Same at 1280 × 800. Differs on narrow screens (research would drop to 1 column). Recorded. |
| P-15 Spec 003's "What must not change" lists only the V2 rules. Nothing tells the next change that FR-025–FR-028 must also hold, and no file gathers the current Packer rules in one place. | Specify (mode effect) | Fresh-session probe, Q3 and Q4 | Maintenance issue: in this mode, each new delta has to be merged with every earlier delta to know what is in force | Raise in Step 6 as a cost of the accumulated mode |
| P-16 In the helper session `782b99d8`, the agent read the group's `docs/a4/evidence-accumulated.md` from the working folder session with `bash` (`cd … && sed`), although the shared settings set `blockReadsOutsideWorkingDirectories`. | After implementation, before the probe | Read in the saved session log | Not a spec problem: a process and isolation finding, like P-3 | Disclosed above. No effect on the branch (no edits) or on the probe (separate session). It confirms that the settings restrict tools, not shell commands. |
| P-17 The revised script reports AC-1 as 0.0 × 0.0 for all 7 of Sam's lines. `probe_target` clicks at the centre of each tick control without scrolling. On the branch, Sam's card is below the 800 px fold, so the click lands off screen and toggles nothing. V2 never hit this because all 4 cards fit on screen. | Validate | 0 × 0 for every line, against 435.9 × 64.7 for Raj's visible swap line; then read `probe_target` | Requirements issue: the AC-1 procedure in the revised quality requirement cannot measure a layout that the AC-3 boundary allows (≥ 2 cards visible) | Re-measured with the script's own `probe_target` after `scrollIntoView` (`ac1-scrolled.json`): 435.9 × 48.3 on each of Sam's lines. Every mode whose layout pushes Sam below the fold will see the same 0 × 0. The fix (scroll the card into view before probing) belongs in the shared script in Step 6. |
| P-18 My agent received the **earlier** sections 1–3 (`435d39e`), not the revised ones (`559bb92`). The revision was on GitHub before my Step 4 session started, but my local `main` had not fetched it. Differences: QR-1 now says "swap" in any letter case; AC-1 measures the clicked area instead of the box of the checkbox and label; AC-2 counts cues in every element of a row; AC-3 measures the item name; AC-5 asks for 3 runs per build and the glove type and device. | Specify (input) | `git fetch` before pushing `main` in Step 6 | Requirements issue: the members did not all start from the same acceptance criteria, as the comparison rules require | Recorded. The branch is reported against the revised criteria (section 1). The spec it built from (spec 003) quotes the earlier wording, for example "Swap" with a capital S. None of the differences change what the branch had to build. The comparison in Step 6 should note which version each member used. |
| P-19 AC-5 was run twice per build, not three times, and without recording the glove type and device model. The revised AC-5 asks for both. | Validate | Comparing the runs with the revised AC-5 | Process finding (follows from P-18) | Reported as run. The result (a miss) stands either way: one run with an error left fails the minimum however many runs follow. |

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
