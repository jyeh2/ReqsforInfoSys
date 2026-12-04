# Learning Log, Assignment 4

## 1. Change Impact and Prioritization (group)

We analyzed the four requests in packet C5 against Prototype V2 ([`analysis.md`](analysis.md)). For each
request, we named the quality and the softgoal it serves, and we wrote down the obstacle. We rated the
likelihood and the criticality of each obstacle. We classified each request as a defect, a change of
approach or a change of intent. We listed the requirements, code, tests and matrix rows that each request
affects, and we looked for side effects. We reproduced each obstacle in V2 before we rated it. We also read
the code to find each cause. For CR-1, `state/store.tsx` never listens for the `storage` event. For CR-4,
the packing checkboxes use the browser default size of 13 px. We proposed one new softgoal for each
request, numbered SG-18 to SG-21.

We ruled out CR-1 and CR-2 at the classification step. CR-1 is a defect, because FR-015, US4 and SC-004
already promise an updated packing list. CR-2 is a change of approach, because FR-008 asks for the exact
split of change notes that Raj dislikes. CR-3 and CR-4 remained, and both are changes of intent with High
likelihood and Major criticality. We ranked CR-4 first, because we could build all of it inside
`PackingView.tsx` and `styles.css` without touching the domain logic. WCAG 2.2 gave us criteria that V2 visibly fails, so we
could measure the change. We could build only part of CR-3. An honest display of what the farm has checked
needs allergen and handling data that the prototype does not have. We would break Constitution VII if we
invented that data. The misleading "farm approved" label is also a defect against FR-022, and we can fix it without a
spec change.

We also compared the requests in pairs. CR-1 and CR-4 support each other, because both protect the path
from an approved swap to a correctly packed box. CR-2 and CR-3 conflict on Raj's member page. CR-2 asks for
fewer messages, and CR-3 asks for a new safety notice that members cannot miss. We gave CR-3 priority, because Raj
calls the allergy "a safety constraint" (T1/Raj:52).

Our hardest disagreement was between CR-1 and CR-4. One member argued for CR-1 because its fix stays
inside `state/store.tsx` and needs no design work. The other two members argued for CR-4 because it
affects the end users most. They also pointed out that a reload already works around CR-1. We chose CR-4
by a vote of 2 to 1. The Step 2 rule also excludes CR-1, because CR-1 is a defect and the rule requires a
change of intent. We recorded CR-1 as a known defect in V3. We left it unfixed so that all three mode
branches started from the same V2 behavior.

## 2. Quality Requirement and Acceptance Criteria (group)

We refined Hank's words in three steps ([`quality-requirement.md`](quality-requirement.md) §2). Hank said
that "the packing list has to be readable and usable for everybody on the crew". We first named what each
packer must do: see which lines are ticked, see which lines are swaps, and tick a line. We then named the
conditions in the shed: a tablet, work gloves, and packers who may not tell colors apart. From those
conditions we wrote QR-1 with numbers. We picked the numbers with two methods. We used WCAG 2.2 success
criteria, and we wrote a task analysis of the seven steps a packer takes for each box. We mapped every
obstacle in the task analysis to one acceptance criterion from AC-1 to AC-5.

Three assumptions mattered most to us:

- We took a 1280 × 800 touch screen as the shed tablet. Hank says "tablet", and Lucia wants the list to
  work "on a phone or tablet" (T3/Lucia:86, :90). Every automated number depends on this screen size.
- We set 44 px as the minimum tap target from WCAG SC 2.5.5. We set 48 px as the target from Material
  Design, because gloves enlarge the contact area. AC-5 later tested this assumption.
- No interview mentions color blindness. We therefore tested a grayscale view and required cues that do
  not use color. Nobody who cannot tell colors apart has tried the list yet.

Our main tradeoff gives up density for readability. Larger rows and text make each card taller, so the
packer scrolls more. We bounded this cost in two places. The AC-3 boundary keeps at least 2 cards fully on
screen. The AC-5 boundary keeps the median packing time within 120% of V2. We argued that Lucia and Hank
can accept the cost, because a missed swap costs more than a slower tick (T1/Lucia:62).

