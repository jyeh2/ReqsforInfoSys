# Evidence for a single mode (Step 5)

- **Member:** Haozhe Lu
- **Mode:** Discarded
- **Branch:** `a4-discarded-haozhe` (isolated folder `ReqsforInfoSys-a4-discarded-haozhe`)
- **Starting point:** preserved Prototype V2, created by `bash a4-kit/a4-setup.sh discarded`
- **Implementation commit:** `ff1f918` — `A4-CR-4: make the Packer list usable with gloves and without color`; committed locally, not pushed during Step 5
- **Claude Code model:** Opus 5.5 (`claude-opus-5-5`) in the implementation and fresh-session probe (Claude Code v2.1.336)
- **Effort level:** **High** in the implementation and fresh-session probe. The implementation log shows `/effort high` ("Set effort level to high"), and every assistant turn in both logs records `"effort":"high"` (see P-5). 
- **Auto-memory:** Off in the checked sessions; no prior A3 specification was supplied to Claude. Project `CLAUDE.md` was an empty temporary file and was removed.
- **Time spent:** Approximately **3 hours** of active individual work, including setup, supervising implementation, testing, and reviewing results (member estimate, not inferred from chat/session timestamps).
- **Session logs:** `docs/a4/session-logs-discarded/`; the member ran `bash a4-kit/a4-setup.sh save-logs discarded` and reports reviewing the logs for private information. Two session logs were also supplied for review: implementation (`dcd2cb6a-fb65-4ac2-bb23-66f1d53dd444.jsonl`) and fresh-session probe (`0ca17a15-f6c2-4967-b4f6-01c14bee28b7.jsonl`).

**Discarded-mode procedure.** The setup removed the old specs before the agent started; only the V2 code, tests, tool configuration and the newly pasted A4-CR-4 requirements were available. Claude changed `frontend/src/components/PackingView.tsx` and `frontend/src/styles.css`, and created `specs/003-cr4-packer-accessibility/spec.md` and `plan.md`. However, the agent implemented the code **before** creating the spec and plan; those documents describe the implementation after the fact rather than directing it. This departure is reported in §3.

**Measurement sources and procedure.** The application was served from the isolated branch with `APP_VERSION=v2 npm run dev` at `http://localhost:5174/ReqsforInfoSys/v2/` (port 5173 was already occupied). From the group `main` repository, the member ran `docs/a4/baseline/measure_packing.py` with Playwright/Chromium at a 1280 × 800 touch viewport. Results from that **unchanged** group script were stored in `docs/a4/evidence-discarded/automated/`. AC-1 also required a separate diagnostic copy, `docs/a4/baseline/measure_packing_scrolled.py`, adding `scrollIntoView({block: 'center'})` before each row measurement. Its results were stored separately in `docs/a4/evidence-discarded/automated-scrolled/`. The group should use an equivalent scrolling correction consistently in Step 6. V2 baseline numbers come from `docs/a4/baseline/v2/summary.txt`.

## 1. Acceptance criteria

