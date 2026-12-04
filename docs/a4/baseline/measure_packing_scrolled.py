"""Measure the packing list for the A4 CR-4 acceptance criteria (AC-1 to AC-4).

Setup (once):
    pip install playwright
    playwright install chromium        # or set CHROME=/path/to/chrome to use an installed Chrome

Usage (needs internet, because the axe audit loads from a CDN):
    python3 docs/a4/baseline/measure_packing.py <app url> <output folder>

Examples:
    python3 docs/a4/baseline/measure_packing.py https://jyeh2.github.io/ReqsforInfoSys/v2/ docs/a4/baseline/v2
    python3 docs/a4/baseline/measure_packing.py http://localhost:5173/ReqsforInfoSys/v2/ out/my-branch

The script uses a 1280 x 800 touch viewport (a 10 inch tablet in landscape). It resets the demo,
publishes the box as Lucia, requests Potatoes -> Sweet potatoes as Raj, approves and confirms as
Lucia, then opens the Packer view. It ticks Raj's first three lines (Raj's box stays open), ticks
every line of Mei's box and marks Mei's box checked. It then measures the packing list and writes:

    measurements.json    raw numbers for each card and line
    summary.txt          the values that AC-1 to AC-4 use
    packing.png          screenshot of the packer view
    packing-gray.png     the same view in grayscale

The script finds elements by role and text, not by CSS class, so it still works when a branch
changes the packing list markup.

AC-1 measures the tap target by clicking. For each line of Sam's card and for Raj's swap line, it
starts at the centre of the tick control and moves up, down, left and right in a binary search. It
finds how far a click still toggles that line and no other line. The click uses a mouse, so the
browser's touch adjustment does not enlarge the target.
"""
import json
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AXE = "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js"
ITEM_NAMES = ["Sweet potatoes", "Heirloom tomatoes", "Winter squash", "Salad mix", "Carrots", "Kale",
              "Potatoes", "Garlic", "Apples", "Beets", "Spinach", "Leeks"]
SWAP_ORIGINAL, SWAP_SUBSTITUTE = "Potatoes", "Sweet potatoes"
# Cues that only change color or brightness do not count for AC-2.
COLOR_PROPS = {"color", "backgroundColor", "opacity", "borderLeftColor", "borderTopColor", "outlineColor", "filter"}

HELPERS = r"""
window.__a4 = (() => {
  const boxes = () => [...document.querySelectorAll('input[type=checkbox], [role=checkbox]')];
  const isChecked = (cb) => cb.matches('input') ? cb.checked : cb.getAttribute('aria-checked') === 'true';
  const cardOf = (el) => { let p = el.parentElement; while (p && !p.querySelector(':scope > h3, :scope > * > h3')) p = p.parentElement; return p; };
  const cardName = (el) => { const c = cardOf(el); return c ? c.querySelector('h3').innerText.trim() : null; };
  const rowOf = (cb) => cb.closest('li') || cb.closest('label') || cb;
  return {boxes, isChecked, cardOf, cardName, rowOf};
})();
"""