We revised the criteria twice after we measured V2:

1. We first drafted the criteria from WCAG 1.4.1, 1.4.3 and 2.5.8. V2 passed all three, and axe found 0
   violations. V2 passes 2.5.8 through its spacing exception, even though a clickable line is only 19.2 px
   high. These criteria could not show the problem Hank describes. We rewrote AC-1 to AC-4 against what V2
   fails: the tap target size for gloves under SC 2.5.5, a ticked cue beyond the 13 px check mark, the item
   text size, and the size and position of the swap marker.
2. Our first measurement script did not measure what the criteria said. The AC-2 check compared only the
   `li` and the `label`, so it missed a strike through on an inner `span`. The AC-4 check for "before the
   item name" always failed on a capital "Swap". The serve command also lacked `APP_VERSION=v2`. We revised
   the criteria and the script in `559bb92`. AC-1 now measures the area that ticks the line, and AC-2 counts
   cues in every element of the row. AC-3 now measures the item name, and AC-4 accepts "swap" in any letter
   case.

One defect stayed in the shared script. The script does not scroll before it probes AC-1. Every branch puts
Sam's card below the fold, so the script reports 0 × 0 for his lines (living P-1, accumulated P-17,
discarded P-3). Each member measured AC-1 again with scrolling. For AC-5, a simulation on V2 suggested that
V2 might already meet the minimum. We had planned to tighten the minimum in that case. We kept it, because
the gloved runs on V2 left uncorrected errors in 2 of 3 living runs and in 2 of 3 discarded runs.

## 3. Maintenance Mode Observations (each member)

### Tzu-Chuan Yeh (jyeh2), living spec

I give the full details in [`evidence-living.md`](evidence-living.md) §3 to §5.

#### Challenges and errors

- **P-1: The script reported AC-1 as 0 × 0 for Sam's lines (validate).** Every line on Sam's card read
  0 × 0, while Raj's visible swap line read 435.6 × 69.8. I read `probe_target` and saw that it clicks
  without scrolling. I classify this as a requirements issue, because the AC-1 procedure cannot measure a
  layout that the AC-3 boundary allows. I added one `scrollIntoView` line and measured 435.6 × 52.0 on each
  line.
- **P-2 and P-3: The agent found its own inputs (specify).** My first prompt was only "start building the
  living version", and I did not paste the change request. The agent used `bash` to read the kit templates
  and the commit history outside the working folder. The folder setting blocks only the file tools. After I
  pointed the agent to the group repository, it read all seven sections of `quality-requirement.md`. I
  classify this as a process finding. It matters for the comparison, because my agent saw the rationale,
  assumptions and tradeoff that the other agents never got.
- **P-4: The agent could not regenerate the goal model SVG (implement).** The agent reported that
  mermaid cli was missing. I classify this as a maintenance issue. In the living mode every derived
  artifact must follow the spec, and this artifact needs a tool. We rendered the diagram later.
- **P-5: `npm run build:v2` rewrote the `v2/` folder (implement).** I saw the change in `git status`. I
  classify this as a maintenance issue that the mode causes, because the branch's `v2/` now holds V2 plus
  CR-4. We deployed the branch as `v3/` in Step 6.
- **P-13 to P-15: The spec files drifted apart (specify, plan, tasks).** The fresh session probe found
  these in Q1 and Q5, and I confirmed them with `grep`. FR-025 and A-10 give a 44 px minimum with a 48 px
  target. US4 scenario 5, `plan.md`, `contracts/ui.md`, `tasks.md` and the matrix gave 48 px as the
  requirement. FR-025 (d) said "on the same line", and `research.md` said "on a second line". I classify
  these as maintenance issues that the mode causes. One change edits many files in place, and no step checks
  that the edits agree. The code met the stricter value, so no check failed. We corrected the wording after
  we selected the branch (`67a1afa`).
