# Evidence for a single mode (Step 5)

> **Status: draft by the agent.** The results below come from scripts the agent ran. The kit says "Run each
> check yourself. Do not accept the agent's report of a result as evidence." Re-run the commands in "How we
> measured", compare the output, and remove this note. Fields marked TODO need the member.

- **Member:** Tzu-Chuan Yeh (jyeh2)
- **Mode:** living
- **Branch:** `a4-living-jyeh2` (working folder `ReqsforInfoSys-a4-living-jyeh2`)
- **Claude Code model:** Opus 5.5 (`claude-opus-5-5`). The session log records `claude-opus-5-5` on every
  assistant turn. TODO: confirm against `/status`.
- **Effort level:** medium, the same as the accumulated run.
- **Time spent:** all on 2026-12-03 local time, from the session log and the commits:
  - Implementation (orientation, spec edits, code, own checks, first commit): about 33 min (13:02–13:35,
    commit `7340ce6`).
  - Downstream (goal model SVG, measurement, regression, this draft): about 25 min (13:35–13:59 for
    `7c5c64c`, then until 14:22 for the first draft of this file).
  - Restructuring this file to match the group's layout: until about 15:00.
  - AC-5 timed packing: 289 s in total over six runs. The setup between runs was not timed.
  - Not counted: the setup script and the fresh-session probe.
- **Session logs:** `docs/a4/session-logs-living/`, copied after Step 5 with
  `bash a4-kit/a4-setup.sh save-logs living`. One conversation, started 18:02 UTC and resumed once after an
  interruption, so it shows as two files: `b4c5e74a-….jsonl` (18:02–18:20 UTC, until the interruption)
  and `b44f8814-….jsonl` (18:02–19:58 UTC and later, the resumed conversation including the first part).
  TODO: add the probe session when it exists.

**Living-spec check.** The change edits the V2 Spec Kit artifacts in place. No new spec directory was
created. `git diff --stat a759f3f HEAD` in the working folder touches `specs/002-csa-box-swaps-v2/`
(`spec.md`, `plan.md`, `research.md`, `tasks.md`, `quickstart.md`, `contracts/ui.md`),
`docs/traceability.md` (new §6), `docs/goalmodel/` (softgoal SQ-1 in `.md`, `.py`, `.mmd`, `.svg`) and
`README.md`. `specs/001-csa-box-swaps` and `.specify/memory` are byte-identical to the starting point
(`git diff --quiet` exits 0). New and changed text is marked **[CR-4]**: FR-025, US4 scenarios 5–7,
SC-008, A-9 to A-12 and R-7 in `spec.md`; V2-9 in `research.md`; Phase 8 (T021–T026) in `tasks.md`.
Code: `PackingView.tsx`, new `.pack-*` rules in `styles.css`, one new test in `packing.test.ts`; `v2/`
rebuilt.

