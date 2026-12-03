# UI Contract Delta: Packer view (A4-CR-4)

Delta on `specs/002-csa-box-swaps-v2/contracts/ui.md` ("Packer: Packing (FR-015 to FR-017):
unchanged"). All other sections of that contract are unchanged. User-facing text never shows
requirement IDs (FR-022, unchanged).

## Packer: Packing — changed presentation (FR-025..FR-028)

Per member card (order of members and lines unchanged):

```text
┌ Raj ───────────────────────────────────────── [Checked] (when box checked) ┐
│ [☑] 1 bunch Carrots (struck through)                         ✓ Packed     │  ≥ 48 px tall, whole row toggles
│ [☐] 1 bunch Kale                                                          │  status slot reserved, empty
│ [☐] [Swap for Potatoes:] 2 lb Sweet potatoes                              │  marker before name, 18 px
│ …                                                                          │
│ [            Mark box checked / Unmark box            ]                    │  ≥ 48 px tall, full width
└────────────────────────────────────────────────────────────────────────────┘
```

| Element | Contract |
|---|---|
| Line | One `<label>` wrapping the checkbox; ≥ 44 × 44 CSS px (target 48 tall, full card width); tap anywhere toggles; one tap unticks |
| Item text | "<qty> <unit> <name>", ≥ 16 px (target 18 px) |
| Ticked cues | Text "✓ Packed" in reserved status slot + strike-through of item text; no color-only cue; contrast ≥ 4.5:1 |
| Swap marker | "Swap for <original item>:" before item text, font size = item text, only on approved swap lines |
| Box button | "Mark box checked" / "Unmark box"; ≥ 48 px tall; disabled until all lines ticked (FR-016 unchanged) |
| Layout | 2 cards per row at 1280 × 800; ≥ 2 cards fully visible without scrolling; no line moves when ticked |
| Unchanged | "Packing lists are available after the box is confirmed." notice; "Lists locked — packing has started" notice; "Checked" badge |
