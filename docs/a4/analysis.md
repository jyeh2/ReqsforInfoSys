# Change request analysis (Steps 1 and 2)

**Packet:** C5. **Baseline:** Prototype V2 (`v2` tag), spec [`specs/002-csa-box-swaps-v2/spec.md`](../../specs/002-csa-box-swaps-v2/spec.md),
goal model [`docs/goalmodel/goal-model.md`](../goalmodel/goal-model.md), matrix [`docs/traceability.md`](../traceability.md).

> **DRAFT.** Items marked **[TEAM]** need a group decision or a check by a teammate. Code findings were
> read from the V2 source. Reproduce each one in the deployed V2 before the likelihood rating is final.

Proposed new softgoals (to add to the goal model; IDs continue after SG-17):

| ID | Softgoal | Parent | From |
| --- | --- | --- | --- |
| SG-18 | Open packing lists stay current with Lucia's decisions [timeliness] | SG-14 | A4-CR-1 |
| SG-19 | Members can find every change to their box in one place [usability] | SG-5 | A4-CR-2 |
| SG-20 | Members are not misled about what the farm has checked for allergens [safety, honesty] | SG-10, Constitution VII | A4-CR-3 |
| SG-21 | Every crew member can read and operate the packing list in the shed [accessibility] | SG-15 | A4-CR-4 |

## Step 1: Analysis of each request

### A4-CR-1 (Lucia: open packing list shows the old item after a swap is approved)

| Item | Answer |
| --- | --- |
| Quality and softgoal | Timeliness and consistency of data. Proposed **SG-18** under SG-14 ("an approved change must update the packing list", goal model §3). |
| Obstacle | A packing list that is already open does not show a swap that Lucia approves after it was opened. The crew packs from a list that looks current but is out of date. |
| Likelihood | **High.** It reproduces in V2 during normal use. Open the app in two windows, show Packing in one and approve a swap as Lucia in the other. The packing window keeps the old item until it is reloaded. Cause in the code: `state/store.tsx` writes the state to `localStorage` but never listens for the `storage` event. Nothing in `frontend/src` subscribes to changes made in another window. The interviews show the conditions happen: Lucia approves swaps while the crew prepares to pack (T3/Lucia:81), and stale lists already cause mistakes "a few times a month" (T1/Lucia:62, T1/Lucia:64). |
| Criticality | **Major.** When the obstacle occurs, the crew packs the original item. The member gets the wrong box, so SG-13/SG-14 fail for that member. This is the failure in T1/Lucia:62: "the original list was still in the crate, so the member got kale". |
| Classification | **Defect.** V2 already promises the behavior. Spec Input: *"approved swaps update the packing list; packers check each box against the current list."* US4: *"Packers pack each box from the current list."* FR-015: the packing list *"consisting of the confirmed contents with that member's approved swaps applied"*. SC-004: *"100% of approved swaps appear on that member's packing list."* An open list that hides an approved swap breaks these statements. **[TEAM]** Counter-reading: A-7 assumes *"all roles use the same browser during a demo"*, and the spec never says how quickly a list must update. If the team reads "update" as "correct after a reload", this becomes a change of intent (a new freshness requirement). Lucia's "other window" is in the same browser, so we keep **defect**. Syncing across devices (a crew tablet plus Lucia's laptop) would be a change of intent, and it is out of scope ("offline synchronization", "real authentication"). |
| Affected artifacts | **Requirements:** FR-015, FR-017 (a list opened before packing starts must also show the lock), SC-004, A-7. **Spec:** US4 scenarios 1 and 3. **Code:** `state/store.tsx` (no sync between windows), `components/PackingView.tsx`. **Tests:** `state/reducer.test.ts`, plus a new test for state changes from another window. **Matrix:** FR-015 row, "Fully satisfied" → "Partially satisfied". |
| Side effect | (1) A list that changes while a packer is ticking lines can move or replace a line under them. A line already ticked could turn into a new item without anyone noticing. This threatens SG-15 (checked against the current list). Likelihood Medium, criticality Major. The update must be visible and must clear the tick on the changed line. (2) A swap approved mid-pack could arrive after the crew packed that box. This is already controlled by the lock at packing start (FR-017). |
| Feasible in the prototype | **Yes.** Same-browser windows can be synced through the `storage` event or a `BroadcastChannel`, with no backend. Syncing across devices is not feasible without a server. |
| Assumptions | "The other window" means another tab or window of the same browser on the same device. "Keep up" means within a few seconds without a reload. **[TEAM]** pick a number in Step 3 if this request is ever selected. Decisions are swap approvals, swap declines and box edits (FR-018), not only approvals. |

