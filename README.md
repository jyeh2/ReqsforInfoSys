# CSA Box Planner: Spec-Driven Development (17-626 Assignment 3)

ABC Design Services. A spec-driven prototype for a CSA farm: weekly box planning, member swap
requests and packing. It was built with GitHub Spec Kit from our merged stakeholder goal model, then
evaluated and revised from Version 1 to Version 2.

## Assignment 3 deliverables

| # | Deliverable | Link |
|---|---|---|
| 1 | **GitHub Version 1**: initial goal model, specification, Spec Kit artifacts, prototype source | [`v1` branch](https://github.com/jyeh2/ReqsforInfoSys/tree/v1) |
| 2 | **GitHub Version 2**: revised goal model, specification, Spec Kit artifacts, prototype source | [`v2` branch](https://github.com/jyeh2/ReqsforInfoSys/tree/v2) |
| 3 | **Prototype V1 URL** | https://jyeh2.github.io/ReqsforInfoSys/v1/ |
| 4 | **Prototype V2 URL** | https://jyeh2.github.io/ReqsforInfoSys/v2/ |
| 5 | **Requirements Analysis and Learning Log** | [`docs/goalmodel/learning-log.md`](docs/goalmodel/learning-log.md) |

Supporting documents:

| Document | Purpose |
|---|---|
| [`docs/goalmodel/goal-model.md`](docs/goalmodel/goal-model.md) | Goal model, A2 crosswalk, goal relationships, conflict C-1 and decisions D-1 → D-2; A4 softgoals SG-18 to SG-21, conflict C-2 and decision D-3 (§8) ([V2 diagram](docs/goalmodel/goal_model_sprint.svg) · [V1 diagram](docs/goalmodel/goal_model_sprint_v1.svg)) |
| [`docs/traceability.md`](docs/traceability.md) | Requirements Traceability Matrix (interview → goal → requirement → code → status), V1 evaluation observations, V2 re-evaluation |
| [`docs/v1-to-v2.md`](docs/v1-to-v2.md) | Summary of what changed between V1 and V2, and why |
| [`transcripts/`](transcripts/) | Interview transcripts (Assignment 1) with a citation index |

## Assignment 4: Non-functional change request

We analyzed change request packet C5 against Prototype V2, selected **A4-CR-4** (Hank: the packing list has
to be readable and usable for the whole crew, with gloves and without telling colors apart), and implemented
it once per member in three spec-maintenance modes. We continue from the living-mode branch, deployed as
Prototype V3.

| # | Deliverable | Link |
|---|---|---|
| 1 | **Mode branches** | Tzu-Chuan Yeh (jyeh2), living mode (**selected**): [`a4-living-jyeh2`](https://github.com/jyeh2/ReqsforInfoSys/tree/a4-living-jyeh2)<br>Prakhar Gupta (prak13), accumulated mode: [`a4-accumulated-prakhargupta`](https://github.com/jyeh2/ReqsforInfoSys/tree/a4-accumulated-prakhargupta)<br>Haozhe Lu, discarded mode: [`a4-discarded-haozhe`](https://github.com/jyeh2/ReqsforInfoSys/tree/a4-discarded-haozhe) |
| 2 | **Prototype V3 URL** | https://jyeh2.github.io/ReqsforInfoSys/v3/ (built from `a4-living-jyeh2`; V2 stays at https://jyeh2.github.io/ReqsforInfoSys/v2/) |
| 3 | **Change Request Analysis** | [`docs/a4/analysis.md`](docs/a4/analysis.md) |
| 4 | **Quality Requirement and Evidence** | Quality requirement: [`docs/a4/quality-requirement.md`](docs/a4/quality-requirement.md) (V2 baseline in [`docs/a4/baseline/`](docs/a4/baseline/))<br>Living: [`evidence-living.md`](docs/a4/evidence-living.md), [session logs](docs/a4/session-logs-living/)<br>Accumulated: [`evidence-accumulated.md`](docs/a4/evidence-accumulated.md), [session logs](docs/a4/session-logs-accumulated/)<br>Discarded: [`evidence-discarded.md`](docs/a4/evidence-discarded.md), [session logs](docs/a4/session-logs-discarded/) |
| 5 | **Traceability Matrix** | [`docs/traceability.md`](docs/traceability.md), section 6 (new CR-4 rows; "Change request" column on every requirement row) |
| 6 | **Learning Log** | [`docs/a4/learning-log-a4.md`](docs/a4/learning-log-a4.md) |

## Versions at a glance

| | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Spec Kit artifacts | [`specs/001-csa-box-swaps/`](specs/001-csa-box-swaps/) | [`specs/002-csa-box-swaps-v2/`](specs/002-csa-box-swaps-v2/) | Living V2 spec on [`a4-living-jyeh2`](https://github.com/jyeh2/ReqsforInfoSys/tree/a4-living-jyeh2/specs/002-csa-box-swaps-v2), CR-4 text marked **[CR-4]** |
| Swap cutoff | D-1: earlier of two proposals → Wed 08:00 | D-2: Wednesday evening (Hank) → 20:00 assumed; still provisional | Unchanged from V2 |
| Key change | — | Members see changes to the provisional estimate; "requests closed" is separate from "list locked"; Lucia is warned to publish before the cutoff | A4-CR-4: Packer list usable with gloves and without colour (FR-025, SC-008): whole-line 44–48 px tap targets, 18 px text, "Packed" cue, "Swap" marker first |

To try either prototype, use the **role switcher** (Lucia, member or packer) and the **demo clock** in
the header. Use **Reset demo** to start over. All data is mock data.

## Repository structure

```text
├── frontend/                 # Prototype source (Vite + React + TypeScript)
│   └── src/domain/           # Business rules + unit tests (traced to FR IDs)
├── specs/
│   ├── 001-csa-box-swaps/    # V1 Spec Kit artifacts (spec, plan, research, data model, contracts, tasks)
│   └── 002-csa-box-swaps-v2/ # V2 Spec Kit artifacts (copied from V1, then revised)
├── docs/
│   ├── goalmodel/            # Goal model (.md, .py, .mmd, .svg) and learning log
│   ├── traceability.md       # Requirements Traceability Matrix
│   └── v1-to-v2.md           # V1 → V2 change summary
├── transcripts/              # Stakeholder interview transcripts
├── v1/ , v2/ , v3/          # Built prototypes served by GitHub Pages (v3/ from a4-living-jyeh2)
└── .specify/memory/constitution.md   # Spec Kit project constitution
```

## Running locally

```bash
cd frontend
npm install
npm test            # domain rule unit tests
npm run dev         # local dev server
npm run build:v2    # rebuild the V2 deployment into ../v2
```

## Roles and Responsibilities

**jyeh2: Spec and implementation**
- Spec Kit setup and project constitution
- V1 and V2 specs, plans and tasks (`specs/001`, `specs/002`)
- V2 clarify and analyze passes
- Prototype code, unit tests and GitHub Pages deployment

**Haozhe Lu: Goal modeling**
- Merged the individual goal models into the sprint goal model
- `goal_model_sprint.py` and the V1/V2 diagrams
- SG crosswalk, goal relationships and cutoff conflict (C-1)

**prak13: Evaluation and documentation**
- V1 prototype evaluation (O-1 to O-12)
- Requirements Analysis and Learning Log
- Transcript citation index and README docs

**Shared**
- Sprint goal selection (SG-2, SG-5, SG-8, SG-13)
- Cutoff decision (D-1, then D-2)
- One interview set each (T1 to T3)

### Assignment 4

**Tzu-Chuan Yeh (jyeh2): living mode (selected branch)**
- A4 starter kit, first drafts of the change request analysis and the CR-4 quality requirement
- V2 baseline and the shared measurement script (`docs/a4/baseline/`)
- `a4-living-jyeh2`: CR-4 in the V2 spec in place (FR-025, SC-008), code, evidence and fresh-session probe
- Prototype V3 deployment and the section 6 update of the traceability matrix

**Prakhar Gupta (prak13): accumulated mode**
- `a4-accumulated-prakhargupta`: CR-4 as a new delta spec (`specs/003`), plan, tasks and code
- Evidence for the accumulated mode, re-measured with the revised criteria, and session logs

**Haozhe Lu: discarded mode**
- `a4-discarded-haozhe`: CR-4 from the V2 code only (earlier spec artifacts removed), with a fresh spec, plan and code (`specs/003-cr4-packer-accessibility`)
- Evidence for the discarded mode, with the scrolled measurement script, and session logs

**Shared**
- Steps 1 to 3: analysis of the four requests, ranking, selection of CR-4 (2 to 1) and acceptance criteria
- AC-5 gloved packing runs (role play with all members)
- Step 6: mode comparison, branch selection and the learning log