MEASURE = r"""
(args) => {
  const {ITEM_NAMES, SUB, ORIG} = args;
  const {boxes, isChecked, cardOf, cardName, rowOf} = window.__a4;
  const rect = (el) => { const b = el.getBoundingClientRect(); return {x: b.left, y: b.top, w: b.width, h: b.height, r: b.right, b: b.bottom}; };
  const round = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, typeof v === 'number' ? +v.toFixed(1) : v]));
  const visible = (el) => { const b = el.getBoundingClientRect(); const s = getComputedStyle(el); return b.width > 2 && b.height > 2 && s.visibility !== 'hidden' && s.display !== 'none' && s.clipPath === 'none' && s.clip === 'auto'; };
  const PROPS = ['color', 'backgroundColor', 'opacity', 'filter', 'textDecorationLine', 'fontWeight', 'fontStyle',
                 'borderLeftWidth', 'borderLeftStyle', 'borderLeftColor', 'borderTopWidth', 'outlineStyle', 'outlineColor'];
  // Style of the row and every element inside it, plus ::before and ::after content.
  const styleTree = (row) => [row, ...row.querySelectorAll('*')].filter((e) => !e.matches('input')).map((e) => {
    const s = getComputedStyle(e);
    const o = Object.fromEntries(PROPS.map((k) => [k, s[k]]));
    o.before = getComputedStyle(e, '::before').content;
    o.after = getComputedStyle(e, '::after').content;
    o.tag = e.tagName;
    return o;
  });
  // The text node that holds the item name, and its font size and position.
  const itemName = (row) => {
    const walker = document.createTreeWalker(row, NodeFilter.SHOW_TEXT);
    let best = null;
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      for (const name of ITEM_NAMES) {
        const i = n.textContent.indexOf(name);
        if (i < 0) continue;
        const el = n.parentElement;
        if (/swap/i.test(el.closest('*').textContent) && name === ORIG && n.textContent.includes(ORIG) && !n.textContent.includes(SUB)) continue;
        if (!best || name.length > best.name.length) {
          const range = document.createRange(); range.setStart(n, i); range.setEnd(n, i + name.length);
          best = {name, fontPx: parseFloat(getComputedStyle(el).fontSize), rect: rect(range)};
        }
      }
    }
    return best;
  };
  // The visible element whose own text contains "swap", with the largest area.
  const swapMarker = (row) => {
    let best = null;
    for (const el of [row, ...row.querySelectorAll('*')]) {
      const own = [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join('')
                + (getComputedStyle(el, '::before').content || '') + (getComputedStyle(el, '::after').content || '');
      if (!/swap/i.test(own) || !visible(el)) continue;
      const r = rect(el);
      if (!best || r.w * r.h > best.r.w * best.r.h) best = {el, r};
    }
    return best;
  };

  const cards = new Map();
  for (const cb of boxes()) {
    const card = cardOf(cb);
    if (!card) continue;
    const name = cardName(cb);
    const row = rowOf(cb);
    const text = row.innerText.replace(/\s+/g, ' ').trim();
    const item = itemName(row);
    const m = swapMarker(row);
    let swap = null;
    if (m) {
      // The marker plus nearby text that names the replaced item, for example "swap for Potatoes".
      const markerText = (m.el === row ? text : m.el.innerText.replace(/\s+/g, ' ').trim());
      const subRect = item && item.name === SUB ? item.rect : null;
      const before = subRect ? (m.r.b <= subRect.y + 2 || (Math.abs(m.r.y - subRect.y) < subRect.h && m.r.r <= subRect.x + 2)) : null;
      swap = {text: markerText, fontPx: parseFloat(getComputedStyle(m.el).fontSize), beforeItemName: before,
              namesReplacedItem: new RegExp(`(?<!Sweet )${ORIG}`).test(text.replace(SUB, '')),
              markerRect: round(m.r)};
    }
    if (!cards.has(name)) cards.set(name, {card, lines: []});
    cards.get(name).lines.push({text, checked: isChecked(cb), control: round(rect(cb)), item: item ? {name: item.name, fontPx: item.fontPx} : null,
                                isSwapLine: !!(item && item.name === SUB), swap, styles: styleTree(row)});
  }

  const out = {viewport: {w: innerWidth, h: innerHeight}, cards: []};
  for (const [name, {card, lines}] of cards) {
    const buttons = [...card.querySelectorAll('button')].filter(visible).map((b) => ({text: b.innerText.trim(), ...round(rect(b))}));
    const cr = rect(card);
    const done = /\bunmark\b/i.test(card.innerText);
    out.cards.push({name, boxMarkedChecked: done, height: +cr.h.toFixed(1), fullyVisible: cr.y >= 0 && cr.b <= innerHeight, buttons, lines});
  }
  return out;
}
"""


def states(page):
    return page.evaluate("() => window.__a4.boxes().map(window.__a4.isChecked)")