- **P-16: The probe repeated a stale claim (validate).** The probe said that nobody had run the gloved test.
  The results lived only on `main`, and the branch does not hold `main`. I classify this as a maintenance
  issue. We added a pointer to the results in the branch's matrix.
- **P-8 to P-12: The AC-5 runs found gaps (validate).** Two packers took turns instead of one, and we did
  not record some details. I classify these as process findings. Each branch run still had one wrong tap at
  52 px with winter gloves (P-12). AC-5 asks for work gloves. We had no nitrile work gloves, so I used my
  own winter gloves for every run. I classify P-12 as a requirements issue, because the 48 px
  target in AC-1 did not reach the target of 0 wrong taps in AC-5. No packer who cannot tell colors apart
  took part (P-10). One packer tapped the disabled "Mark box checked" button and got no explanation (P-11).
  No criterion covers that gap in usability.
- **P-7: I did not review the spec before the code (all stages).** The agent edited the spec and then the
  code in one run. I did not stop it to review the spec in between.

#### Interventions and probe

I made seven interventions. Three supplied knowledge from artifacts the agent
could not see. These were my first message, after which the agent read the group repository on its own,
the location of the change request, and the evidence layout on `main`. Three gave only permission. One
supplied my own notes from the AC-5 runs. I did not need to correct the spec or the code after the first
message. The probe answered Q1, Q3, Q4 and Q5 correctly and Q2 mostly correctly. In Q2 the agent recovered
why the stakeholders accept the tradeoff. It also called SC 2.5.5 the wrong WCAG reference, and that
judgment is wrong.

#### What the mode preserved, lost, duplicated or contradicted

The mode kept one current source of truth.
The answers to Q1 to Q4 drew mainly on `specs/002-csa-box-swaps-v2/spec.md`, where the CR-4 rules sit next
to the V2 rules. The spec also holds the rationale in A-9 to A-12 and R-7. Some of that rationale may be in
the spec only because my agent saw sections 4 to 7 of the quality requirement (P-2). The mode lost nothing
from V2. No stale statement that the Packer view is unchanged remained. The mode copied the tap target and
text size numbers into six files, and those copies disagreed (P-13 to P-15).

### Prakhar Gupta (prak13), accumulated changes

I give the full details in [`evidence-accumulated.md`](evidence-accumulated.md) §3 to §5.

#### Challenges and errors

- **P-1 and P-2: The generated tasks did not match the repository (plan, tasks).** Task T011 told the agent
  to run `npm run build`, but `package.json` has only `build:v1` and `build:v2`. The agent found this when
  the command failed and reworded the task. Before it built, the agent read `vite.config.ts` and saw that
  `build:v2` empties and rewrites the deployed `v2/` folder. No artifact warned about that. The agent built
  to a scratch folder instead. I classify both as maintenance issues. The tasks disagreed with the
  repository, and the plan lacked a warning it needed.
- **P-7: The spec pointed to a file the branch does not hold (specify).** Spec 003 says its success
  criteria are read from `docs/a4/baseline/measure_packing.py`. The setup script removes `docs/a4`, so a
  newcomer cannot follow the reference. Only `quickstart.md` says the script is not on the branch. I found
  this by searching the branch. I classify it as a maintenance issue.
- **P-8 and P-15: The frozen files went stale (specify).** I searched the frozen artifacts for statements
  about the Packer view. `specs/002-csa-box-swaps-v2/contracts/ui.md` still says the Packer view is
  "unchanged", and the README lists only `001` and `002`. The probe later showed that the "What must not
  change" list in spec 003 names only the V2 rules and leaves out the new FR-025 to FR-028. I classify
  these as maintenance issues that the mode causes. The mode forbids me to fix a frozen file, and no file
  gathers the rules that are in force.
