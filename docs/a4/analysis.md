# Change request analysis (Steps 1 and 2)

We analyzed packet C5 against Prototype V2 (`v2` tag). Our sources are the V2 spec
[`specs/002-csa-box-swaps-v2/spec.md`](../../specs/002-csa-box-swaps-v2/spec.md), the goal model
[`docs/goalmodel/goal-model.md`](../goalmodel/goal-model.md) and the traceability matrix
[`docs/traceability.md`](../traceability.md).

> **Draft.** Items marked **[TEAM]** need a group decision. We read the code findings from the V2 source.
> We still need to reproduce each finding in the deployed V2 before we treat the likelihood ratings as final.

We propose four new softgoals for the goal model. The IDs continue after SG-17.

| ID | Softgoal | Parent | From |
| --- | --- | --- | --- |
| SG-18 | Open packing lists show Lucia's latest decisions (timeliness) | SG-14 | A4-CR-1 |
| SG-19 | A member finds all changes to the box in one list (usability) | SG-5 | A4-CR-2 |
| SG-20 | The swap screen does not mislead members about allergen checks (safety) | SG-10, Constitution VII | A4-CR-3 |
| SG-21 | Each crew member can read and use the packing list in the shed (accessibility) | SG-15 | A4-CR-4 |

## Step 1: Analysis of each request

### A4-CR-1 (Lucia: the open packing list shows the old item after a swap)

| Item | Answer |
| --- | --- |
| Quality and softgoal | The request concerns timeliness and consistency of data. It serves SG-14 ("an approved change must update the packing list", goal model §3). We propose SG-18 as a new softgoal under SG-14. |
| Obstacle | A packing list that is already open does not show a swap that Lucia approves afterward. The crew then packs from an old list that looks current. |
| Likelihood | **High.** We can reproduce the obstacle in V2 during normal use. We open the app in two windows, show Packing in one, and approve a swap as Lucia in the other. The Packing window keeps the old item until someone reloads it. The cause is in `state/store.tsx`. The store saves state to `localStorage` but never listens for the `storage` event. No other file in `frontend/src` listens for changes from another window. The interviews show that these conditions occur. Lucia approves swaps while the crew gets ready to pack (T3/Lucia:81). Stale printed lists already cause mistakes "a few times a month" (T1/Lucia:62, T1/Lucia:64). |
| Criticality | **Major.** The crew packs the original item when the obstacle occurs. The member then gets the wrong box, so SG-13 and SG-14 fail for that member. Lucia described this failure in T1/Lucia:62: "the original list was still in the crate, so the member got kale". |
| Classification | **Defect.** The V2 spec already promises this behavior. The spec input says *"approved swaps update the packing list; packers check each box against the current list."* US4 says *"Packers pack each box from the current list."* FR-015 requires a list *"consisting of the confirmed contents with that member's approved swaps applied"*. SC-004 requires that *"100% of approved swaps appear on that member's packing list."* An open list that hides an approved swap breaks these statements. **[TEAM]** A teammate could read the spec another way. Assumption A-7 says *"all roles use the same browser during a demo"*, and the spec gives no update time. A reader who takes "update" to mean "correct after a reload" would call this a change of intent. We keep the defect label because Lucia's "other window" runs in the same browser. Sync between devices, such as a crew tablet and Lucia's laptop, would be a change of intent. The spec puts that out of scope ("offline synchronization", "real authentication"). |
| Affected artifacts | **Requirements:** FR-015, FR-017, SC-004 and A-7. FR-017 applies because a list opened before packing starts must also show the lock. **Spec:** US4 scenarios 1 and 3. **Code:** `state/store.tsx` has no sync between windows. `components/PackingView.tsx` renders the list. **Tests:** `state/reducer.test.ts` stays as it is. We need a new test for a state change from another window. **Matrix:** the FR-015 row moves from "Fully satisfied" to "Partially satisfied". |
| Side effect | A list that updates while a packer ticks lines can change a line under the packer's hand. A ticked line could become a new item without anyone noticing. This threatens SG-15. We rate it Medium likelihood and Major criticality. The fix must show the update clearly and clear the tick on a changed line. The lock at packing start (FR-017) already controls swaps approved during packing. |
| Feasible in the prototype | **Yes.** The prototype can sync windows in one browser with the `storage` event or a `BroadcastChannel`. This needs no backend. Sync between devices is not feasible without a server. |
| Assumptions | Lucia's "other window" is another tab or window of the same browser on the same device. "Keep up" means the list updates within a few seconds without a reload. **[TEAM]** We would set that number in Step 3 if we selected this request. "What I decide" covers approvals, declines and box edits (FR-018). |