def probe_target(page, index):
    """Return (width, height) of the region around control `index` where a click toggles only that line."""
    box = page.evaluate(
        "(i) => { const b = window.__a4.boxes()[i].getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }",
        index,
    )
    cx, cy = box

    def toggles_only(x, y):
        before = states(page)
        page.mouse.click(x, y)
        after = states(page)
        changed = [i for i, (a, b) in enumerate(zip(before, after)) if a != b]
        for i in changed:  # restore
            page.evaluate("(i) => window.__a4.boxes()[i].click()", i)
        return changed == [index]

    if not toggles_only(cx, cy):
        return 0.0, 0.0

    def extent(dx, dy, limit):
        lo, hi = 0.0, float(limit)
        if toggles_only(cx + dx * hi, cy + dy * hi):
            return hi
        while hi - lo > 0.5:
            mid = (lo + hi) / 2
            if toggles_only(cx + dx * mid, cy + dy * mid):
                lo = mid
            else:
                hi = mid
        return lo

    w = extent(-1, 0, 300) + extent(1, 0, 600)
    h = extent(0, -1, 120) + extent(0, 1, 120)
    return round(w, 1), round(h, 1)


def summarize(d):
    cards = d["cards"]
    lines = [l for c in cards for l in c["lines"]]
    buttons = [b for c in cards for b in c["buttons"]]
    s = [f"viewport {d['viewport']}",
         f"member cards fully visible without scrolling: {sum(c['fullyVisible'] for c in cards)} of {len(cards)}", ""]

    s.append("AC-1 tap target (CSS px)")
    probes = d["probes"]
    s.append(f"  tick control alone: min {min(l['control']['w'] for l in lines)} x {min(l['control']['h'] for l in lines)}")
    s.append(f"  clickable area of a line (probed, {len(probes)} lines): min width {min(p['w'] for p in probes)}, min height {min(p['h'] for p in probes)}")
    for p in probes:
        s.append(f"    {p['card']}: {p['text'][:40]!r} -> {p['w']} x {p['h']}")
    s.append(f"  box buttons: min width {min(b['w'] for b in buttons)}, min height {min(b['h'] for b in buttons)}")
    s.append("")

    s.append("AC-2 cue on each ticked line, other than the checkbox and other than color")
    open_cards = [c for c in cards if not c["boxMarkedChecked"]]
    results = []
    for c in open_cards:
        for i, l in enumerate(c["lines"]):
            if not l["checked"] or l["isSwapLine"]:
                continue
            twin = next((c2["lines"][i] for c2 in open_cards if c2 is not c and i < len(c2["lines"])
                         and not c2["lines"][i]["checked"] and not c2["lines"][i]["isSwapLine"]
                         and c2["lines"][i]["item"] and l["item"] and c2["lines"][i]["item"]["name"] == l["item"]["name"]), None)
            if twin is None:
                continue
            cues = set()
            if len(l["styles"]) != len(twin["styles"]):
                cues.add("different number of elements")
            for a, b in zip(l["styles"], twin["styles"]):
                for k in a:
                    if a[k] != b[k] and k not in COLOR_PROPS:
                        cues.add(f"{a['tag'].lower()}.{k}")
            if l["text"] != twin["text"]:
                cues.add("text")
            results.append((f"{c['name']}: {l['item']['name']}", sorted(cues)))
    for name, cues in results:
        s.append(f"  {name}: {len(cues)} cue(s) {cues or ''}")
    s.append(f"  ticked lines compared: {len(results)}; lines with at least 1 cue: {sum(bool(c) for _, c in results)}; "
             f"lines with at least 2 cues: {sum(len(c) >= 2 for _, c in results)}")
    s.append("")

    s.append("AC-3 item text size")
    sizes = [l["item"]["fontPx"] for l in lines if l["item"]]
    s.append(f"  item name font size: min {min(sizes)} px, max {max(sizes)} px ({len(sizes)} lines)")
    s.append("")

    s.append("AC-4 swap marker (the word swap in any letter case)")
    swap_lines = [l for l in lines if l["isSwapLine"]]
    if not swap_lines:
        s.append("  NO SWAP LINE FOUND: the approved swap is missing from the packing list")
    for l in swap_lines:
        m = l["swap"]
        if not m:
            s.append(f"  {l['text']!r}: NO SWAP MARKER FOUND")
            continue
        item_px = l["item"]["fontPx"]
        s.append(f"  {l['text']!r}")
        s.append(f"    marker {m['text']!r}: {m['fontPx']} px (item text {item_px} px, marker at least item size: {m['fontPx'] >= item_px})")
        s.append(f"    names the replaced item: {m['namesReplacedItem']}; marker before item name: {m['beforeItemName']}")
    s.append("")

    ax = d.get("axe", {})
    if "error" in ax:
        s.append(f"axe: could not run ({ax['error']})")
    else:
        s.append(f"axe WCAG 2.2 A/AA violations: {len(ax['violations'])} {[v['id'] for v in ax['violations']]}")
        s.append(f"axe target-size rule passed: {'target-size' in ax['passes']}")
    return "\n".join(s)


