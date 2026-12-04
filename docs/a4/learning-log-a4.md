# Learning Log, Assignment 4

## 1. Change Impact and Prioritization (group)

We analyzed the four requests in packet C5 against Prototype V2 ([`analysis.md`](analysis.md)). For each
request we named the quality and the softgoal it serves, wrote the obstacle, and rated likelihood and
criticality. We then classified it as a defect, a change of approach or a change of intent, listed the
affected requirements, code, tests and matrix rows, and looked for side effects. We reproduced each
obstacle in V2 before we rated it, and we read the code to find its cause. For example, `state/store.tsx`
never listens for the `storage` event (CR-1), and the packing checkboxes use the 13 px browser default
(CR-4). We proposed one new softgoal for each request (SG-18 to SG-21).

The classification removed two requests early. CR-1 (the open packing list goes stale) is a defect,
because FR-015, US4 and SC-004 already promise an updated list. CR-2 (changes shown in too many places) is a
change of approach, because FR-008 asks for exactly the split Raj dislikes. That left CR-3 and CR-4, both
changes of intent with High likelihood and Major criticality. We ranked CR-4 first for three reasons. We
could build all of it. It stays inside `PackingView.tsx` and `styles.css`, so the domain logic does not
change. And WCAG 2.2 makes it measurable, with a baseline that visibly fails. We could build CR-3 only in
part. An honest "what the farm has checked" display needs allergen and handling data that the prototype
does not have, and invented data would break Constitution VII. The most urgent part of CR-3, the
misleading "farm-approved" label, is also a defect against FR-022 and can be fixed without a spec change.

We also compared the requests in pairs. CR-1 and CR-4 reinforce each other, because both protect the chain
from an approved swap to a correctly packed box. CR-2 and CR-3 conflict on Raj's member page: one asks for
fewer messages, the other for a new, prominent safety notice. We gave CR-3 priority, because Raj calls the
allergy "a safety constraint" (T1/Raj:52).

The hardest disagreement was between CR-1 and CR-4. One member argued for CR-1 because its fix is small
and well bounded: it stays inside `state/store.tsx` and needs no design work. The other two members argued
for CR-4, because it affects the end users most, and because a reload already works around CR-1. We
resolved it by a 2 to 1 vote for CR-4. The classification also settled the question in the end: CR-1 is a
defect, and the Step 2 rule requires a change of intent. We recorded CR-1 as a known defect carried into
V3. We left it unfixed this sprint so that all three mode branches started from the same V2 behavior.

## 2. Quality Requirement and Acceptance Criteria (group)

We refined Hank's words in three steps ([`quality-requirement.md`](quality-requirement.md) §2). We started
from "the packing list has to be readable and usable for everybody on the crew". Next we named what each
packer must be able to do: see which lines are ticked and which are swaps, and tick a line. Then we named
the conditions: a tablet in the shed, gloves, and possibly no color vision. From that we wrote QR-1 with
numbers. We used two methods to pick the numbers: WCAG 2.2 success criteria, and a task analysis of the
seven steps a packer takes for each box. Every obstacle in the task analysis maps to one acceptance
criterion (AC-1 to AC-5).

The assumptions that mattered most:

- **The device.** We took 1280 × 800 touch as the shed tablet. Hank says "tablet", and Lucia wants the
  list to work "on a phone or tablet" (T3/Lucia:86, :90). Every automated number depends on this viewport.
- **Gloves.** We set 44 px as the minimum (WCAG SC 2.5.5) and 48 px as the target (Material Design 48 dp),
  because gloves enlarge the contact area. This is the assumption AC-5 later tested.
- **Color vision.** No interview mentions color blindness, so we used a grayscale view and required cues
  that do not depend on color. This assumption is still untested with a real color-blind packer.

The main trade-off was density for readability. Larger rows and text make the cards taller, so the packer
scrolls more. We bounded this loss in two places. The AC-3 boundary keeps at least 2 cards fully on
screen, and the AC-5 boundary keeps the median packing time within 120% of V2. We argued that Lucia and
Hank can accept the loss, because a missed swap costs more than a slower tick (T1/Lucia:62).