| Criterion | Baseline on V2 | Result on this branch | Target met? | Evidence |
| --- | --- | --- | --- | --- |
| **AC-1: Tap targets** | Smallest probed row: **97.9 × 19.2 CSS px**; box buttons minimum height **27.7 px**, checkbox **13 × 13 px**. | Original script: Sam's seven offscreen rows **0 × 0**, Raj's visible swap **435.6 × 67.5**; box buttons **435 × 48 px**. Corrected scrolling run: smallest probed row **435.6 × 51.6 px**, all eight rows above 48 × 48 target; box buttons unchanged. Checkbox alone **28 × 28**, but the whole clickable line is the intended tap target. | **Yes with corrected scrolling measurement**; the unchanged script's AC-1 result is invalid for offscreen rows. | `automated/summary.txt`; `automated-scrolled/summary.txt`; `automated/packing.png` |
| **AC-2: Non-color cue for ticked items** | **0/3** tested ticked lines have a non-color cue. | Raj's three tested ticked lines each show **4** detected cues, including status text and strike-through. No movement was observed in the browser walkthrough. | **Yes, target** (at least two cues). | `automated/summary.txt` AC-2; `automated/packing.png` |
| **AC-3: Item text size** | **14.4 px** across all 28 lines; **4/4** cards fully visible without scrolling. | **18 px** across all 28 lines; **2/4** cards fully visible without scrolling. Meets the two-card boundary. | **Yes, target**. | `automated/summary.txt` AC-3 and viewport count |
| **AC-4: Swap marker** | “swap for Potatoes” **11.52 px**, smaller than item text, after the item name. | “SWAP” **18 px**, equal to item text, appears before “2 lb Sweet potatoes” and names “Potatoes” as the replaced item. | **Yes, target**. | `automated/summary.txt` AC-4; `automated/packing.png` |
| **AC-5: Gloved packing of four boxes** | Three runs: wrong taps **1, 2, 2**; errors left **1, 1, 0**; time **56, 55, 54 seconds**; median **55 s**. Two runs had remaining errors. | Three runs: wrong taps **1, 2, 1**; errors left **0, 0, 0**; time **55, 47, 50 seconds**; median **50 s**. The branch median is **9.1% faster** than V2, below the limit of **66 s** (120% of 55 s). | **Minimum met** (≤2 wrong taps and 0 errors per run); ideal 0 wrong taps **not** met. | Manual timed trial; detailed table below |
| **Accessibility boundary** | axe reported **0 WCAG 2.2 A/AA violations**. | axe reported **0 WCAG 2.2 A/AA violations**; target-size rule passed. The script did not separately report a numerical contrast ratio for every line. | No violations detected by the script; separate contrast ratio **not independently measured**. | `automated/summary.txt` and `automated-scrolled/summary.txt` |

**AC-5 conditions.** The member reports using the same equipment as the team's Living mode trial: iPad (10th generation), with the application presented at the stated 1280 × 800 test viewport, and medium-thickness nitrile-coated work gloves. The **same member performed all six runs wearing gloves, while a second teammate observed and recorded the times, wrong taps, and errors left**. This follows the specified two-person AC-5 procedure. Each run was timed from the first tap to the final “Mark box checked.” The setup was to reset the demo, publish as Lucia, request Raj's Potatoes → Sweet potatoes swap, approve and confirm as Lucia, and open the unticked Packer lists.

| Build | Run | Wrong taps | Errors left | Time (seconds) |
| --- | ---: | ---: | ---: | ---: |
| Original V2 | 1 | 1 | 1 | 56 |
| Original V2 | 2 | 2 | 1 | 55 |
| Original V2 | 3 | 2 | 0 | 54 |
| Discarded | 1 | 1 | 0 | 55 |
| Discarded | 2 | 2 | 0 | 47 |
| Discarded | 3 | 1 | 0 | 50 |

The three-run sample is small and may include practice effects; the result establishes compliance with the chosen acceptance threshold for these trials, not a general performance guarantee. The branch's additional scrolling did not cause a time regression in these observations.

## 2. Regression check

The A3 V2 traceability matrix marks 19 requirements as fully satisfied. The member independently ran `npm test` (**33/33 passed**, six Vitest files) and `npx tsc --noEmit` (no reported errors). Six manual browser checks also passed: Lucia published and confirmed; Raj requested a swap and Lucia approved it; the approved swap appeared on Raj's Packer list; checking and unchecking worked; “Mark box checked” stayed disabled until all lines were checked; and the demo clock, role switcher and Reset Demo worked. The automated AC script exercised publishing, swap approval, confirmation and Packer behavior. No source file in `domain/` or `state/` was part of the reported CR-4 commit. **Not every matrix row was individually exercised in the browser**; tests and unchanged-code evidence are identified as indirect rather than claimed as direct verification.