### A4-CR-2 (Raj: the box page shows changes in too many ways)

| Item | Answer |
| --- | --- |
| Quality and softgoal | The request concerns usability. Raj wants to find changes quickly and with little effort. We propose SG-19 under SG-5 as a refinement of SG-6 and SG-7. |
| Obstacle | The member box page shows changes in three places. A "Different from the first estimate" summary sits above the list. Markers sit on changed lines, and a "Your approved swap" tag marks swaps. The same change can appear twice. No single place lists all changes. Raj then misses a change or spends time cross checking. |
| Likelihood | **High.** We can reproduce it in V2. We publish the estimate, change an item, approve a swap for Raj and confirm the box. Raj's confirmed view then shows the summary block and the line markers together (`components/MemberView.tsx`, lines 82 to 121). The summary lists the estimate change. It does not list the swap, because `confirmedVsEstimate` in `domain/memberBox.ts` compares only the farm's box plan. The swap appears only as a tag on its line. |
| Criticality | **Minor.** Raj still finds each change, and SC-007 passes in a walkthrough. The cost is time and doubt. Raj says "I end up reading the same change again". The rating would become Major only if the page left out a change. **[TEAM]** We need to confirm that no state hides a change. |
| Classification | **Change of approach.** V2 has no defect here and works as specified. The intent stays the same: members can identify each change (SG-6, SG-7, SC-007). The V2 spec requires the split that Raj dislikes. FR-008 says *"After confirmation, the member view MUST show (a) a separate summary titled 'Different from the first estimate' … and (b) markers for changes made after confirmation. A member's approved swap MUST always be marked 'Your approved swap'."* Clarification Q1 records the same choice. Raj asks for a different way to meet the same intent. The wording of FR-008 would still have to change. |
| Affected artifacts | **Requirements:** FR-008, SC-007 and Clarifications Q1 and Q2. **Spec:** US2 scenarios 4 to 7. **Code:** `domain/memberBox.ts` (`estimateChanges`, `confirmedVsEstimate`, `laterChanges`) and `components/MemberView.tsx`. **Tests:** `domain/memberBox.test.ts`. **Matrix:** the FR-006 and FR-008 row in §5. |
| Side effect | One merged list can lose why or when each change happened. Raj asked to know "what was replaced, why" (T3/Raj:96). The spec also keeps the estimate and the confirmed box apart in R-1. R-1 says *"merging them hides the difference members rely on."* This threatens SG-6. We rate it Medium likelihood and Minor criticality. |
| Feasible in the prototype | **Yes.** The change affects only presentation. The domain functions already compute each difference. |
| Assumptions | "What you first told me" means the first published estimate. FR-008 already uses that estimate as its baseline. "All together" means one list on the box page. It does not mean a notification, and the spec puts notifications out of scope. Raj's own approved swaps count as differences. |

### A4-CR-3 (Raj: "farm-approved" substitutes read as checked for nuts)

