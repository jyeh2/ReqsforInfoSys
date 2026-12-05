# Scoped Group Goal Model (V2, with Assignment 4 softgoals)

**Status:** V2, revised in Step 5 after evaluating Prototype V1 (see §7 and [`../traceability.md`](../traceability.md)). Proposed for group review, not yet a confirmed team or stakeholder decision. The V1 version of this file is preserved at the `v1` tag, and the V2 version at the `v2` tag. Assignment 4 added the softgoals SG-18 to SG-21 and the conflict C-2 (see §8 and [`../a4/analysis.md`](../a4/analysis.md)).

**Files:** `goal_model_sprint.py` generates the editable Mermaid source `goal_model_sprint.mmd` and a Mermaid Live Editor link. Diagrams: [`goal_model_sprint.svg`](goal_model_sprint.svg) (V2, current) and [`goal_model_sprint_v1.svg`](goal_model_sprint_v1.svg) (V1, for comparison).

![V2 sprint goal model](goal_model_sprint.svg)

## 1. System boundary and selected goals

Our prototype (V1 and V2) covers **weekly CSA box planning, informing members, processing restricted substitutions, and updating the packing checklist**. The four main goals are:

| Group ID | Selected goal | Why it is in scope |
| --- | --- | --- |
| SG-2 | Create a feasible weekly CSA box plan | **Core:** a box plan is needed before previews, requests, and packing. Mock harvest quantities are sufficient for testing. |
| SG-5 | Members see reliable box information | **User-facing:** members need to distinguish an early estimate from the current confirmed contents. |
| SG-8 | Handle swaps within farm limits | **Uncertain:** requests must balance member flexibility with available produce and the packing deadline. |
| SG-13 | Pack the correct box for each member | **Core:** approval must actually reach the packing list; otherwise a swap status alone is insufficient. |

V1 and V2 use sample members and mock harvest data. **Out of scope:** full restaurant ordering, Saturday market accounting, offline synchronization, and organic-certification lot reports. We are deferring them because they do not need to be implemented to evaluate this short CSA workflow. Food-allergen and cross-contact safety cannot be validated with mock item labels; do not describe V1 as safety-certified.

## 2. Crosswalk: different Assignment 2 goal IDs

All three team members independently reused `G-1`, `G-2`, and other numbers. **The same G-number is not the same goal across files.** We therefore assign fresh group IDs `SG-*` and keep a mapping to the original files. The references below identify *related source goals*, not necessarily exact one-to-one duplicates.

| Group goal | Your A2 model | Detailed teammate model (A2 catalogue) | Smaller teammate model |
| --- | --- | --- | --- |
| SG-2: box planning | G-27, G-28, G-29, G-30 | G-2, G-7, G-18 | G-13, G-17 |
| SG-5: early vs confirmed information | G-41, G-42, G-44, G-56; Raj G-57–G-61 | G-40, G-41, G-42, G-43 | Related stakeholder-information goals; inspect original files before assigning exact IDs |
| SG-8: approved swaps and status | G-62, G-64, G-65, G-66 | G-46, G-47, G-49, G-93, G-94 | G-19, G-30, G-32 |
| SG-13: correct packing | G-31, G-32, G-33, G-34 | G-2, G-10, G-11, G-20 | G-20, G-24 |

**Mapping rule:** both specifications (V1 and V2) reference `SG-*` as the stable group ID, and this table points back to the A2 model and its interview evidence. We have not silently renamed a teammate's G-ID as though the IDs matched.

## 3. Step 2: overlaps, dependencies, and decisions

### Overlap: reliable box information

Lucia and Raj both want members to receive dependable box contents. We combine this need under SG-5, but **do not merge the distinct actions**: SG-6 explicitly marks an early preview as provisional, while SG-7 displays confirmed contents and subsequent changes. A provisional estimate should not be presented as a guaranteed box.

### Dependency: an approved swap must reach packing

SG-2 produces the box plan, which SG-5 publishes. SG-10 offers only the farm-approved alternatives available that week. Lucia makes the approval decision (SG-11), its status is shown (SG-12), and an approved change must update the packing list (SG-14). The packer verifies against the current list (SG-15). The dashed arrows in the graph highlight these cross-branch dependencies; the solid arrows show goal refinement.

### C-1: conflicting cutoff proposals

Two A2 versions describe different operational deadlines:

- **Proposal A:** stop member changes **24 hours before packing begins** (detailed teammate model, G-94).
- **Proposal B:** use **Wednesday evening for a Friday pickup** (smaller teammate model, G-30 after reconciliation). The precise Wednesday hour is a proposed interpretation, not a verified stakeholder agreement.