| Requirement (A3 V2) | Still satisfied? | Evidence / limitation |
| --- | --- | --- |
| FR-001 Harvest items with quantity and value | No regression observed; indirect | Planner code outside CR-4 scope; app published successfully. Harvest table not inspected item by item. |
| FR-002 Box value vs promised share value | No regression observed; indirect | Existing `plan` tests pass; related code unchanged according to Claude's commit summary. |
| FR-003 Flag insufficient harvest quantities | No regression observed; indirect | Existing `plan` tests pass; shortage scenario not manually exercised. |
| FR-004 Publish only if valid | Yes for normal valid flow; invalid boundary indirect | Successful publish in manual/automated flow; existing reducer/plan tests pass. |
| FR-005 Confirm boxes and record time | Yes for confirmation; time record indirect | Lucia successfully confirmed the boxes; timestamp was not separately checked. |
| FR-006 Estimate changes/status marked (V2) | No regression observed; indirect | Existing `memberBox` tests pass; estimate-change UI not separately exercised. |
| FR-007 Member views confirmed contents/time | No regression observed; indirect | Existing `memberBox` tests; not specifically inspected in the manual checks. |
| FR-008 Changes marked with units (V2) | No regression observed; indirect | Existing `memberBox` tests; member-view change marker not separately inspected. |
| FR-011 Member requests a swap before cutoff | Yes | Raj's request was submitted successfully in the manual and automated setup; `swaps` tests pass. |
| FR-014 Late requests declined with reason (V2) | No regression observed; indirect | Existing `swaps` tests pass; late-request browser scenario not performed. |
| FR-015 Per-member packing list includes approved swaps | Yes for tested scenario | Four member cards generated; Raj's approved Sweet potatoes substitution appeared; AC script verified the marker and the item list. Exact comparison of all lines against V2 was not separately automated. |
| FR-016 Items tick/untick; completed box gated | Yes | Manual tick and untick, disabled complete button until all items ticked, and the AC-5 four-box runs. |
| FR-018 Edits restricted after cutoff | No regression observed; indirect | Existing `plan`/`schedule` tests pass; edit attempt after cutoff not manually exercised. |
| FR-019 Role switcher | Yes | Manual role-switching check passed. |
| FR-020 Demo clock | Yes for tested presets | Manual demo clock check passed; all presets were not individually documented. |
| FR-021 Reset demo | Yes | Reset Demo used in manual and automated runs. |
| FR-022 No food-safety/allergen guarantees | Yes for visible warning | Screenshot displays “mock data only · not a food-safety or allergen guarantee.” No new allergen claims were added in the reported CR-4 code changes. |
| FR-023 Draft warning / swaps unavailable this week (V2) | No regression observed; indirect | `schedule`/`swaps` tests pass; draft warning not manually inspected. |
| FR-024 Requests closed vs lists locked (V2) | No regression observed; indirect | Demo clock and normal packing flow passed; precise message transition not separately exercised. |

**Regression conclusion:** No regressions were discovered in the tested scenarios, and the existing 33 unit tests and TypeScript check passed. Indirect rows above require additional targeted checks before claiming direct, independent verification of **all** V2 requirements. This table intentionally distinguishes those two levels of evidence.

## 3. Problems found

| Problem | Stage | How detected | Type | Response |
| --- | --- | --- | --- | --- |
| **P-1: Agent coded first, documented later.** Claude implemented Packer UI changes before creating the new Discarded-mode specification and plan. | Specify / plan / implement | Claude explicitly acknowledged the sequence before its final local commit; implementation session log | **Maintenance/process issue** | Prompted Claude to add a new spec and plan using only the code/tests and CR-4 requirements. Kept the history honest: the documents were written after the code, not used to guide it. |
| **P-2: Unrelated npm lockfile change.** `npm install` modified `frontend/package-lock.json`; Claude's restore attempts were blocked by command permissions. | Implement | Claude output and `git status --short` | **Maintenance/tooling issue** | Member ran `git restore -- frontend/package-lock.json` in regular terminal, deleted the empty temporary `CLAUDE.md`, and confirmed a clean working tree. No unrelated file was included in commit `ff1f918`. |
| **P-3: AC-1 measurement false zeros for offscreen rows.** The official script reported Sam's seven rows as 0 × 0 after the two-column layout moved them below the visible fold. | Validate | Original `summary.txt` showed 0 × 0 for Sam but positive width/height for Raj; screenshot showed Sam below viewport; inspection of script showed no scrolling before probing. | **Requirements/measurement issue** | Preserved official output; created separate scrolled copy of script, reran the same checks, and measured **435.6 × 51.6 px** minimum. The shared script should be fixed consistently for all modes in Step 6. |
| **P-4: Fresh agent identified outdated references and older built copies.** Fresh session pointed to deleted A3 spec paths and differences between the old `v1/`/`v2/` deploy directories and the new CR-4 source. | Validate / maintenance | Five-question fresh-session probe | **Maintenance/documentation issue** | Recorded as a follow-up; preserving V2 as baseline is intentional and not a live-code defect. The other dead file references should be cleaned or explained in later maintenance. |
| **P-5: Different Claude effort setting.** Discarded used High while teammate evidence reports Medium for other modes. No common level was explicitly agreed on beforehand. | Experiment setup | `/effort` in screenshot and session logs; group evidence files; member confirmation | **Maintenance/process (comparability) issue** | Disclose to group. Compare the modes with this limitation noted; do not retroactively relabel the session. |