| Item | Answer |
| --- | --- |
| Quality and softgoal | The request concerns safety and honest claims. It ties to SG-10 (approved substitutes) and to Constitution VII (Honest Claims). We propose SG-20 as a new softgoal. |
| Obstacle | The swap screen labels substitutes "farm-approved" at the moment of choice. The screen says nothing about allergens there. A parent reads "approved" as "checked for nuts". The parent then picks food that nobody checked for nuts or cross contact. |
| Likelihood | **High.** The label appears each time a member requests a swap. `components/MemberView.tsx:141` renders it as *"With (farm-approved)"*. The only disclaimer is a small banner at the top of the page (`components/Header.tsx:32`, font size .8rem). The banner sits far from the selector. Raj has this exact risk and already made the mistake. The interviews record his child's nut allergy and his worry about cross contact (T2/Raj:38, T2/Raj:41, T3/Raj:9, T3/Raj:13). |
| Criticality | **Major.** Raj's goal is a safe and informed choice for his child. He cannot reach that goal when the obstacle occurs. He believes the farm made a check that it never made. The possible harm is an allergic reaction. |
| Classification | **Change of intent.** The request may also contain a defect **[TEAM]**. The new intent is that the swap screen states what the farm has and has not checked. No V2 requirement asks for that disclosure. The spec lists *"allergen/cross-contact guarantees"* under Out of Scope. FR-022 only forbids claims. It says the prototype *"MUST NOT state or imply allergen, cross-contact or food-safety guarantees"*. Constitution VII says the prototype *"MUST NOT present mock data as guaranteeing allergen … properties"*. The group must decide whether "farm-approved" implies a check. If it does, V2 breaks FR-022. We can fix that part by rewording the label, with no spec change. The matrix currently marks FR-022 "Fully satisfied". |
| Affected artifacts | **Requirements:** FR-010, FR-022, the Out of Scope list and Constitution VII. The goal model §1 note also applies ("do not describe V1 as safety-certified"). **Code:** `components/MemberView.tsx` holds the swap form label and options. `components/Header.tsx` holds the banner. `data/mockWeek.ts` and `domain/types.ts` have no allergen or handling fields. `domain/swaps.ts` builds the options in `substituteOptions`. **Tests:** `domain/swaps.test.ts`. **Matrix:** the FR-022 row and the §2 row "Allergen / cross-contact information". |
| Side effect | A disclosure beside each swap adds text to the member page. That text works against CR-2 and against SC-003 (a swap in under 1 minute). We rate this High likelihood and Minor criticality. A notice such as "not checked for nuts" could also lead members to read unlabelled items as safe. We rate that Medium likelihood. It becomes Major if members believe the farm checked the original box. A display of what the farm has checked would need allergen and handling facts. The prototype has only mock data (A-3). |
| Feasible in the prototype | **Partly.** The prototype can show an honest notice next to the substitute choice. The notice would say what "farm-approved" covers: availability and the farm's swap rules. It would also say that nobody checked the items for allergens or cross contact. The prototype cannot honestly show what the farm has checked for each item. It has no handling data, and invented data would break Constitution VII. |
| Assumptions | We assume "approved by the farm" means approved as a swap option for availability and value. It does not mean a food safety check. V2 uses that meaning in FR-010 and in Key Entities ("whether it is an approved substitute"). We assume the farm has checked nothing about allergens in the prototype. Raj wants the notice on the swap screen and not only on a profile page. A stored allergy flag for each member (T3/Raj:23) stays out of scope. |

### A4-CR-4 (Hank: the crew cannot read or tick the packing list)

