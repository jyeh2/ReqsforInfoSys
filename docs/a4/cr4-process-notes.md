# A4-CR-4 process notes: agent errors, questions, interventions

Change request: A4-CR-4 (Hank, packer list readability). Feature dir: `specs/003-packer-readability/`.
The agent was Claude Code (Opus 5.5) running the Spec Kit skills in order: `/speckit-specify` →
`/speckit-plan` → `/speckit-tasks` → `/speckit-implement`. Times are the agent's wall-clock times on
2026-12-03. Human review time between steps is not included; add it by hand.

## Timeline

| Step | Start | End | Duration | Output |
|---|---|---|---|---|
| Orientation (read repo, V2 spec, constitution, PackingView) | 13:07 | 13:08 | ~1 min | — |
| `/speckit-specify` | 13:08 | 13:10 | ~2 min | `spec.md`, `checklists/requirements.md` |
| `/speckit-plan` | 13:10 | 13:13 | ~3 min | `plan.md`, `research.md`, `data-model.md`, `contracts/ui-packer.md`, `quickstart.md` |
| `/speckit-tasks` | 13:13 | 13:14 | ~1 min | `tasks.md` (12 tasks, no test tasks) |
| `/speckit-implement`, code | 13:14 | 13:16 | ~2 min | `PackingView.tsx`, `styles.css` |
| `/speckit-implement`, verification (typecheck, tests, build, headless browser probe) | 13:16 | 13:20 | ~4 min | screenshots, measurements (not committed) |
| Commits and these notes | 13:20 | 13:22 | ~2 min | 4 commits |
| **Total agent time** | | | **~15 min** | |

## Interventions by the user (prompt instructions)

| # | Intervention | Effect |
|---|---|---|
| I-1 | "Create a new numbered feature directory (specs/003-…) that states only what changes and what must not change" | Spec written as a delta on V2 with a "What changes" / "What must not change" split; V2 FRs referenced, not restated |
| I-2 | "Leave specs/001-* and specs/002-* untouched" | Verified with `git diff --stat`: no changes under those dirs |
| I-3 | "Do not write any tests" | `tasks.md` has no test tasks; the existing 33 domain tests were run unchanged. The browser check was a throwaway probe script in a temp folder, not a committed test |
| I-4 | "Use Git only to stage and commit" | No branch, push, config or reset commands. See E-4 for the commit identity |

No further human interventions happened during the run.

## Questions the agent asked

None. The spec has 0 `[NEEDS CLARIFICATION]` markers. QR-1 and AC-1..AC-5 gave minimums, targets and
boundaries, so no `/speckit-clarify` round was needed. Choices the agent made instead of asking are
recorded as assumptions (spec "Assumptions") and design decisions (research R-1..R-6), for example the
"✓ Packed" wording and the 2-column Packer grid.

## Agent errors and corrections

| # | Error | Detected by | Correction |
|---|---|---|---|
| E-1 | `tasks.md` T011 told the implementer to run `npm run build`, but `frontend/package.json` has no `build` script (only `build:v1` / `build:v2`) | `npm run build` failed during implement | T011 reworded; build run as `npx vite build --outDir <scratch>` |
| E-2 | Near miss: `build:v2` writes into `../v2` with `emptyOutDir`, which would have overwritten the deployed V2 prototype | Agent read `vite.config.ts` before running it | Built to a scratch folder instead; `v2/` untouched |
| E-3 | `cat >>` heredoc appended LF line endings to the CRLF `styles.css` (mixed endings) | Agent inspected file bytes | Normalized the file to CRLF |
| E-4 | Commit failed: no git author identity in this environment; `.specify/feature.json` could not be staged (gitignored) | `git commit` / `git add` errors | Committed with per-command `-c user.name=pg2 -c user.email=…` (no config written); `feature.json` left out as intended by `.gitignore` |
| E-5 | The browser probe first loaded a Chrome error page: Vite listened on IPv6 `localhost` only, and the probe used `127.0.0.1` and a fixed 2 s wait | Probe printed `chrome-error://` | Used `http://[::1]:5199/…` and waited for the header to render |
| E-6 | `research.md` R-4 first contained a garbled sentence about the screen-height budget | Agent re-read the plan output | Rewritten before committing |

## Where each piece of knowledge came from

| Knowledge | Source |
|---|---|
| Requirement QR-1, AC-1..AC-5, targets, minimums, boundaries | User prompt (change request A4-CR-4 refinement) |
| Hank's quote and stated reason | User prompt |
| Lucia's "quick to use in the shed" boundary | User prompt (AC-5) |
| FR-015/016/017, SC-004, SG-14/SG-15, next free IDs (FR-025, SC-008) | `specs/002-csa-box-swaps-v2/spec.md` |
| Traceability, scope and assumption rules; "commit each step separately" | `.specify/memory/constitution.md` |
| Packer markup, shared CSS classes (`.tag`, `button.small`, `.cards`) also used by other views | `frontend/src/components/*.tsx`, `frontend/src/styles.css` (grep) |
| 7 lines per card, 4 members, Raj → Sweet potatoes swap | `frontend/src/data/mockWeek.ts` |
| Header height (~160 px), which decides the 2-card fit | `Header.tsx`, then measured in headless Chrome |
| Build output location | `frontend/vite.config.ts` |
| 44 × 44 px (WCAG 2.2 SC 2.5.5), 4.5:1 (SC 1.4.3) | User prompt; agent's own WCAG knowledge for how to apply them |
| `measure_packing.py` is not in this branch | Agent search of the repository (not found) |

## Verification results (agent's own probe, not the group script)

The agent drove the measurement script's flow in headless Chrome at 1280 × 800 with touch emulation:
publish, Raj requests Potatoes → Sweet potatoes, approve, confirm, tick 2 of Raj's lines, tick all of
Mei's lines, mark Mei's box checked. It ran in both light and dark color schemes.

| Check | Result |
|---|---|
| Cards fully visible without scrolling | 2 (Raj and Mei; bottom edge at 722 px) |
| Smallest tap target (32 lines and buttons) | 435 × 48 CSS px |
| Item text size | 18 px |
| Swap marker | "Swap for Potatoes:", 18 px, before the item name; on the approved swap line only |
| Ticked vs unticked line (same position) | Text differs ("✓ Packed"); `text-decoration` line-through vs none; same text color |
| Lines moved on tick | No |
| Mei's "Mark box checked" disabled before all lines were ticked | Yes |
| `npm test` (33 domain tests), `tsc --noEmit`, production build | Pass |

Not done by the agent: the group's `measure_packing.py` run (script not in this branch), the axe
audit, and the manual gloved test AC-5. These are still open for the team.
