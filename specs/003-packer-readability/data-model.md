# Data Model: Packer List Readability (A4-CR-4)

**No data model change.** This feature changes presentation only.

| Entity (V2) | Change |
|---|---|
| Item, Member, BoxPlan, SwapRequest | None |
| MemberLine (`itemId`, `qty`, `swappedFrom?`) | None — `swappedFrom` is already set only for approved swaps (FR-015) and drives the new swap marker |
| `packingChecks[memberId]` (ticked item IDs) | None — drives the new "Packed" cue and strike-through |
| `packingMarked[memberId]` | None — "Mark box checked" / "Unmark box" rules unchanged (FR-016) |

Derived display state (not stored): a line is *ticked* when its `itemId` is in
`packingChecks[memberId]`; a line is a *swap line* when `swappedFrom` is set.