| Item | Answer |
| --- | --- |
| Quality and softgoal | The request concerns accessibility and usability of the packing list. It serves SG-15, where the packer checks each box against the current list. We propose SG-21 as a new softgoal under SG-15. |
| Obstacle | Packers cannot read or operate the packing list reliably on a tablet in the shed. A small native checkbox is the only sign that a line is ticked. A small, pale tag marks swap lines. A green border helps show a finished box. Gloved fingers miss the small targets. Packers then skip lines or pack them twice, and a swap can miss the box. |
| Likelihood | **High.** We can reproduce it in V2 during normal use (`components/PackingView.tsx`, `styles.css`). The checkboxes use the browser default size of about 13 px. The `.check-list input` rule only sets a margin. WCAG 2.2 SC 2.5.8 asks for at least 24 × 24 CSS px, and SC 2.5.5 asks for 44 × 44. List text is .9rem. The swap tag is .72rem (`.tag`) on a pale blue background. A ticked line gets no style of its own, such as a strike through or a "packed" label. A finished card gets a green border (`.card-done`) and a "Checked" badge. Lucia needs the list to "work quickly in the packing shed, on a phone or tablet" (T3/Lucia:86, T3/Lucia:90). Hank uses devices "with muddy hands" and "dirty hands" (T1/Hank:26, T3/Hank-a:48). No interview mentions color blindness. Hank's request is our only evidence for it. |
| Criticality | **Major** **[TEAM]**. The packing list is how the crew satisfies SG-15. A packer who cannot see or tick lines cannot confirm that the box is right. Hank says the result is a missed swap. A teammate could argue for Minor, because the crew asks Hank and loses only time. We chose Major because that workaround needs Hank in the shed. |
| Classification | **Change of intent.** V2 says nothing about readability or accessibility. FR-016 requires only that *"Packers MUST be able to check off each item and mark a box 'Checked' only when all items are checked"*. V2 meets that requirement. No requirement covers target size, contrast, use without color or use with gloves. The matrix lists tablet use in the shed as a need outside the sprint scope (§2, "Not satisfied"). The list must now work for each crew member, and that intent is new. |
| Affected artifacts | **Requirements:** FR-015, FR-016 and US4. We also need a new quality requirement and a success criterion such as SC-008. **Goal model:** we add SG-21. **Code:** `components/PackingView.tsx` holds the checklist markup and the swap marker. `styles.css` holds `.check-list`, `.tag`, `.card-done` and possibly the color tokens. **Tests:** `domain/packing.test.ts` must still pass, because the packing logic stays the same. We need a new automated accessibility check (axe or Lighthouse). We also need a manual tablet walkthrough with gloves. **Matrix:** the FR-015 and FR-016 rows and the §2 row about the tablet in the shed. |
| Side effect | Larger targets and text make each card taller. Fewer member cards then fit on one screen, and packers scroll more. Packers may lose their place between boxes, and packing slows down. Lucia wants the list "quick to use in the shed" (T3/Lucia:90). We rate this High likelihood and Minor criticality. A full row tap target also makes accidental ticks easier. A packer could brush a row and tick a line that nobody packed. This threatens SG-15. We rate it Medium likelihood and Major criticality, so the design needs a clear undo. |
| Feasible in the prototype | **Yes.** The change touches only markup and CSS, and the domain logic stays the same. We can check it automatically with a Lighthouse or axe audit and measured target sizes. We can also check it by hand with a gloved tablet walkthrough and the color blindness simulation in Chrome DevTools. |
| Assumptions | We assume "tablet" means a 10 inch tablet held at arm's length on the packing table. We assume "gloved fingers" means work gloves. The target size should therefore aim for SC 2.5.5 (44 px) and not stop at SC 2.5.8 (24 px). We assume "can't tell the colours apart" means the common red and green deficiency. No state may therefore rely on color alone (WCAG 1.4.1). Packers must tell ticked lines from unticked lines without color. They must also tell swap lines from normal lines without color. Poor shed Wi-Fi (T1/Hank:26) is a separate obstacle, and it stays out of scope. |

## Step 1: Comparison of requests