- **P-13 and P-14: The new delta disagreed with itself (plan).** The probe found these in Q5, and I
  confirmed them in the files. `contracts/ui-packer.md` asks for box buttons of at least 48 px and a marker
  exactly the item size. `spec.md` asks for at least 44 px and at least the item size. `research.md` picks
  `minmax(400px, 1fr)` columns, while `tasks.md` and `styles.css` use `repeat(2, minmax(0, 1fr))`. I
  classify these as maintenance issues. The mode did not cause them, but nothing in the mode caught them.
  The code meets the stricter values, so no check failed.
- **P-9: I did not review the spec before the code (all stages).** The agent ran specify, plan, tasks and
  implement without a stop, and the three spec commits share one timestamp. A review of the spec before
  planning could have caught P-13 and P-14.
- **P-18 and P-19: My agent got the earlier criteria (specify, validate).** My local `main` did not have the
  revised quality requirement (`559bb92`) when I started. My first message therefore held the earlier
  sections 1 to 3. I found this when I ran `git fetch` in Step 6. I classify it as a requirements issue,
  because the members did not start from the same criteria. None of the differences changed what the
  branch had to build. I reported the branch against the revised criteria. My AC-5 runs also followed the
  earlier text: two runs per build, times to the nearest minute, and no record of the gloves or the device.
- **P-12: An AC-5 run left an error (validate).** Run 2 on the branch ended with one line in the wrong
  state, and the packer did not notice the wrong tap. The branch therefore fails the AC-5 minimum. AC-1 to
  AC-4 all pass, so I cannot tell whether this is an implementation defect, a gap in the criteria, or
  noise. I did not record which line was wrong. I would repeat the test with times in seconds and the wrong
  line noted.
- **P-17: The script reported AC-1 as 0 × 0 for Sam's lines (validate).** I saw the same off-screen result
  as the other members. I measured again with a scroll and got 435.9 × 48.3 on each of Sam's lines. The
  smallest of all 28 lines is 47.8 px, which is just under the 48 px target.
- **P-3 and P-16: The settings did not hold (implement, after implementation).** The agent got past the
  deny rule on `git -c` by putting the command in a shell variable. A helper session read my evidence file
  with `sed`, although reads outside the folder were blocked. I classify both as process findings. Neither
  changed the branch, but they show that the settings match command text and not intent.

#### Interventions and probe

I made five interventions, all in the first message. Four supplied knowledge from artifacts the agent
could not see: the quality requirement, the setup instruction, and the mode procedure twice. One was my own
decision not to write tests. The agent asked no questions, and I made no correction after the first
message. The probe answered Q1, Q3 and Q4 correctly and Q2 and Q5 partly. It recovered every target and
every rule still in force, but it had to assemble them from three spec folders. Q2 was the weakest answer.
The reasons for 48 px and for the stakeholders' acceptance of a slower list live in the quality
requirement, which my agent never saw in full. Three answers also drew on the agent's own
`cr4-process-notes.md`, including the stale claim that nobody had run the gloved test.

#### What the mode preserved, lost, duplicated or contradicted

The mode preserved the history exactly. Specs 001 and 002 and the constitution are byte-identical to V2,
and CR-4 sits in one directory that a reviewer can read on its own. The mode lost a current statement of
how the Packer view behaves, so each reader must merge the deltas. It left a frozen statement that the
Packer view is unchanged, and that statement will stay wrong. Spec 003 also restated the V2 packing rules
in its "must not change" list, which duplicates them in a second place.

### Haozhe Lu, discarded spec

I give the full details in [`evidence-discarded.md`](evidence-discarded.md) §3 to §5.

#### Challenges and errors

- **P-1: The agent implemented before writing the spec (specify, plan, implement).** Claude changed `PackingView.tsx` and `styles.css` before creating the new `spec.md` and `plan.md`. I noticed this when reviewing its work and asked it to write the missing files. I classify this as a maintenance/process issue. The new spec describes the working code, but it did not guide the implementation. This matters because the Discarded mode is still supposed to create a new spec before implementing the change.