def main():
    url, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
        browser = p.chromium.launch(headless=True, **kw)
        page = browser.new_context(viewport={"width": 1280, "height": 800}, has_touch=True).new_page()
        page.goto(url, wait_until="networkidle")
        page.get_by_role("button", name="Reset demo").click()

        page.get_by_role("tab", name="Lucia (planner)").click()
        page.get_by_role("button", name="Publish as provisional estimate").click()

        page.get_by_role("tab", name="Member").click()
        page.get_by_label("Member").select_option("raj")
        page.get_by_label("Replace").select_option("potatoes")
        page.get_by_label(re.compile("With")).select_option("sweetpotatoes")
        page.get_by_role("button", name="Submit request").click()

        page.get_by_role("tab", name="Lucia (planner)").click()
        page.get_by_role("button", name=re.compile("^Swap requests")).click()
        page.get_by_role("button", name="Approve").first.click()
        page.get_by_role("button", name="Box plan").click()
        page.get_by_role("button", name="Confirm box").click()

        page.get_by_role("tab", name="Packer").click()
        page.wait_for_timeout(300)
        page.evaluate(HELPERS)

        def card(name):
            return page.locator(f"xpath=//h3[normalize-space()='{name}']/ancestor::*[.//input or .//*[@role='checkbox']][1]")

        raj = card("Raj").get_by_role("checkbox")
        for i in range(3):
            raj.nth(i).check()
        for box in card("Mei").get_by_role("checkbox").all():
            box.check()
        card("Mei").get_by_role("button", name=re.compile("mark box", re.I)).first.click()

        # AC-1: probe the clickable area of each line in Sam's card and of Raj's swap line.
        meta = page.evaluate(
            "() => window.__a4.boxes().map((cb, i) => ({i, card: window.__a4.cardName(cb), text: window.__a4.rowOf(cb).innerText.replace(/\\s+/g, ' ').trim()}))"
        )
        targets = [m for m in meta if m["card"] == "Sam"] + [m for m in meta if m["card"] == "Raj" and SWAP_SUBSTITUTE in m["text"]]
        probes = []
        for m in targets:
            page.evaluate(
                "(i) => window.__a4.boxes()[i].scrollIntoView({block: 'center'})",
                m["i"],
            )
            w, h = probe_target(page, m["i"])
            probes.append({"card": m["card"], "text": m["text"], "w": w, "h": h})

        data = page.evaluate(MEASURE, {"ITEM_NAMES": ITEM_NAMES, "SUB": SWAP_SUBSTITUTE, "ORIG": SWAP_ORIGINAL})
        data["probes"] = probes
        page.screenshot(path=str(out / "packing.png"))
        try:
            page.add_script_tag(url=AXE)
            data["axe"] = page.evaluate(
                """async () => {
                  const r = await axe.run(document, {runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']}});
                  return {violations: r.violations.map((v) => ({id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length})),
                          passes: r.passes.map((v) => v.id)};
                }"""
            )
        except Exception as e:  # no network, or the page blocks the script
            data["axe"] = {"error": str(e)}
        page.add_style_tag(content="html { filter: grayscale(1); }")
        page.screenshot(path=str(out / "packing-gray.png"))
        browser.close()

    (out / "measurements.json").write_text(json.dumps(data, indent=2))
    summary = summarize(data)
    (out / "summary.txt").write_text(summary + "\n")
    print(summary)


main()