These are not necessarily contradictory without knowing the packing schedule. They **can lead to different deadlines**, however, and the team cannot assume one is agreed. The Mermaid diagram preserves *all* options (A and B, plus Raj's Proposal C added in V2) in its `C-1` conflict area instead of deleting any.

**D-1 — provisional V1 compromise (analyst assumption):** Use the **earlier** of (a) `packing start - 24 hours` and (b) **Wednesday 8:00 p.m. for a Friday pickup**. For pickups on other days, apply the 24-hour-before-packing rule until a timetable is agreed. The application should display that week's cutoff (SG-16); requests received afterward are declined with a reason and cannot silently alter the finalized packing list (SG-17).

**Why this compromise?** It prioritizes a stable packing list while still allowing swaps until a published deadline. It may restrict members more than Raj intended, so **group and stakeholder confirmation is still required**. If the packing schedule or stakeholder feedback changes, update D-1 in the specification and goal model *before* implementation changes.

**V2 update — D-1 superseded by D-2.** Checking every transcript during the V1 evaluation (observation O-2) changed our understanding of C-1:

- **Proposal A has no interview evidence.** It appears only in an A2 goal model (G-94). No stakeholder said "24 hours before packing".
- **Proposal B is stated by Hank:** "for a Friday box, we'd want the pause or swap by Wednesday evening" (T3/Hank-b:65).
- **Proposal C (new) from Raj:** he wants to know "at least 48 hours before pickup" (T3/Raj:98) and wants swaps kept open "until packing is finalized" (T1/Raj:21). He also accepts that the farm sets "a clear cutoff" (T3/Raj:72) and is "open to an earlier cutoff for unusual weeks" (T3/Raj:74), so he is not opposed to a cutoff as such.
- **Lucia's timeline:** she sends the contents "by Wednesday" so members can request swaps before packing (T3/Lucia:41). D-1's Wednesday 08:00 could therefore close swaps before members had seen the box.

**D-2 — provisional V2 rule:** the cutoff is **Wednesday 20:00 for a Friday pickup**, and Lucia is warned to publish the box before the cutoff. This is the only farm-side deadline a stakeholder actually stated, and it leaves Thursday packing intact (SG-13). It does **not** by itself meet Raj's wish (Proposal C) to know the contents 48 hours before pickup (about Wednesday 09:00); that depends on Lucia publishing by then. Proposals A and C stay in the model; D-1 stays as a superseded decision. **Still requires confirmation from Lucia and Hank.**

### Other conflict and scope notes

The wider A2 models disagree about whether CSA or restaurant promises take precedence when produce is short. This remains relevant to the full system, but we are **not implementing restaurant allocation in V1**. We will not infer that a restaurant-first or CSA-first policy has been agreed. Mock stock available for the box plan is a prototype input, not a solution to the wider conflict.

## 4. How to read the diagram

- `SG-1` is the top-level result; `SG-2`, `SG-5`, `SG-8`, and `SG-13` are the four selected areas.
- **Solid arrows** break a broad goal into supporting smaller goals.
- **Dashed arrows** indicate an interaction or dependency between branches.
- **C-1** shows three cutoff alternatives (A, B and C), each labeled with its source.
- **D-1** (grey, dashed) is the superseded V1 rule. **D-2** is our **proposed V2 rule**, not an approved final decision.
- The red **Open** note makes the remaining schedule/approval question visible.
- **Purple rounded nodes** are the Assignment 4 softgoals SG-18 to SG-21, each labeled with its change request. A `+` edge means the softgoal contributes positively to the goal it points to.
- **C-2** holds the conflicting softgoals SG-19 and SG-20. **D-3** records that SG-20 takes priority.

This document explains the model. **The assignment-required learning log** is still `learning-log.md`, which includes a concise summary of our Step 1 and Step 2 reasoning.

## 5. Schedule assumption (needed to compute the cutoff)

A concrete deadline needs a packing time. We assume (**analyst assumption A-1**; Thursday packing is supported by T2/Lucia:10, but the hour is not confirmed):

| Input | V1 | V2 |
| --- | --- | --- |
| Pickup | Friday | Friday 09:00 (hour assumed, A-1) |
| Packing starts | Thursday 08:00 | Thursday 08:00 |
| Proposal A (24 h before packing) | Wednesday 08:00 | Wednesday 08:00 (no interview evidence) |
| Proposal B (Wednesday evening) | Wednesday 20:00 | Wednesday 20:00 |
| Proposal C (48 h before pickup) | — | Wednesday 09:00 (an information deadline, not a cutoff) |
| **Cutoff** | **D-1: Wednesday 08:00** | **D-2: Wednesday 20:00**, shown in the app as provisional |

If stakeholders give a different packing time, update this table and spec assumption A-1 first.

## 6. Responsibilities (agents)

| Agent | Responsible for |
| --- | --- |
| Lucia (farm planner) | SG-3, SG-4, SG-11 |
| CSA member (e.g., Raj) | SG-9 (submitting a request) |
| Packing crew | SG-15 |
| CSA prototype (software) | SG-6, SG-7, SG-10, SG-12, SG-14, SG-16, SG-17, SG-18, SG-19, SG-20, SG-21 |

## 7. Changes from V1 to V2

| Change | Why (V1 evaluation) |
| --- | --- |
| C-1 now records the source and evidence of each proposal, and adds Proposal C (Raj). | O-2: Proposal A had no interview support; Raj's and Lucia's timelines were not modeled. |
| D-1 superseded by D-2 (Wednesday 20:00; Lucia warned to publish before the cutoff). D-1 kept, marked superseded. | O-2 |
| SG-17 now separates "requests closed" (cutoff) from "list locked" (packing start). | O-3: V1 told members the list was locked while Lucia could still approve requests. |
| SG-6 now also covers marking changes to the provisional estimate. | O-1: estimate changes were invisible to members (T2/Lucia:40, T1/Raj:21). |

Goal satisfaction after V1: SG-2 satisfied; SG-5, SG-8 and SG-13 partially satisfied (SG-13 via SG-15/O-6). After V2: SG-5 improved (O-1 resolved); SG-8 still partial (D-2 unconfirmed; O-4, O-5, O-12 deferred); SG-13 still partial (O-6 deferred). See the traceability matrix §5. Deferred goals and needs (decline reasons and alternatives, pre-packing warning, swap value, substitute quantities, standing preferences) remain recorded in [`../traceability.md`](../traceability.md) §3–§4.

## 8. Assignment 4: softgoals from the change requests

The change request packet (C5) contained four requests about non-functional qualities. Our goal model had
no softgoal for any of them, so we added one softgoal per request. Each softgoal stays in the model whether or
not we implemented its request. The full analysis is in [`../a4/analysis.md`](../a4/analysis.md).

| ID | Softgoal | Contributes to | From | Status in Prototype V3 |
| --- | --- | --- | --- | --- |
| SG-18 | Open packing lists show Lucia's latest decisions (timeliness) | SG-14 (+) | A4-CR-1 (Lucia) | Not implemented. A defect against FR-015 and US4, deferred to a later fix without a spec change |
| SG-19 | A member finds all changes to the box in one list (usability) | SG-5 (+), refines SG-6 and SG-7 | A4-CR-2 (Raj) | Not implemented. In conflict C-2 with SG-20 |
| SG-20 | The swap screen does not mislead members about allergen checks (safety) | SG-10 (+), Constitution VII | A4-CR-3 (Raj) | Not implemented. Takes priority over SG-19 (D-3) |
| SG-21 | Each crew member can read and use the packing list in the shed (accessibility) | SG-15 (+), protects SG-14 | A4-CR-4 (Hank) | **Implemented** (FR-025, SC-008), selected for V3. Trade-off R-7: less list density and some packing speed |

**Reinforcement (SG-18 and SG-21).** Both softgoals protect the chain SG-11 → SG-14 → SG-15, so that an
approved swap reaches the box. A live list does not help a crew that cannot read the swap line, and a readable
list does not help when it is stale.

### C-2: conflict on the member page (SG-19 vs SG-20)

Raj makes both requests, and they pull the member page in opposite directions. SG-19 asks for fewer messages
in one place. SG-20 asks for a new and prominent safety notice at the swap choice. One merged summary could
bury the allergen notice, and the notice would add to the clutter Raj describes. We keep both softgoals in the
model and mark the conflict between them in the diagram.

**D-3, priority (A4 group decision):** SG-20 (A4-CR-3) takes priority over SG-19 (A4-CR-2). A missed allergen
notice can harm a child, which we rate Major. Scattered change notes cost the member time, which we rate Minor.
Raj himself calls the nut allergy "a safety constraint" (T1/Raj:52). We implemented neither request this
sprint. When either request is taken up, the design must keep the allergen notice visible at the swap choice.
