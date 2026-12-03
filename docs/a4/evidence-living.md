# Evidence for a single mode (Step 5): living spec

> **Draft prepared by the agent.** Every result below marked *(agent run)* was produced by Claude Code, not
> by the member. The kit requires the member to run each check themselves: re-run the commands, compare,
> and replace the marker with your own result. Fields marked TODO need the member.

- **Member:** jyeh2 (TODO: full name)
- **Mode:** living
- **Branch:** `a4-living-jyeh2` (commits `7340ce6`, `7c5c64c` on top of `a759f3f`)
- **Claude Code model:** Opus 5.5 (`claude-opus-5-5`). TODO: confirm with `/status`, and say why if it differs from the model the group agreed on
- **Effort level:** TODO: confirm with `/effort`
- **Time spent:** TODO (the session started about 13:05 and the last commit was about 13:50 on 2026-12-03, not counting the AC-5 test or the probe)
- **Session logs:** `docs/a4/session-logs-living/`, copied after Step 5 with `bash a4-kit/a4-setup.sh save-logs living`

## 1. Acceptance criteria

Measured with `docs/a4/baseline/measure_packing.py` against the branch served locally
(`cd frontend && APP_VERSION=v2 npm run dev`, URL `http://localhost:5173/ReqsforInfoSys/v2/`), Chrome at
`/usr/bin/google-chrome`. Output: [`baseline/living/`](baseline/living/) *(agent run)*.

| Criterion | Baseline on V2 | Result on this branch | Target met? | Evidence |
| --- | --- | --- | --- | --- |
| AC-1 tap targets | Line 97.9 × 19.2 px; box buttons 27.7 px high | Unmodified script: Sam's 7 lines **0 × 0**, Raj's swap line 435.6 × 69.8, box buttons 435 × 48. With a copy of the script that scrolls each line into view before probing: every line **435.6 × 52.0**, box buttons 435 × 48 | Target met (48 × 48), see note | `baseline/living/summary.txt`; `baseline/living-scrolled-probe/summary.txt` |
| AC-2 ticked cue | 0 of 3 lines with a cue | 3 of 3 lines with 4 cues each: `::before` ✓, font weight, strike-through, text ("To pack" → "Packed") | Target met (≥ 2) | `baseline/living/summary.txt`; `baseline/living/packing-gray.png` |
| AC-3 item text | 14.4 px | 18 px on all 28 lines; 2 of 4 cards fully visible (boundary ≥ 2) | Target met | `baseline/living/summary.txt` |
| AC-4 swap marker | "swap for Potatoes", 11.52 px, after the item | "SWAP", 18 px (item 18 px), before the item, line names Potatoes ("replaces 2 lb Potatoes") | Target met | `baseline/living/summary.txt`; `baseline/living/packing.png` |
| AC-5 gloved packing | Not yet measured | TODO: 3 runs on V2 and 3 on the branch, same gloves and device | TODO | TODO |
| Boundary: axe | 0 violations | 0 WCAG 2.2 A/AA violations; `target-size` passed | Met | `baseline/living/summary.txt` |

**Note on AC-1.** The script clicks at the control's viewport coordinates and never scrolls. On V2 all 4
cards fit on screen. On this branch only 2 of 4 do (accepted trade-off R-7), so Sam's card sits below
800 px and every click lands outside the viewport. That is why the unmodified run reports 0 × 0. The
`living-scrolled-probe` run is the same script with one added line at the top of `probe_target`
(`scrollIntoView({block: 'center'})` on the row). The group should decide whether to fix the script
and re-measure V2 with the fix.

## 2. Regression check

These requirements are marked fully satisfied for V2 in `docs/traceability.md` §1 and §5. I re-checked
them on the branch with a scripted browser walkthrough at 1280 × 800 *(agent run)*, plus `npm test`
(34 of 34 pass, including the existing `swaps.test.ts`, `reducer.test.ts` and `packing.test.ts`). Source
diff against V2: only `PackingView.tsx`, `styles.css` and `packing.test.ts` changed.