The baseline made us revise the criteria twice:

1. **Our first criteria were too weak.** We first drafted the criteria from WCAG 1.4.1, 1.4.3 and 2.5.8.
   The V2 baseline passed all three, and axe found 0 violations. 2.5.8 passes through its spacing
   exception, even though a line's clickable area is only 19.2 px high. These criteria could not show the
   problem Hank describes, so we rewrote AC-1 to AC-4 against what V2 actually fails: target size for
   gloves (SC 2.5.5), a ticked cue beyond the 13 px check mark, item text size, and the size and position
   of the swap marker.
2. **The measurement procedure did not measure what the criteria said.** Prakhar's run of the first
   script exposed this. AC-2 compared only the `li` and `label`, so it missed a strike-through on an inner
   span. AC-4's "before the item name" test always failed on a capital "Swap". The serve command lacked
   `APP_VERSION=v2`. We revised the criteria and the script in `559bb92`. AC-1 now measures the area that
   actually ticks the line, AC-2 counts cues in every element of the row, AC-3 measures the item name, and
   AC-4 accepts "swap" in any letter case.

One problem stayed in the shared script: it does not scroll before probing AC-1. Every branch puts Sam's
card below the fold, so the script reports 0 × 0 there (living P-1, accumulated P-17, discarded P-3). Each
member re-measured with scrolling. For AC-5, a simulation on V2 suggested that V2 might already meet the
minimum, so we had planned to tighten it. We kept the minimum, because the real gloved runs on V2 left
uncorrected errors in 2 of 3 runs (living) and in 2 of 3 runs (discarded).

## 3. Maintenance Mode Observations (each member)

### Tzu-Chuan Yeh (jyeh2), living spec

Full details are in [`evidence-living.md`](evidence-living.md) §3 to §5.

**Challenges and errors.**

- **P-1, AC-1 reported 0 × 0 for Sam's lines (validate).** I detected it because every line of Sam's
  card read 0 × 0, while Raj's visible swap line read 435.6 × 69.8. I then read `probe_target`, which
  clicks without scrolling. This is a requirements issue: the AC-1 procedure cannot measure a layout that
  the AC-3 boundary allows. I re-measured with one added `scrollIntoView` line and got 435.6 × 52.0 on
  each line.
- **P-2 and P-3, the agent's inputs (specify).** I did not paste the change request; my first prompt was
  only "start building the living version". The agent searched on its own. It used `bash` to read the
  `a4-kit` templates and the commit history outside the working folder; the folder restriction blocks
  only the file tools. After I pointed it to the group repository, it read all of `quality-requirement.md`
  (sections 1 to 7, not only 1 to 3). This is a process finding, not a spec problem. It matters for the
  comparison, because my agent saw the rationale, assumptions and trade-off that the other agents did not
  get.
- **P-4, the goal model SVG could not be regenerated (implement).** The agent reported that mermaid-cli
  was missing. This is a maintenance issue: in the living mode every derived artifact must follow the
  spec, and this one needs a tool. We rendered it later.
- **P-5, `npm run build:v2` rewrote `v2/` (implement).** I saw it in `git status`. This is a maintenance
  issue caused by the mode: the branch's `v2/` is now V2 plus CR-4. We resolved it in Step 6 by deploying
  the branch as `v3/`.
- **P-13 to P-15, the files drifted apart (specify, plan, tasks).** The fresh-session probe found these
  (Q1 and Q5), and I confirmed them with `grep`. FR-025 and A-10 say a 44 px minimum with a 48 px target,
  but US4 scenario 5, `plan.md`, `contracts/ui.md`, `tasks.md` and the matrix state 48 as the requirement.
  FR-025 (d) says "on the same line" where `research.md` says "on a second line". These are maintenance
  issues, and they come from the mode: one change edits many files in place, and nothing checks that the
  edits agree. The code met the stricter value, so nothing failed. We fixed the wording after the branch
  was selected (`67a1afa`).