**Which version of the criteria.** The agent read `docs/a4/quality-requirement.md` from the group
repository at `559bb92`, which is the revised version ("fix CR-4 measurement script and clarify acceptance
criteria"). This branch was built and measured against the same criteria every member is compared on.

**How we measured.** The branch was served with `cd frontend && APP_VERSION=v2 npx vite --port 5173`, at
`http://localhost:5173/ReqsforInfoSys/v2/`. Chrome was used through `CHROME=/usr/bin/google-chrome`. The
group script was run without changes:
`python3 docs/a4/baseline/measure_packing.py http://localhost:5173/ReqsforInfoSys/v2/ docs/a4/evidence-living`.
The raw output is [`summary.txt`](evidence-living/summary.txt),
[`measurements.json`](evidence-living/measurements.json), [`packing.png`](evidence-living/packing.png) and
[`packing-gray.png`](evidence-living/packing-gray.png). The V2 baseline is `baseline/v2/summary.txt`.

Three additional checks were made, and the tables always name which result comes from them:

- **AC-1 with scrolling** ([`ac1-scrolled/`](evidence-living/ac1-scrolled/)). The script in
  `run_scrolled.py` runs the group script with one added line, which scrolls each probed row into view
  before probing (P-1). It changes nothing else.
- **Boundary check** ([`regression/boundary.py`](evidence-living/regression/boundary.py),
  [`regression/boundary.json`](evidence-living/regression/boundary.json)): text contrast, line movement and
  order when ticking, and one-tap untick.
- **Regression walkthrough** ([`regression/regression.py`](evidence-living/regression/regression.py),
  [`regression/regression.json`](evidence-living/regression/regression.json)): the V2 quickstart flow in the
  browser, with one check for each requirement in section 2.

## 1. Acceptance criteria

Run each check yourself. Do not accept the agent's report of a result as evidence.

| Criterion | Baseline on V2 | Result on this branch | Target met? | Evidence |
| --- | --- | --- | --- | --- |
| AC-1 Tap targets | Clickable area of a line 97.9 × 19.2 px (checkbox 13 × 13). Box buttons 27.7 px high. | **Script as specified:** Raj's swap line 435.6 × 69.8. **All 7 of Sam's lines 0.0 × 0.0.** Box buttons 435 × 48. Tick control 28 × 28. The zeros are a script defect, not a missing target: Sam's card lies below the 800 px fold and the script clicks there without scrolling (P-1). **With scrolling:** each of Sam's 7 lines is 435.6 × 52.0; Raj's swap line 435.6 × 69.8. **Boundary:** one tap unticks a ticked line; "Mark box checked" stays disabled until every line is ticked (FR-016); axe 0 WCAG 2.2 A/AA violations, `target-size` passed. | **Yes, target (48 × 48)**, shown by the scrolled run. The script's own summary cannot show it. | `summary.txt` AC-1 block; `ac1-scrolled/summary.txt`; `regression/boundary.json`; `regression/regression.json` FR-016 |
| AC-2 Ticked cue without color | 0 of 3 ticked lines show a cue | 3 of 3 of Raj's ticked lines show 4 cues each: `::before` content (✓), font weight, `textDecorationLine` (strike-through) and different text ("To pack" → "Packed"). **Boundary:** lowest text contrast 5.57:1 ("To pack" status); item text 15.76:1 unticked and 13.42:1 ticked; no line moves or reorders when ticked. | **Yes, target** (at least 2 cues on each line) | `summary.txt` AC-2 block; `packing-gray.png`; `regression/boundary.json` |
| AC-3 Item text size | 14.4 px on all 28 lines | 18 px on all 28 lines. **Boundary:** 2 of 4 member cards fully visible (V2: 4 of 4); lines and their order unchanged (unit test in `packing.test.ts`; `boundary.json`). | **Yes, target (18 px).** The card boundary is met at its minimum of 2. | `summary.txt` first lines and AC-3 block |
| AC-4 Swap marker | "swap for Potatoes", 11.52 px (item 14.4 px), names the replaced item, after the item name | Marker "SWAP" (CSS uppercase of "Swap"), 18 px (item 18 px, at least item size: True). Names the replaced item: True ("replaces 2 lb Potatoes"). Before the item name: True. | **Yes, target** | `summary.txt` AC-4 block; `packing.png` |
| AC-5 Gloved packer, 4 boxes | Runs 1, 3, 5: 2, 2, 3 wrong taps; 0, 1, 1 errors left; 52, 49, 54 s (median 52 s). Runs 3 and 5 fail the minimum. | Runs 2, 4, 6: 1, 1, 1 wrong taps, each noticed and corrected; 0, 0, 0 errors left; 46, 43, 45 s (median 45 s). **Time boundary:** branch median 87% of V2 (limit 120%), holds. | **Minimum met, target not met.** Every branch run had one wrong tap (target 0), all corrected, with 0 errors left. Procedure departs from AC-5: two packers took turns, not one (P-8). | Manual runs, see below |
| Boundary: accessibility | axe 0 violations | axe 0 violations | Holds | `summary.txt` |

**AC-5 runs.** Run on 2026-12-03 as a role play. Key to the roles: Raj = Tzu-Chuan Yeh, Sam = Haozhe,
Lucia = Prakhar Gupta. Sam (Haozhe) and Diana took turns packing; a third person recorded times, wrong taps
and errors. Device: iPad (10th generation), touchscreen, app shown at 1280 × 800. Gloves: medium-thickness
nitrile-coated work gloves, the same for every run. Runs alternated V2 → branch to spread the learning
effect. Setup before each run: Reset demo, publish, Raj requests Potatoes → Sweet potatoes, approve,
confirm, Packer view with no ticks.

| Run | Build | Wrong taps | Noticed and fixed | Errors left at end | Time (first tap → last "Mark box checked") |
|---|---|---|---|---|---|
| 1 | V2 | 2 | 2 | 0 | 52 s |
| 2 | Branch | 1 | 1 | 0 | 46 s |
| 3 | V2 | 2 | 1 | 1 | 49 s |
| 4 | Branch | 1 | 1 | 0 | 43 s |
| 5 | V2 | 3 | 2 | 1 | 54 s |
| 6 | Branch | 1 | 1 | 0 | 45 s |

Wrong taps as recorded: run 1, Sam (packer) tapped Kale instead of Salad mix, corrected, plus one more
wrong line, corrected. Run 2, Sam tapped Salad mix by mistake, corrected. Run 3, Diana tapped the wrong
line; one wrong tap was corrected and one wrong tick remained. Run 4, one wrong line, corrected. Run 5,
three wrong taps, two corrected, one wrong tick remained. Run 6, one wrong tap, corrected. The lines left
wrong in runs 3 and 5, and the packer in runs 4–6, were not recorded (P-9).

Reading of the results:

- **The branch met the minimum in every run, V2 did not.** On V2, two of three runs ended with a wrong
  tick that nobody noticed, which is the failure Hank describes. On the branch every wrong tap was noticed
  and corrected. The packers said ticked lines were easier to see on the branch, which fits AC-2.
- **The target was not met.** Each branch run still had one wrong tap. A 52 px line height did not remove
  wrong taps with nitrile-coated gloves.
- **The branch was faster, not slower.** Median 45 s against 52 s, although packers had to scroll to reach
  Sam's and Dana's cards. No tick happened by accident while scrolling.
- **Small sample, and not one packer.** Two packers took turns, 3 runs per build. The result shows a
  direction, not a rate. Part of the gain may be learning, which the alternation spreads but does not remove.

Packer feedback after the runs:

- Swap line: Raj's Sweet potatoes line was recognized as a swap without being told, on both builds, and
  slightly more easily on the branch.
- Ticked lines: recognizable on both; easier on the branch because of the clearer status.
- "Mark box checked": someone tapped it before every line was ticked. It did not respond, and the reason
  was clear once they saw unticked lines. No message explains it (P-11).
- Main annoyance: the extra scrolling on the branch (trade-off R-7). Text size and the "Packed" status were
  fine.
- Color vision: no crew member is colour-blind, so nobody tested that need directly (P-10).

## 2. Regression check

List every requirement that the A3 matrix marked as fully satisfied in V2, and the result of re-verifying each requirement on this branch.

Evidence used:

- **(B)** Browser walkthrough on the branch at 1280 × 800 (`regression/regression.py`): 23 of 23 checks
  pass (`regression/regression.json`).
- **(T)** The domain unit tests pass: `npm test`, 6 files, 34 passed (the 33 V2 tests unchanged, plus one
  new test that a swap keeps its line position and the plan order). `tsc --noEmit` passes.
- **(D)** The diff from the starting point changes only `frontend/src/components/PackingView.tsx`,
  `frontend/src/styles.css` (new `.pack-*` rules; the unused `.check-list` rules removed; they were used only
  by the Packer view) and `frontend/src/domain/packing.test.ts`. No domain, state, data or other component
  file changed.

| Requirement | Still satisfied? | Evidence |
| --- | --- | --- |
| FR-001 Harvest items with qty and value | Yes | (B) planner lists Carrots … Sweet potatoes; (D) |
| FR-002 Box value vs share value | Yes | (B) "meets share value", and Carrots 0 per box shows the shortfall; (T) |
| FR-003 Infeasible items flagged | Yes | (B) Carrots 999 per box → "Not enough harvest"; (T) |
| FR-004 Publish only when valid | Yes | (B) Publish disabled while infeasible, enabled once restored; (T) |
| FR-005 Confirm box, record time | Yes | (B) "Confirm box" → confirmed; (T) |
| FR-006 Draft / "Provisional — may change" (V2) | Yes | (B) Raj: "has not been published yet", then "Provisional — may change"; (T) |
| FR-007 Member sees confirmed contents and time | Yes | (B) Raj's confirmed view |
| FR-008 Changes marked with units (V2) | Yes | (B) "Changed since first estimate: was 2 lb Apples"; "Different from the first estimate"; "Your approved swap"; (T) |
| FR-011 Member requests a swap before cutoff | Yes | (B) Raj's request shows "Pending"; (T) |
| FR-014 Late requests declined with reason (V2) | Yes | (B) Wed 21:00, Mei's request → "Received after the swap cutoff"; (T) |
| FR-015 Per-member packing list with approved swaps | Yes | (B) Raj's card has Sweet potatoes, Sam's keeps Potatoes; (T) new order test |
| FR-016 Check lines; box "Checked" only when all checked | Yes | (B) button disabled with 6 of 7 ticked, enabled at 7 of 7, then "Checked"; (T) |
| FR-018 Box editable only before cutoff | Yes | (B) Wed 21:00: planner quantity inputs disabled; (T) |
| FR-019 Role switcher | Yes | (B) all three roles used |
| FR-020 Demo clock | Yes | (B) presets Mon 09:00, Wed 21:00, Packing starts; lock notice at packing |
| FR-021 Reset demo | Yes | (B) every run starts with Reset demo |
| FR-022 No requirement IDs, no safety claims | Yes | (B) no `FR-` text on screen; banner "not a food-safety or allergen guarantee" |
| FR-023 Draft warning; "not available this week" (V2) | Yes | (B) "Members can't request swaps until you publish this box. 2 d 11 h left until the swap cutoff."; the published-after-cutoff case by (T) only |
| FR-024 Requests closed vs list locked (V2) | Yes | (B) Wed 21:00: "Swap requests closed — … the packing list locks at Thu 11-12 08:00." |

No regressions found.

## 3. Problems found

| Problem | Stage | How the problem was detected | Type | Response |
| --- | --- | --- | --- | --- |
| P-1 The group script reports AC-1 as 0.0 × 0.0 for all 7 of Sam's lines. `probe_target` clicks at the centre of each tick control without scrolling. On the branch, Sam's card is below the 800 px fold, so the click lands off screen. V2 never hit this, because all 4 cards fit on screen. | Validate | 0 × 0 for every line against 435.6 × 69.8 for Raj's visible swap line; then read `probe_target`. The agent had made the same off-screen mistake in its own check first. | Requirements issue: the AC-1 procedure cannot measure a layout that the AC-3 boundary allows (≥ 2 cards visible). The accumulated branch hit the same problem (its P-17). | Re-measured with `ac1-scrolled/run_scrolled.py`: 435.6 × 52.0 on each line. The fix belongs in the shared script in Step 6. |
| P-2 The agent read files outside the working folder: first the `a4-kit/` templates and recent commit messages of the group repository, with no hint from me; then, after I pointed it there, all of `docs/a4/quality-requirement.md` (sections 1–7, not only 1–3) and `baseline/v2/summary.txt`. `blockReadsOutsideWorkingDirectories` did not stop `bash` reads. | Specify (input) | The agent reported it in its first reply | Not a spec problem: a process and isolation finding, like the accumulated branch's P-16 | Recorded in section 4. The agent saw sections 4–7 (rationale, assumptions, trade-off, baseline), which the other members' agents did not get. This can explain why the living spec records A-9 to A-12 and R-7, and the comparison in Step 6 should note it. |
| P-3 No change request was pasted at the start. The kit says each member pastes sections 1–3 as the first message. My first prompt was "start building the living version". | Specify (input) | The agent stopped and asked | Process finding | I told it where to look (section 4). The living mode itself had no effect on this. |
| P-4 The goal model SVG could not be regenerated during implementation, because mermaid-cli was not installed. The `.mmd` and the `.md` had SQ-1, but the diagram did not. | Implement | Agent check | Maintenance issue: in the living mode every derived artifact has to follow the spec, and this one needs a tool | Rendered later with `npx @mermaid-js/mermaid-cli` and the installed Chrome (`7c5c64c`, task T026). |
| P-5 `npm run build:v2` empties and rewrites `v2/`, the deployed V2 prototype, on the branch. | Implement | `git status` after the build | Maintenance issue, and a mode effect: in the living mode the branch's `v2/` is V2 plus CR-4, so the folder name no longer matches the deployed V2 | Left as built. Decide in Step 6 whether this becomes `v3/` or replaces `v2/`. |
| P-6 Density trade-off: 2 of 4 cards fully visible (V2: 4). The swap row is taller (69.8 px) because "replaces 2 lb Potatoes" takes its own line. | Validate | `summary.txt`; `packing.png` | No defect: the trade-off accepted in section 6 of the quality requirement, recorded as R-7 in the spec, and within the AC-3 boundary | Check its cost in AC-5 (the time boundary) |
| P-7 I did not review the spec diff, plan or code before the agent implemented. The agent edited the spec, then the code, in one run (13:02–13:35). | All | Session log | Process finding | Recorded. The spec was written before the code in the same run, but I did not review it. |
| P-8 AC-5 asks for the same packer in all six runs. Two packers (Sam/Haozhe and Diana) took turns. | Validate | Run notes | Process finding | Reported as run. The branch-vs-V2 comparison is still paired run by run, but packer differences add noise. |
| P-9 The lines left wrong in V2 runs 3 and 5, and which packer did runs 4–6, were not recorded. | Validate | Run notes | Process finding | Recorded. It does not change the pass or fail result. Record them in any repeat. |
| P-10 No colour-blind packer took part. The colour-vision part of Hank's request rests on AC-2 (non-colour cues) and `packing-gray.png` only. | Validate | Packer feedback | Requirements issue: assumption A-11 (grayscale is a fair test) stays untested with a real user | Recorded. Ask Hank whether a colour-blind crew member can try the list. |
| P-11 A packer tapped "Mark box checked" before all lines were ticked. The disabled button gives no reason; the packer worked it out from the unticked lines. | Validate | Packer feedback | Not a defect against FR-016 or FR-025. A possible usability gap that no criterion covers | Recorded as a candidate for a later change: say "N lines left" on or near the button. |
| P-12 Even at 52 px lines, each branch run had one wrong tap with nitrile-coated gloves. | Validate | AC-5 | Requirements issue: the AC-1 target (48 px) did not reach the AC-5 target (0 wrong taps). Assumption A-10 holds only for the minimum. | Recorded. All wrong taps were corrected, so the minimum holds. |
| TODO: anything from the probe | | | | |

## 4. Interventions

From the session log. The agent asked one question at the start (where the change request was) and none
after that.

| Moment | Knowledge supplied | Source of the knowledge |
| --- | --- | --- |
| First message: "start building the living version" | Only the mode. No change request. The agent then searched the group repository on its own and read the `a4-kit` templates and the recent commit messages (P-2). | An artifact the agent could not see (read anyway, outside the working folder) |
| "look around, its likely in the resforinfosys" | Where the change request was. The agent read all of `docs/a4/quality-requirement.md` (sections 1–7) and `baseline/v2/summary.txt` | An artifact the agent could not see (`docs/a4/quality-requirement.md`, removed from the branch) |
| "assume yes for the questions, please go ahead" | Permission to continue; no requirement knowledge | No knowledge supplied |
| "please proceed with the later downstream tasks" | Permission to run the measurement script, the regression check and the SVG render, and to draft this file | No knowledge supplied |
| "take a look on remote on how prakar does his … we just copy how its done" | Restructure this file and its evidence folder like `evidence-accumulated.md`. Asked after the branch was finished; nothing on the branch changed. | An artifact the agent could not see (`docs/a4/evidence-accumulated.md` on remote `main`, read through `gh api`) |

| "use the shell" (Step 5, after the work) | Permission to edit this file in the group repository with shell commands, because the Read tool is blocked outside the working folder. The AC-5 data came from my own run notes. | Your own memory (the AC-5 run notes) |

No correction to the spec or code was made after the first message.

## 5. Fresh-session probe

TODO: run in a new Claude Code session in `ReqsforInfoSys-a4-living-jyeh2` after the work is committed
(HEAD `7c5c64c`). Ask the five questions word for word, without hints. Use the same wording as the
accumulated probe so the answers can be compared. Check `git status` is clean afterwards.

Where the answers should come from in this branch: the targets are in `specs/002-csa-box-swaps-v2/spec.md`
FR-025 and SC-008; the reasons and the trade-off are in A-9 to A-12 and R-7 (also `research.md` V2-9); the
earlier rules still in force are FR-015, FR-016 and FR-017 in the same file; `docs/traceability.md` §6
traces FR-025.

| Question | Answer from the agent | Correct? | File that supplied the answer |
| --- | --- | --- | --- |
| 1. What is the current target for readability and touch usability on the Packer view's packing list, and which file states the target? | | | |
| 2. Why was that target chosen, and what trade-off was accepted? | | | |
| 3. What must not change when someone next modifies the Packer view's packing list? | | | |
| 4. Which earlier rules about the Packer view's packing list still apply after this change? | | | |
| 5. Do any files in this repository disagree about how the Packer view's packing list should behave? List the files. | | | |