## 4. Interventions

Routine permission approvals are intentionally omitted; they did not add requirements knowledge or correct implementation behavior.

| Moment | Knowledge supplied | Source of the knowledge |
| --- | --- | --- |
| **Initial implementation prompt** | Hank's A4-CR-4 request, QR-1 and AC-1 through AC-5 (Sections 1–3), plus “Implement this change. Use Git only to stage and commit.” | `docs/a4/quality-requirement.md` and the setup instructions; artifacts **not available to the isolated agent as files** |
| **Before final commit** | Asked Claude to check that the Discarded Spec procedure was followed, create the missing new spec/plan from available code/tests/new requirements, avoid restoring old specs, review the build/tests, and commit locally without pushing. | Assignment procedure and human review of the first implementation's missing documentation |

After Claude failed to restore the unrelated lockfile because of permissions, the member cleaned it up in a regular terminal. This was a human maintenance action, not additional domain knowledge supplied to Claude.

## 5. Fresh-session probe

A new Claude CLI session was started **after** commit `ff1f918` from the Discarded working folder, with auto-memory off and no old specifications supplied. Opus 5.5 / High was used. It received only the five probe questions and a request to cite file paths and not edit files. The fresh-session log is `0ca17a15-f6c2-4967-b4f6-01c14bee28b7.jsonl`, saved with the other session log. Claude reported reading the tracked project files and did not intentionally modify or test the app. The member confirmed the working tree remained clean after the probe.

| Question | Answer from the agent (condensed faithfully) | Correct? | Files the agent cited |
| --- | --- | --- | --- |
| **1. Current quality target and source?** | Identified A4-CR-4/QR-1 and AC-1–AC-5: ≥44 × 44 tap area (target 48 × 48); non-color tick cues; ≥16 px text (target 18); clear SWAP marker; gloved packing accuracy/time; WCAG boundary. | **Yes** | `specs/003-cr4-packer-accessibility/spec.md`, `plan.md`, `frontend/src/styles.css`, `PackingView.tsx` |
| **2. Why, and what trade-off?** | Hank's crew missed small checkboxes and had difficulty recognizing packed and swapped items. The layout went from four cards across to two, trading more scrolling for larger text and targets; status label is hidden from screen readers because the checkbox already signals state. | **Yes**; agent's statement that AC-5 was “not run” was true only of information available **inside the isolated repo**, since the member's later trial was stored outside it. | `spec.md` Assumptions / “Why this priority”; `plan.md` |
| **3. What must not change?** | Keep lines, order and packing rules P-1–P-4; avoid domain/state changes; keep checkbox and completed-box behavior; prevent lines from jumping or reordering when ticked; preserve V2 baseline. | **Yes** | `spec.md` CR4-FR-004/008; `plan.md`; `domain/` and `state/` |
| **4. Which earlier packing rules still apply?** | Recovered FR-015–017 from code and tests: lists only after confirmation, approved swaps only, toggle check and gate box completion on all items ticked, changes to plan/swaps close when packing starts. | **Yes, with context**: “Lists locked” refers to contents, not to ticking packed items. | `domain/packing.ts`, `domain/memberBox.ts`, `domain/plan.ts`, `domain/swaps.ts`, `state/reducer.ts`, corresponding tests |
| **5. Do files disagree?** | Found that frozen `v1/` and `v2/` compiled copies still show the old packing UI; pointed out references to removed `specs/001-*` and `.specify/memory/constitution.md`, minor differences in touch-height descriptions, and potentially confusing “Lists locked” wording. | **Partly correct / useful distinction**: old deploy directories are intentionally preserved as baselines, not an error in the current source; stale references are real maintenance concerns. | `v1/`, `v2/`, `spec.md`, `plan.md`, `styles.css`, `types.ts`, `reducer.test.ts` |

**Probe interpretation.** The fresh agent recovered the new CR-4 requirements and most essential prior packing behavior because the first agent had reconstructed them into a new spec and plan from code/tests. It also found real documentation gaps. The probe supports maintainability of this limited change; it does not establish that all earlier specifications could be fully recovered without the removed A3 documents.