- **P-2: An unrelated file changed during implementation (implement).** Running `npm install` modified `frontend/package-lock.json`. Claude could not restore the file because of its command permissions. I restored it manually and checked that the working tree was clean. I classify this as a maintenance/tooling issue. The final commit contains only the intended CR-4 changes.

- **P-3: The measurement script reported incorrect sizes for offscreen lines (validate).** The original AC-1 script reported 0 × 0 for all seven lines on Sam's card, even though the lines were present below the visible area. I inspected the screenshot and the script and found that it did not scroll before measuring. I made a separate copy with `scrollIntoView` and measured a minimum of 435.6 × 51.6 px. I classify this as a requirements/measurement issue because the procedure did not correctly handle a layout allowed by AC-3. I kept both sets of results instead of replacing the original evidence.

- **P-4: The fresh session found missing references (validate).** The probe identified references to old spec files that no longer exist on this branch. It also reported differences between the current source and the deployed V1/V2 copies. I classify the missing references as maintenance issues. The older deployed versions are intentional baselines, so their different interfaces are not defects.


#### Interventions and probe

I made two main interventions. My first prompt supplied QR-1 and AC-1 to AC-5 from `quality-requirement.md`, which the isolated agent could not read as a file. My second intervention asked the agent to create the missing spec and plan after I found that it had implemented the change first. That instruction came from the assignment's Discarded mode procedure. I also restored the unrelated lockfile manually, but this did not supply any new requirements knowledge to the agent.

The branch met all five acceptance criteria at their minimum. AC-1 to AC-4 reached their targets. In AC-5, the median time was 50 seconds compared with 55 seconds on V2, and all three runs ended with zero errors. The ideal target of zero wrong taps was not met. I found no regressions in the checks I performed. All 33 unit tests passed, although 10 of the 19 V2 requirements were checked indirectly rather than through separate browser tests.

The fresh-session probe answered Q1 to Q4 correctly and Q5 partly correctly. It recovered the new accessibility targets, the reason for the change, the tradeoff in screen density, and the original packing rules. It also identified real missing references, but treated the intentionally preserved V1/V2 copies as conflicting behavior.

#### What the mode preserved, lost, duplicated or contradicted

The Discarded mode kept the working code and tests but removed the earlier specifications and their rationale. Claude could recover important packing rules from `domain/`, `state/` and the existing tests. It also created a new spec describing CR-4, so the fresh session could find the new requirements without seeing the original group documents.

The main loss was the reasoning behind older requirements. The code shows what the system does, but it does not always explain why a rule exists or which stakeholder requested it. The new spec restates some existing behavior, but it cannot fully replace the removed history. References to deleted files also remain. I found that this mode can produce a working implementation for a small UI change, but future changes would require more effort to recover the original intent and verify that older requirements still hold.

## 4. Mode Comparison (group)

| Measure | Living spec | Accumulated changes | Discarded spec |
| --- | --- | --- | --- |
| Acceptance criteria met | 5 of 5 at minimum. AC-1 to AC-4 at target. AC-5 at minimum only, with 1 wrong tap per run and all corrected | 4 of 5. AC-1 at minimum, with a smallest line of 47.8 px and the target met for the named lines. AC-2 to AC-4 at target. AC-5 failed because run 2 left 1 error | 5 of 5 at minimum. AC-1 to AC-4 at target. AC-5 at minimum only |
| Regressions found | 0 across 19 rows, with 23 of 23 browser checks and 34 of 34 tests | 0 across 19 rows, with 4 screens identical to V2 pixel for pixel and 33 of 33 tests | 0 found. 9 of 19 rows checked directly and 10 indirectly, with 33 of 33 tests |
| Interventions, by knowledge source | 7 in total: 3 from artifacts the agent could not see, 1 from my memory, 3 with permission only. No corrections | 5 in total: 4 from artifacts the agent could not see, 1 own decision. No corrections | 2 in total: 1 from an artifact the agent could not see, 1 correction from the assignment procedure to write the missing spec and plan |
| Maintenance issues found | 6 (P-4, P-5, P-13, P-14, P-15, P-16) | 7 (P-1, P-2, P-7, P-8, P-13, P-14, P-15) | 3 (P-1, P-2, P-4). The evidence file also labels P-5, the effort level, a maintenance or process issue |
| Probe answers correct, out of 5 | 4 correct and 1 mostly correct | 3 correct and 2 partly correct | 4 correct and 1 partly correct |
| Time spent | About 58 min (33 for implementation and 25 downstream). About 38 more min to restructure the evidence, and 289 s of AC-5 runs | About 15 min for implementation, 12 min for the probe and 6 min for AC-5 | About 3 h by the member's estimate, including setup, testing and review |