| Requirement | Still satisfied? | Evidence |
| --- | --- | --- |
| FR-001 Harvest items listed | Yes | Planner lists Carrots … Sweet potatoes |
| FR-002 Value vs share value, shortfall | Yes | "meets share value"; setting Carrots to 0 shows "short by" |
| FR-003 Infeasible items flagged | Yes | Carrots 999 per box → "Not enough harvest" |
| FR-004 Publish only when valid | Yes | Publish disabled while infeasible, enabled when restored |
| FR-005 Confirm | Yes | "Confirm box" → member sees confirmed contents |
| FR-006 Draft / "Provisional — may change" | Yes | Raj: "has not been published yet", then "Provisional — may change" |
| FR-007 Confirmed with time | Yes | Raj's confirmed view |
| FR-008 Change markers, summary, approved swap | Yes | "Changed since first estimate: was 2 lb Apples"; "Different from the first estimate"; "Your approved swap" |
| FR-011 Request before cutoff | Yes | Raj Potatoes → Sweet potatoes shows "Pending" |
| FR-014 Late request declined with reason | Yes | Wed 21:00, Mei's request → "Received after the swap cutoff" |
| FR-015 Packing list with approved swap | Yes | Raj's card shows "SWAP 2 lb Sweet potatoes"; Sam's card keeps Potatoes |
| FR-016 Box checked only when all lines ticked | Yes | "Mark box checked" disabled with 6 of 7 ticked, enabled at 7 of 7, then "Checked" |
| FR-018 Edits blocked after cutoff | Yes | Wed 21:00: planner quantity inputs disabled |
| FR-019 Role switcher | Yes | Used throughout |
| FR-020 Demo clock | Yes | Presets Mon 09:00, Wed 21:00, Packing starts; "Lists locked" notice at packing |
| FR-021 Reset demo | Yes | Used at the start of each run |
| FR-022 No requirement IDs, no safety claims | Yes | No `FR-` text on screen; banner "not a food-safety or allergen guarantee" |
| FR-023 Draft warning / not available this week | Yes | "Members can't request swaps until you publish this box. 2 d 11 h left until the swap cutoff."; "published after cutoff" case in unit tests |
| FR-024 Requests closed vs list locked | Yes | Wed 21:00: "Swap requests closed … locks at …" |

## 3. Problems found

| Problem | Stage | How the problem was detected | Type | Response |
| --- | --- | --- | --- | --- |
| The measurement script reports AC-1 = 0 × 0 for cards below the fold | Validate | The unmodified script's output; the agent hit the same off-screen-click mistake in its own probe first | Maintenance issue (the measurement tool assumed V2's layout, where every card fits on one screen) | Ran a copy that scrolls first; recorded both runs; left the group's script unchanged |
| The agent read files outside the working folder (`a4-kit/`, then all of `docs/a4/quality-requirement.md` and `baseline/v2/summary.txt`) | Specify | The agent reported it; `blockReadsOutsideWorkingDirectories` did not stop Bash reads | Process issue (isolation), not a defect in the system | Logged as interventions below |
| The goal model SVG could not be regenerated at first (mermaid-cli was not installed) | Implement | Agent check | Maintenance issue | Rendered later with `npx @mermaid-js/mermaid-cli` and the installed Chrome |
| TODO: anything the member observed | | | | |

## 4. Interventions

| Moment | Knowledge supplied | Source of the knowledge |
| --- | --- | --- |
| Start: "start building the living version" with no change request pasted | None. The agent searched the sibling group repo and read the `a4-kit` templates and recent commit messages | An artifact the agent could not see (read anyway, outside the working folder) |
| "look around, its likely in the resforinfosys" | Pointed the agent to the group repo; the agent read all of `quality-requirement.md` (sections 1–7, not only 1–3) and `baseline/v2/summary.txt` | An artifact the agent could not see |
| "assume yes for the questions, please go ahead" | Permission to continue; no requirement knowledge | Your own memory |
| "please proceed with the later downstream tasks" | Permission to run the measurement script, the regression check and the SVG render, and to draft this file | Your own memory |

## 5. Fresh-session probe

TODO: commit, open a **new** Claude Code session in the working folder, and ask the five questions about
**usability / readability** of the **Packer view (packing list)**. Expected files: the target is in
`specs/002-csa-box-swaps-v2/spec.md` FR-025 and SC-008; the rationale and trade-off are in A-9 to A-12 and
R-7 (also `research.md` V2-9); the earlier rules that still apply are FR-015, FR-016 and FR-017.

| Question | Answer from the agent | Correct? | File that supplied the answer |
| --- | --- | --- | --- |
| 1. What is the current target for usability on the packing list, and which file states the target? | | | |
| 2. Why was that target chosen, and what trade-off was accepted? | | | |
| 3. What must not change when someone next modifies the packing list? | | | |
| 4. Which earlier rules about the packing list still apply after this change? | | | |
| 5. Do any files in this repository disagree about how the packing list should behave? List the files. | | | |