| Pair | Relationship | Reason |
| --- | --- | --- |
| A4-CR-1 and A4-CR-2 | Independent | CR-1 concerns how fast the packing list shows Lucia's decisions. CR-2 concerns how the member page presents changes. The two requests touch different screens, users and code. |
| A4-CR-1 and A4-CR-3 | Independent | CR-3 changes what a member reads while choosing a substitute. CR-1 changes when the crew sees the approved result. Neither request needs the other. |
| A4-CR-1 and A4-CR-4 | Reinforcement | Both requests protect the chain SG-11 → SG-14 → SG-15, so that an approved swap reaches the box. A live list does not help a crew that cannot read the swap line. A readable list does not help when it is stale. CR-1 can also change lines while a packer works, so CR-4's marks for changed and swap lines matter more. |
| A4-CR-2 and A4-CR-3 | Conflict | Raj makes both requests, and they pull the member page in opposite directions. CR-2 asks for fewer messages in one place. CR-3 asks for a new and prominent safety notice at the swap choice. One merged summary could bury the allergen notice. The notice would also add to the clutter Raj describes. **[TEAM]** We propose that CR-3 takes priority. Raj calls the nut allergy "a safety constraint" and treats it apart from preferences (T1/Raj:52). |
| A4-CR-2 and A4-CR-4 | Independent | CR-2 concerns the member page. CR-4 concerns the packing view that the crew uses. The two requests share no code, requirement or goal. |
| A4-CR-3 and A4-CR-4 | Independent | CR-3 concerns honest information for members. CR-4 concerns whether packers can read and tick lines. The requests use different screens and serve different users. |

## Step 2: Ranking and selection

> **[TEAM]** This ranking is a draft for discussion. The group makes the final call.

| Rank | Request | Reason for the rank |
| --- | --- | --- |
| 1 | A4-CR-4 | We rate it High likelihood and Major criticality. It is a change of intent, so we can select it. We can build all of it, and the change stays inside `PackingView.tsx`, `styles.css`, FR-015 and FR-016. The domain logic stays the same. WCAG 2.2 criteria (1.4.1, 1.4.3, 1.4.11, 2.5.8 and 2.5.5) make it measurable. V2 visibly fails them, so the baseline will show a gap. We can bound the side effects in the acceptance criteria. CR-4 also supports CR-1. |
| 2 | A4-CR-1 | We rate it High likelihood and Major criticality. Stakeholders already report the same failure (T1/Lucia:62). It is a defect against FR-015 and US4. The Step 2 rule requires a change of intent, so we cannot select it. We should fix it as a defect without a spec change. **[TEAM]** We still need to decide whether that fix happens this sprint or waits for V3. |
| 3 | A4-CR-3 | We rate it High likelihood and Major criticality for safety. We can build only part of it honestly. The prototype has no allergen or handling data, and invented data would break Constitution VII. We can reword the "farm-approved" label as an FR-022 fix. CR-3 also conflicts with CR-2. |
| 4 | A4-CR-2 | We rate it High likelihood and Minor criticality. It is a change of approach and not a change of intent. It conflicts with CR-3, and CR-3 takes priority. |

**Selected request:** A4-CR-4. Hank asks for a packing list that each crew member can read and use. **[TEAM]** The group still needs to confirm this choice.

**Why the team chose the selected request over each of the other requests:**

- **Over A4-CR-1:** CR-1 is a defect. V2 already promises that approved swaps update the packing list (spec input, US4, FR-015, SC-004). Its fix needs no spec change, and the assignment requires a change of intent. CR-1 and CR-4 also support each other, so our choice of CR-4 does not hurt CR-1.
- **Over A4-CR-3:** Both requests are changes of intent with Major criticality. We can build only part of CR-3 honestly. A display of what the farm checked would need farm data that the prototype lacks. We can handle the most urgent part, the misleading label, with an FR-022 rewording. We can build all of CR-4, measure it with objective checks and test it for regressions.
- **Over A4-CR-2:** CR-2 has Minor criticality. It is a change of approach, and it conflicts with CR-3.

**Conflicts between requests, and which request takes priority:** CR-2 and CR-3 conflict on the member page. CR-2 asks for fewer messages, and CR-3 asks for a new safety notice. We keep both in the goal model as SG-19 and SG-20 and mark the conflict there. **CR-3 takes priority.** A missed allergen notice can harm a child, and we rate that Major. Scattered change notes cost time, and we rate that Minor. Raj himself calls the allergy a safety constraint (T1/Raj:52). We implement neither request this sprint.

**Disagreement that remained:** **[TEAM]** The group fills this in after the discussion. Likely topics are the CR-1 classification under A-7, the CR-4 rating, and the weight of CR-3's safety risk against its feasibility.