### A4-CR-2 (Raj: changes are shown in too many ways)

| Item | Answer |
| --- | --- |
| Quality and softgoal | Usability (findability, low effort to read). Proposed **SG-19** under SG-5, refining SG-6/SG-7. |
| Obstacle | Change information on the member's box page is split across three channels: a "Different from the first estimate" summary, markers on each line, and a "Your approved swap" tag. The same change can appear twice, and no single place lists every change. The member misses a change or spends time cross-checking. |
| Likelihood | **High.** It reproduces in V2. Publish the estimate, change an item, approve a swap for Raj, then confirm. Raj's confirmed view shows the summary block and the line markers or swap tag together (`components/MemberView.tsx`, lines ~82–121). The estimate change appears in the summary, and the swap appears as a tag that the summary does not include. |
| Criticality | **Minor.** Raj still finds every change; SC-007 is met in a walkthrough. The cost is time and doubt ("I end up reading the same change again"). It would become Major only if a change were truly missing. **[TEAM]** confirm no change is missing in any state. |
| Classification | **Change of approach** (no defect, works as specified). The intent stays the same: members can identify every change (SG-6, SG-7, SC-007). The V2 spec *requires* the split that Raj dislikes. FR-008: *"After confirmation, the member view MUST show (a) a separate summary titled 'Different from the first estimate' … and (b) markers for changes made after confirmation. A member's approved swap MUST always be marked 'Your approved swap'."* The same split is recorded in Clarification Q1. Raj asks for a different way to present the same intent. FR-008's wording would still have to change. |
| Affected artifacts | **Requirements:** FR-008, SC-007, Clarifications Q1 and Q2. **Spec:** US2 scenarios 4–7. **Code:** `domain/memberBox.ts` (`estimateChanges`, `confirmedVsEstimate`, `laterChanges`), `components/MemberView.tsx`. **Tests:** `domain/memberBox.test.ts`. **Matrix:** FR-006/FR-008 row (§5). |
| Side effect | Merging the channels can lose why or when a change happened. Raj asked to know "what was replaced, why" (T3/Raj:96), and R-1 keeps the estimate and confirmed states separate because "merging them hides the difference members rely on". Threatens SG-6/R-1: likelihood Medium, criticality Minor. |
| Feasible in the prototype | **Yes.** Presentation only; the domain functions already compute every difference. |
| Assumptions | "What you first told me" means the first published estimate (the FR-008 baseline), not the confirmed box. "All together" means one list on the box page, not a notification (notifications are out of scope). Raj's own approved swaps count as differences. |

### A4-CR-3 (Raj: "farm-approved" substitutes read as nut-checked)