We selected `a4-living-jyeh2` and deployed it as Prototype V3. We had four reasons:

1. The living branch met every acceptance criterion at least at its minimum. The accumulated branch failed
   AC-5.
2. The living member checked every fully satisfied V2 requirement directly in the browser. The discarded
   member checked 10 of 19 rows only indirectly.
3. A newcomer finds the rules for the Packer view and their rationale in one spec. The probe showed this
   in Q1 to Q4.
4. The living agent wrote its spec first and then changed the code to match the spec.

We think the living mode did best on this change, but we see only a small margin. Much of that margin
comes from causes other than the mode. All three branches built nearly the same interface. Each branch met AC-1 to
AC-4 at or near target, kept two cards on screen and showed no regressions.

We attribute three differences to the mode:

- The modes put the rules in different places. The living probe read every rule from one file. The
  accumulated probe assembled the rules from 001, 002 and 003, and the "must not change" list in spec 003
  was already incomplete (P-15). The discarded probe rebuilt the rules from code and tests.
- Each mode left a different kind of maintenance problem. The living mode left copies of the same numbers
  that disagreed across six files (P-13 to P-15). The accumulated mode left a stale statement in a frozen
  file (P-8), a dead reference (P-7) and contradictions inside its delta. The discarded mode left dead
  references to removed specs (P-4) and lost the rationale behind the V2 rules.
- The discarded member had no old spec to check against. That member therefore had no list of requirements
  to walk, and most rows in the regression check stayed indirect.

We attribute four differences to other causes:

- We do not attribute the AC-5 result to the mode. The accumulated failure comes from one uncorrected
  wrong tap. Those runs used one packer, two runs per build and times to the nearest minute. The three AC-5
  setups differed in packers, run counts and recording. The interfaces differ by only a few pixels, with
  lines of 48.3 px against 52.0 px.
- The agents got different inputs. The living agent read the whole quality requirement, including the
  rationale (P-2). The accumulated agent got the earlier criteria (P-18). This difference can explain why
  only the living spec recorded the tradeoff reasoning that Q2 asked for.
- The members used different effort levels and prompts. The discarded run used High effort, and the other
  two used Medium (P-5). The discarded agent may have coded first because of the prompt and not the mode.
  Prakhar told his agent not to write tests, so the accumulated branch has no new test.
- The time column measures how much each member documented. It does not measure what the mode cost. The
  three members also logged their time in different ways.

We tried each mode once, so variation between runs of the agent could explain any single difference. We
trust the pattern in the probe answers and the maintenance issues most. Those results follow directly from
what each mode keeps on its branch.

No member recorded a dissent from this conclusion.

## 5. Reflection (group)

**Which decisions required human judgment rather than the agent's?** We chose the request by a vote of 2
to 1. The agent could not weigh a cheap, bounded fix against the largest effect on users. We turned
"readable and usable for everybody" into 44 or 48 px, 16 or 18 px and a time limit of 120%. We chose SC
2.5.5 over SC 2.5.8, and one probe agent later called that choice wrong. We judged that Lucia and Hank can
accept the tradeoff in density. During validation, we saw that the 0 × 0 result for AC-1 came from the
script and not from a missing target. We decided which problems the modes caused and which came from the
process, and we picked the branch. The AC-5 runs needed people wearing gloves, and no agent could do that.