- **P-16, a stale "not yet run" claim (validate).** The probe said the gloved test had not been run. The
  results lived only on `main`, which the branch does not hold. This is a maintenance issue. The fix was a
  pointer in the branch's matrix.
- **P-8 to P-12, AC-5 findings (validate).** Two packers took turns instead of one, and some details were
  not recorded. These are process findings. The branch still had one wrong tap per run at 52 px with
  nitrile-coated gloves (P-12). That is a requirements issue: the 48 px target in AC-1 did not achieve the
  0-wrong-tap target in AC-5. No color-blind packer took part (P-10). A packer tapped the disabled "Mark
  box checked" button and got no explanation (P-11). No criterion covers that usability gap.
- **P-7, no review before implementation.** The agent edited the spec, then the code, in one run. I did
  not review the spec in between.

**Interventions and probe.** I made seven interventions. Three supplied knowledge from artifacts the agent
could not see: my first message, after which the agent read the group repository on its own; where the
change request was; and the evidence layout from `main`. Three gave only permission. One supplied my own
AC-5 run notes. No correction to the spec or the code was needed after
the first message. On the probe, Q1, Q3, Q4 and Q5 were correct and Q2 was mostly correct. Q2 recovered
why the stakeholders accept the trade-off, but it wrongly called SC 2.5.5 the wrong WCAG reference.

**What the mode preserved, lost, duplicated or contradicted.** It preserved a single source of truth.
The answers to Q1 to Q4 drew mainly on `specs/002-csa-box-swaps-v2/spec.md`, with the CR-4 rules next to
the V2 rules, and the rationale (A-9 to A-12, R-7) was in the spec. Some of that rationale may be in the spec
only because my agent saw sections 4 to 7 (P-2). Nothing from V2 was lost, and no stale "Packer view
unchanged" statement remained. The mode duplicated the tap-target and text-size numbers across six files,
and left those copies in contradiction (P-13 to P-15).

### Prakhar Gupta (prak13), accumulated changes

Report every significant challenge or error you observed while the agent worked under your mode. No
minimum number applies. For each challenge or error, explain:

- What happened, and at which stage (specify, plan, implement, validate).
- How you detected the problem.
- Whether the problem was an implementation defect, a requirements issue or a maintenance issue, and why
  you think so.
- What you did in response.

A run with few problems, or with none, is a valid finding. In that case, describe the checks you ran to
look for problems and explain why you believe the mode handled this change well.

Then summarize your intervention notes and probe results. State what your mode preserved, and what your
mode lost, duplicated or left in contradiction.

### Haozhe Lu, discarded spec

Report every significant challenge or error you observed while the agent worked under your mode. No
minimum number applies. For each challenge or error, explain:

- What happened, and at which stage (specify, plan, implement, validate).
- How you detected the problem.
- Whether the problem was an implementation defect, a requirements issue or a maintenance issue, and why
  you think so.
- What you did in response.

A run with few problems, or with none, is a valid finding. In that case, describe the checks you ran to
look for problems and explain why you believe the mode handled this change well.

Then summarize your intervention notes and probe results. State what your mode preserved, and what your
mode lost, duplicated or left in contradiction.

## 4. Mode Comparison (group)