| Item | Answer |
| --- | --- |
| Quality and softgoal | Safety and honest claims. Proposed **SG-20**, tied to SG-10 (farm-approved substitutes) and Constitution VII (Honest Claims). |
| Obstacle | At the point of choosing, the swap screen labels substitutes "farm-approved" and says nothing about allergens. A parent reads "approved" as "checked for nuts" and picks food that nobody vetted for nuts or cross-contact. |
| Likelihood | **High.** The wording is on screen whenever a member requests a swap (`components/MemberView.tsx:141`, label *"With (farm-approved)"*). The only disclaimer is a small banner at the top of the page (`components/Header.tsx:32`, font size .8rem) that is not near the selector. A stakeholder with exactly this risk has already made the mistake. Interview evidence: Raj's child has a nut allergy and he worries about cross-contact (T2/Raj:38, T2/Raj:41, T3/Raj:9, T3/Raj:13). |
| Criticality | **Major.** The goal is a safe, informed choice for the child. When the obstacle occurs the member cannot reach it: they believe a check happened that never did. The possible harm is an allergic reaction. |
| Classification | **Change of intent**, with a defect component **[TEAM]**. The new intent: the swap screen must say *what the farm has and has not checked*, at the point of choice. No V2 requirement asks for positive disclosure. Allergen information is out of scope (*"Out of Scope: … allergen/cross-contact guarantees"*), and FR-022 only forbids claims. Defect component: FR-022 already says the prototype *"MUST NOT state or imply allergen, cross-contact or food-safety guarantees"* (Constitution VII: *"MUST NOT present mock data as guaranteeing allergen … properties"*). If the group agrees that "farm-approved" *implies* a check, then V2 breaks FR-022. That part can be fixed by rewording, with no spec change. The matrix currently marks FR-022 "Fully satisfied". |
| Affected artifacts | **Requirements:** FR-010, FR-022, the Out of Scope list, Constitution VII, goal model §1 ("do not describe V1 as safety-certified"). **Code:** `components/MemberView.tsx` (swap form label and options), `components/Header.tsx` (banner), `data/mockWeek.ts` and `domain/types.ts` (no allergen or handling fields), `domain/swaps.ts` `substituteOptions`. **Tests:** `domain/swaps.test.ts`. **Matrix:** FR-022 row; §2 row "Allergen / cross-contact information". |
| Side effect | (1) A disclosure next to every swap adds text to the member page. This works against CR-2's "show me all together" and against SC-003 (swap in under 1 minute). Likelihood High, criticality Minor. (2) A disclosure such as "not checked for nuts" may lead members to avoid swaps, or to read every unlabelled item as safe. Likelihood Medium, criticality Major if it suggests the original box was checked. (3) Showing real "checked" data would need allergen and handling facts that the prototype does not have (mock data, A-3). |
| Feasible in the prototype | **Partly.** Honest disclosure is feasible: wording placed next to the substitute choice that states what "farm-approved" covers (availability and the farm's swap rules) and what it does not (no allergen or cross-contact check). Showing what the farm *has* checked per item is not feasible honestly: there is no real handling data, and inventing it would break Constitution VII. |
| Assumptions | "Approved by the farm" means approved as a swap option (availability and value), not vetted for food safety. That is the V2 meaning (FR-010, Key Entities: "whether it is an approved substitute"). "What the farm has checked" is assumed to be nothing allergen-related in the prototype. Raj wants this disclosure at the swap screen, not only on a profile. Storing a member allergy flag (T3/Raj:23) is out of scope. |

### A4-CR-4 (Hank: the crew cannot read or tick the packing list)

| Item | Answer |
| --- | --- |
| Quality and softgoal | Accessibility and usability of the packing list (perceivable, operable). Proposed **SG-21** under SG-15 (packer verifies against the current list). |
| Obstacle | On a tablet in the shed, the packing list cannot be read or operated reliably. The ticked state shows only in a small native checkbox. Swap lines are marked with a small, low-emphasis tag. A packed box is told apart partly by a colored border. Gloved fingers miss the small targets. Packers skip lines or pack them twice, and a swap can miss the box. |
| Likelihood | **High.** It reproduces in V2 during normal use (`components/PackingView.tsx`, `styles.css`). The checkboxes are default size, about 13 px (`.check-list input` only sets a margin), well under WCAG 2.2 SC 2.5.8 (24 × 24 CSS px minimum) and far under SC 2.5.5 (44 × 44). List text is .9rem and the swap tag is .72rem (`.tag`) on a pale blue background. A ticked line has no style of its own: no strike-through and no "packed" text. The "Checked" card uses a green border (`.card-done`) plus a badge. Interview evidence that the conditions occur: Lucia needs the list to "work quickly in the packing shed, on a phone or tablet" (T3/Lucia:86, T3/Lucia:90); Hank uses devices "with muddy hands" and "dirty hands" (T1/Hank:26, T3/Hank-a:48). No interview mentions color-vision deficiency; the evidence for it is Hank's request. |
| Criticality | **Major** **[TEAM]**. The packing list is how SG-15 is verified. A packer who cannot see which lines are ticked, or cannot tick them, cannot confirm the box is correct, and Hank's stated result is a missed swap. Argument for Minor: the crew works around it by asking Hank, at a cost in time. We rate Major because the workaround depends on Hank being present. |
| Classification | **Change of intent.** V2 says nothing about readability or accessibility. FR-016 requires only that *"Packers MUST be able to check off each item and mark a box 'Checked' only when all items are checked"*, which V2 meets functionally. No requirement covers target size, contrast, use without color, or use with gloves. The matrix records shed tablet use only as an out-of-scope need (§2: "Phone or tablet use with unreliable internet in the packing shed … Not satisfied"). The intended behavior is new: the list must be usable by every crew member. |
| Affected artifacts | **Requirements:** FR-015, FR-016, US4; a new NFR plus success criterion (for example SC-008). Goal model: add SG-21. **Code:** `components/PackingView.tsx` (checklist markup, swap marker), `styles.css` (`.check-list`, `.tag`, `.card-done`, possibly color tokens). **Tests:** `domain/packing.test.ts` must stay green (logic unchanged); new automated accessibility check (axe or Lighthouse) plus a manual walkthrough with a tablet and gloves. **Matrix:** FR-015 and FR-016 rows; §2 "tablet in the packing shed" row. |
| Side effect | Larger targets and text make each card taller, so fewer member cards fit on one screen. Packers scroll more and may lose their place between boxes, which threatens packing speed (Lucia: "quick to use in the shed", T3/Lucia:90). Likelihood High, criticality Minor. Making the whole row the tap target also makes accidental ticks easier: a packer brushing a row ticks a line that is not packed. That threatens SG-15. Likelihood Medium, criticality Major, so the design needs an obvious undo. |
| Feasible in the prototype | **Yes.** Markup and CSS only; the domain logic is unchanged. It can be checked automatically (Lighthouse or axe accessibility audit, measured target sizes) and by hand (tablet walkthrough with gloves, color-blindness simulation in Chrome DevTools). |
| Assumptions | "Tablet" means a 10-inch tablet held at arm's length on the packing table. "Gloved fingers" means work gloves, so target size should aim for SC 2.5.5 (44 px), not only 2.5.8 (24 px). "Can't tell the colours apart" means common red-green deficiency, so no state may rely on color alone (WCAG 1.4.1). "Which lines are swaps" and "which are ticked" are the two states that must be distinguishable without color. Poor shed Wi-Fi (T1/Hank:26) is a separate, out-of-scope obstacle. |

## Step 1: Comparison of requests

| Pair | Relationship | Reason |
| --- | --- | --- |
| A4-CR-1 and A4-CR-2 | Independent | CR-1 is about the packing list keeping up with Lucia's decisions. CR-2 is about how changes are presented on the member page. They touch different screens, actors and code (`store.tsx`/`PackingView.tsx` vs `memberBox.ts`/`MemberView.tsx`). |
| A4-CR-1 and A4-CR-3 | Independent | CR-3 changes what the member is told when choosing a substitute; CR-1 changes when the crew sees the approved result. Neither needs the other. |
| A4-CR-1 and A4-CR-4 | Reinforcement | Both protect the same goal chain SG-11 → SG-14 → SG-15: an approved swap must reach the physical box. A live list does not help if the crew cannot read the swap line, and a readable list does not help if it is stale. CR-1's side effect (lines changing under a packer) also makes CR-4's requirement that changed and swap lines be visible without color more important. |
| A4-CR-2 and A4-CR-3 | Conflict | Both come from Raj and pull opposite ways on the member page. CR-2 asks for fewer, merged messages. CR-3 asks for an extra, prominent safety disclosure at the swap choice. Merging all notices into one summary could bury the allergen disclosure, and adding it adds to the clutter Raj complains about. **[TEAM]** proposed priority: CR-3, because safety (Major) outranks convenience (Minor) and Raj himself separates the nut allergy as "a safety constraint" from preferences (T1/Raj:52). |
| A4-CR-2 and A4-CR-4 | Independent | Different actors (member vs packer) and different views. They share a theme (clear change and swap markers) but not code, requirements or goals. |
| A4-CR-3 and A4-CR-4 | Independent | Different actors, screens and qualities (honest member information vs a packer's ability to read and tick lines). |

## Step 2: Ranking and selection

> **[TEAM]** This ranking is a draft for discussion. The group makes the final call.

| Rank | Request | Reason for the rank |
| --- | --- | --- |
| 1 | A4-CR-4 | High likelihood and Major criticality. A change of intent, so it is eligible. Fully feasible, and the affected artifacts are contained (`PackingView.tsx`, `styles.css`, FR-015/FR-016) with no change to domain logic. Measurable with WCAG 2.2 success criteria (1.4.1, 1.4.3, 1.4.11, 2.5.8/2.5.5), and V2 visibly fails them, so the baseline will show a real gap. Side effects (taller cards, accidental ticks) are known and can be bounded in the acceptance criteria. It reinforces CR-1. |
| 2 | A4-CR-1 | High and Major, with the same failure stakeholders already report (T1/Lucia:62). It is a **defect** against FR-015/US4, so it cannot be the selected change of intent (Step 2 rule). It should be fixed as a defect, without a spec change. **[TEAM]** decide whether that happens in this sprint or is recorded for V3. |
| 3 | A4-CR-3 | High and Major safety risk, but only **partly** feasible: the prototype has no real allergen or handling data, and inventing it would break Constitution VII. The most dangerous part, the "farm-approved" wording, can be reworded as an FR-022 fix. It conflicts with CR-2. |
| 4 | A4-CR-2 | High likelihood, Minor criticality, and a change of approach rather than of intent. It conflicts with CR-3, which takes priority. |

**Selected request:** A4-CR-4 (Hank: packing list readable and usable for every crew member). **[TEAM] confirm.**

**Why the team chose the selected request over each of the other requests:**

- **Over A4-CR-1:** CR-1 is a defect: V2 already promises approved swaps update the packing list (spec Input, US4, FR-015, SC-004), so fixing it needs no spec change, and the assignment requires a change of intent. CR-1 and CR-4 reinforce each other, so selecting CR-4 does not work against CR-1.
- **Over A4-CR-3:** both are change of intent with Major criticality. CR-3 can only be partly built honestly: real "what has been checked" information needs farm data the prototype does not have. Its most urgent part (wording that implies a check) can be handled as an FR-022 rewording. CR-4 can be fully built, measured objectively and checked for regressions.
- **Over A4-CR-2:** CR-2 is Minor, a change of approach rather than intent, and conflicts with CR-3.

**Conflicts between requests, and which request takes priority:** A4-CR-2 and A4-CR-3 conflict on the member page (fewer messages vs a new safety disclosure). Both stay in the goal model as SG-19 and SG-20, with the conflict marked. **CR-3 takes priority**: a missed allergen disclosure can harm a child (Major), while scattered change notes cost time (Minor). Raj ranks the allergy as a safety constraint (T1/Raj:52). Neither is implemented this sprint.

**Disagreement that remained:** **[TEAM]** to fill in from the group discussion. Likely points: whether CR-1 is a defect or a change of intent (A-7 reading); Major vs Minor for CR-4; whether CR-3's safety risk should outrank feasibility.