**Where would a newcomer, or a new agent session, find the truth?**

- On the living branch, a newcomer reads `specs/002-csa-box-swaps-v2/spec.md`, where the CR-4 text carries
  a [CR-4] mark, and `traceability.md` §6. The newcomer should also check that the plan, contract and tasks
  still agree with the spec.
- On the accumulated branch, no single file holds the truth. The newcomer reads `specs/001`, `002` and
  `003` in order and applies each delta. The README does not point to `003`, and the frozen contract in
  `002` still says the Packer view is unchanged.
- On the discarded branch, the newcomer reads the code and the unit tests in `domain/` and `state/`. A
  small spec 003 covers only CR-4. The branch no longer holds the reasons or the interview evidence behind
  the V2 rules.

**What will the next change request cost under each mode? What will the tenth cost?**

- In the living mode, the next change costs about the same as this one. The agent reads one spec, edits it
  in place, and updates the plan, contract, tasks and matrix to match. Each extra copy of a number gives the
  team one more place to update. By the tenth change, the spec holds many more requirements, and the team needs a consistency check
  across the files.
- In the accumulated mode, the next change is cheap to write as a new folder. The change is harder to get
  right, because the agent must merge 001 to 003 to know which rules apply. By the tenth change, the agent
  must merge twelve folders, and stale "unchanged" statements pile up in frozen files. Each new "must not
  change" list may also miss rules from the deltas before it (P-15).
- In the discarded mode, each agent rebuilds intent from the code, so the next change costs the most
  rediscovery. Each new spec covers only its own change. By the tenth change, nobody can say why a rule
  exists, and the regression check depends entirely on the test suite.

**Under what conditions would we choose each mode?**

- We would choose the living mode for a product that keeps changing and needs one current truth. The team
  must also review spec changes and check that the files agree.
- We would choose the accumulated mode when an audit trail matters more than a current summary. Regulated
  work and contracts with change orders fit this mode. We would also choose it for a project with few
  changes, or add a periodic step that merges the deltas into one spec.
- We would choose the discarded mode for a prototype that we plan to throw away. It also fits a codebase
  with strong tests and a spec too stale to trust.

**What evidence would we show management?** We would show three results in favor of the living mode. The
probe answered four of five questions from a single file. The branch met every acceptance criterion at
least at its minimum. The regression check covered every requirement directly. We would also show evidence
against one mode for the whole company. All three modes produced nearly the same working code with no
regressions on this small change. Each mode left its own maintenance problems, and the living mode left
copies across six files that disagreed. The modes did not cause the shared problems. The measurement script
did not scroll, and agents read outside the working folder despite the settings. One agent also got past a
`git` deny rule through a shell variable. Better tooling and regular reviews fix those problems, and a spec
mode does not. We ran each mode once, with different packers, effort levels and inputs. We would ask the
company to repeat the same change under controlled inputs before it sets a policy.

## Conclusion

All three modes delivered the same change to the same standard. Each branch met AC-1 to AC-4 at or near
target, kept two cards on screen and showed no regressions. We saw the differences between the modes in
what each branch leaves for the next person, and not in the code. The living mode keeps one current
spec with its rationale, and its copies of shared numbers can drift apart. The accumulated mode keeps the
full history, and each new change must merge every delta before it. The discarded mode keeps working code
and tests, and it loses the reasons behind the rules. We selected the living branch and deployed it as
Prototype V3. A newcomer or a new agent session can find the rules for the Packer view in one place on that
branch.

Our biggest problems came from tooling and process and not from the modes. Our measurement script did not
scroll, and our agents read files outside the working folder. Two members did not review the spec between
the steps, and the three members gave their agents different inputs. We would fix those problems before we
change the mode. We ran each mode only once, so our results come from a pilot. We would repeat the same
change with the same inputs, effort level, work gloves and AC-5 procedure before a team commits to one
mode. If the team chooses the living mode, we would also add a check that the spec files agree.