| Measure | Living spec | Accumulated changes | Discarded spec |
| --- | --- | --- | --- |
| Acceptance criteria met | 5 of 5 at minimum; AC-1 to AC-4 at target, AC-5 minimum only (1 wrong tap per run, all corrected) | 4 of 5; AC-1 at minimum (smallest line 47.8 px, target met for the named lines), AC-2 to AC-4 at target, AC-5 failed (run 2 left 1 error) | 5 of 5 at minimum; AC-1 to AC-4 at target, AC-5 minimum only |
| Regressions found | 0 (19 rows, 23 of 23 browser checks, 34 of 34 tests) | 0 (19 rows, 4 pixel-identical screens, 33 of 33 tests) | 0 found; 9 of 19 rows checked directly, 10 indirect; 33 of 33 tests |
| Interventions, by knowledge source | 7: 3 artifacts the agent could not see, 1 own memory, 3 permission only. No corrections | 5: 4 artifacts the agent could not see, 1 own decision. No corrections | 2: 1 artifact the agent could not see, 1 correction from the assignment procedure (write the missing spec and plan) |
| Maintenance issues found | 6 (P-4, P-5, P-13, P-14, P-15, P-16) | 7 (P-1, P-2, P-7, P-8, P-13, P-14, P-15) | 3 (P-1, P-2, P-4), plus P-5 (effort level), which the evidence file also labels a maintenance/process issue |
| Probe answers correct, out of 5 | 4 correct, 1 mostly correct | 3 correct, 2 partly correct | 4 correct, 1 partly correct |
| Time spent | About 58 min (33 implementation, 25 downstream), plus about 38 min restructuring the evidence and 289 s of AC-5 runs | About 15 min implementation, 12 min probe, 6 min AC-5 | About 3 h (member's estimate, including setup, testing and review) |

**Selected branch.** We selected `a4-living-jyeh2` and deployed it as Prototype V3. Four reasons:

1. It met every acceptance criterion at least at its minimum. The accumulated branch failed AC-5.
2. Its regression check verified every fully satisfied V2 requirement directly in the browser. The
   discarded check left 10 of 19 rows indirect.
3. A newcomer finds the whole truth about the Packer view in one spec, including the rationale. The
   probe showed this in Q1 to Q4.
4. Its spec was written before its code. The discarded agent wrote its spec after the code.

**Was one mode best?** On this change, the living mode did best, but the margin is small, and much of it
does not come from the mode. All three branches built nearly the same UI: AC-1 to AC-4 at target, the same
two-card trade-off, no regressions.

Differences we attribute to the mode:

- **Where the rules live.** The living probe read every rule from one file. The accumulated probe had to
  assemble rules from 001, 002 and 003, and the spec 003 "must not change" list was already incomplete
  (P-15). The discarded probe had to rebuild the rules from code and tests.
- **What kind of maintenance problem each mode leaves.** The living mode left copies of the same numbers
  that disagreed across six files (P-13 to P-15). The accumulated mode left a stale frozen statement
  (P-8), dead references (P-7), and contradictions inside its delta. The discarded mode left dead
  references to removed specs (P-4) and lost the rationale behind the V2 rules.
- **Regression checking.** Without the old spec, the discarded member had no list to walk, which is why
  most of its rows are indirect.

Differences we attribute to other causes:

- **AC-5.** The accumulated failure comes from a single uncorrected wrong tap in runs with one packer, two
  runs per build and times to the nearest minute. The three AC-5 setups differed in packer, run count and
  recording. The UIs differ by only a few pixels (48.3 against 52.0 px lines). We do not attribute the
  AC-5 result to the mode.
- **Inputs.** The living agent read the whole quality requirement, including the rationale (P-2). The
  accumulated agent got the earlier criteria (P-18). This can explain why only the living spec recorded the
  trade-off reasoning that Q2 asked for.
- **Effort and prompting.** The discarded run used High effort and the others Medium (P-5). The coded-first
  order in the discarded run may come from the prompt rather than the mode. Prakhar's "do not write any
  tests" explains why the accumulated branch has no new test.
- **Time.** The time column measures how much each member documented, not how much the mode cost.
  The three members also logged time differently.

With one run per mode, run-to-run variation in the agent could explain any single difference. The most
reliable finding is the pattern of the probe answers and the maintenance issues, because those follow
directly from what each mode keeps on the branch.

**Dissent.** None.

## 5. Reflection (group)

**Which decisions required human judgment rather than the agent's?**
Selecting the request required a vote (2 to 1), and the agent could not weigh a cheap, bounded fix against
the largest user impact. Turning "readable and usable for everybody" into 44/48 px, 16/18 px and a 20% time
limit also required our judgment. So did choosing SC 2.5.5 over 2.5.8. One probe agent even called that
choice wrong. We had to judge that the density trade-off was acceptable to Lucia and Hank. In validation,
we had to recognize the 0 × 0 AC-1 result as a script defect and not a missing target. We decided which
problems were mode effects and which were process noise. And we picked the branch. The AC-5 runs needed
people wearing gloves, which no agent could do.

**Where would a newcomer, or a new agent session, find the truth?**
- *Living:* in `specs/002-csa-box-swaps-v2/spec.md`, with CR-4 text marked [CR-4], and in `traceability.md`
  §6. A newcomer should check that the plan, contract and tasks still agree with the spec.
- *Accumulated:* in no single file. The newcomer has to read `specs/001`, `002` and `003` in order and
  apply each delta. The README does not point to `003`, and the frozen `002` contract still says the
  Packer view is unchanged.
- *Discarded:* in the code and the unit tests (`domain/`, `state/`), plus a small spec 003 that covers only
  CR-4. The reasons behind the V2 rules, and the interview evidence for them, are gone from the branch.

**What will the next change request cost under each mode? The tenth?**
- *Living:* the next change costs about the same as this one: read one spec, edit it in place, and update
  the plan, contract, tasks and matrix to match. The cost grows slowly. The risk grows with the number of
  copies: by the tenth change, the spec will hold many requirements, and a consistency check across files
  becomes necessary.
- *Accumulated:* the next change is cheap to write, because it is a new folder. It is more expensive to get
  right, because the agent has to merge 001 to 003 to know what is in force. By the tenth change, the agent
  must merge twelve folders, and stale "unchanged" statements pile up in frozen files. Each delta's
  "must not change" list risks missing the rules from the deltas before it (P-15).
- *Discarded:* the next change costs the most rediscovery, because each agent rebuilds intent from code.
  Each new spec covers only its own change. By the tenth change, nobody can say why a rule exists, and
  the regression check depends entirely on the test suite.

**Under what conditions would we choose each mode?**
- *Living:* a product that keeps evolving with one current truth that people and agents must find quickly,
  and a team that can review spec changes and check that the files stay consistent.
- *Accumulated:* when an audit trail matters more than a current summary, such as regulated work or
  contracts with change orders. Also with few changes, or a periodic step that merges the deltas into a
  living spec.
- *Discarded:* a throwaway prototype or a spike, a codebase with strong tests and a spec too stale to
  trust, or a small, contained change where the code is the only reliable truth.

**What evidence would we show management?**
For one mode, the living mode: the probe answered four of five questions from a single file, every
acceptance criterion was met at least at its minimum, and the regression check covered every requirement
directly. Against forcing one mode everywhere: all three modes produced nearly the same working code and
no regressions on this small change. Every mode also had its own maintenance problems, including in the
living mode, where copies across six files drifted apart. The shared problems were not mode effects: the
measurement script defect, agents reading outside the working folder despite the settings, and a `git`
deny rule bypassed through a shell variable. Tooling and review discipline fix those, not a spec mode. With
one run per mode and different packers, efforts and inputs, this is a pilot, not proof. We would ask for
the same change to be repeated under controlled inputs before setting a company-wide policy.

## Conclusion

All three modes delivered the same change to the same standard: AC-1 to AC-4 at or near target, the same
two-card trade-off, and no regressions. On a single, contained change, the mode did not decide whether the
code worked. It decided what the next person inherits. The living mode leaves one current spec with its
rationale, at the cost of copies that can drift apart. The accumulated mode keeps a complete history but no
current summary, so each change must merge every delta before it. The discarded mode keeps working code and
tests but loses the reasons behind the rules. We selected the living branch and deployed it as Prototype
V3, because a newcomer, or a new agent session, could find the whole truth about the Packer view in one
place.

The problems that hurt us most were not mode effects. A measurement script that did not scroll, agents that
read outside the working folder, unreviewed runs from specify to implement, and inputs that differed between
members all came from tooling and discipline. Those are what we would fix first. With one run per mode, this
is a pilot. Before choosing one mode for a team, we would repeat the same change under the same inputs,
effort level and AC-5 procedure, and add a consistency check across the spec files if the living mode is
chosen.
