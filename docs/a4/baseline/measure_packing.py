"""Measure the packing list for the A4 CR-4 acceptance criteria (AC-1 to AC-4).

Usage:
    pip install playwright
    python3 docs/a4/baseline/measure_packing.py <app url> <output folder>

Example:
    python3 docs/a4/baseline/measure_packing.py https://jyeh2.github.io/ReqsforInfoSys/v2/ docs/a4/baseline/v2

The script uses a 1280 x 800 touch viewport (a 10 inch tablet in landscape). It resets the demo,
publishes the box as Lucia, requests Potatoes -> Sweet potatoes as Raj, approves and confirms as
Lucia, then opens the Packer view. It ticks two of Raj's lines and every line of Mei's box, and
marks Mei's box checked. It then measures the packing list and writes:

    measurements.json    raw numbers for each card and line
    summary.txt          the values that AC-1 to AC-4 use
    packing.png          screenshot of the packer view
    packing-gray.png     the same view in grayscale

The script finds elements by role and text, not by CSS class, so it still works if a branch
changes the packing list markup. Set CHROME=/path/to/chrome to use a browser other than the
Playwright default.
"""
import json
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AXE = "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js"

MEASURE = r"""
() => {
  const rect = (el) => { const b = el.getBoundingClientRect(); return {x: b.left, y: b.top, w: b.width, h: b.height, r: b.right, b: b.bottom}; };
  const union = (a, b) => { const x = Math.min(a.x, b.x), y = Math.min(a.y, b.y), r = Math.max(a.r, b.r), bt = Math.max(a.b, b.b); return {x, y, w: r - x, h: bt - y, r, b: bt}; };
  const round = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, typeof v === 'number' ? +v.toFixed(1) : v]));
  const cardOf = (el) => { let p = el.parentElement; while (p && !p.querySelector(':scope > h3, :scope > * > h3')) p = p.parentElement; return p; };
  const STYLE = ['color', 'backgroundColor', 'textDecorationLine', 'fontWeight', 'opacity', 'fontStyle', 'borderLeftWidth', 'borderLeftStyle'];
  const style = (el) => { const s = getComputedStyle(el); return Object.fromEntries(STYLE.map((k) => [k, s[k]])); };

  const boxes = [...document.querySelectorAll('input[type=checkbox], [role=checkbox]')];
  const cards = new Map();
  for (const cb of boxes) {
    const card = cardOf(cb);
    if (!card) continue;
    const label = (cb.labels && cb.labels[0]) || cb.closest('label') || cb;
    const row = cb.closest('li') || label.parentElement;
    const target = round(union(rect(cb), rect(label)));
    // The smallest element in the row whose own text mentions a swap.
    let swap = null;
    for (const el of row.querySelectorAll('*')) {
      const own = [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join('');
      if (/swap/i.test(own)) { swap = el; }
    }
    const text = row.innerText.replace(/\s+/g, ' ').trim();
    const name = card.querySelector('h3').innerText.trim();
    if (!cards.has(name)) cards.set(name, {card, lines: []});
    cards.get(name).lines.push({
      text,
      checked: cb.checked !== undefined ? cb.checked : cb.getAttribute('aria-checked') === 'true',
      checkbox: round(rect(cb)),
      target,
      itemFontPx: parseFloat(getComputedStyle(label).fontSize),
      rowStyle: style(row),
      labelStyle: style(label),
      swap: swap ? {
        fontPx: parseFloat(getComputedStyle(swap).fontSize),
        text: swap.innerText.replace(/\s+/g, ' ').trim(),
        beforeItemName: text.toLowerCase().indexOf('swap') < text.search(/[A-Z][a-z]/),
        rows: Math.round(rect(row).h / parseFloat(getComputedStyle(row).lineHeight || 20)),
      } : null,
    });
  }

  const out = {viewport: {w: innerWidth, h: innerHeight}, cards: []};
  for (const [name, {card, lines}] of cards) {
    const buttons = [...card.querySelectorAll('button')].map((b) => ({text: b.innerText.trim(), ...round(rect(b))}));
    const tops = lines.map((l) => l.target);
    const gaps = tops.slice(1).map((t, i) => +(t.y - tops[i].b).toFixed(1));
    const cr = rect(card);
    out.cards.push({name, height: +cr.h.toFixed(1), fullyVisible: cr.y >= 0 && cr.b <= innerHeight, cardStyle: style(card),
                    cardText: card.innerText.replace(/\s+/g, ' ').trim().slice(0, 200), buttons, gaps, lines});
  }
  return out;
}
"""


def summarize(d):
    lines = [l for c in d["cards"] for l in c["lines"]]
    buttons = [b for c in d["cards"] for b in c["buttons"]]
    s = []
    s.append(f"viewport {d['viewport']}")
    s.append(f"member cards fully visible without scrolling: {sum(c['fullyVisible'] for c in d['cards'])} of {len(d['cards'])}")
    s.append("")
    s.append("AC-1 target size (CSS px, smallest of all lines and buttons)")
    s.append(f"  checkbox alone: {min(l['checkbox']['w'] for l in lines)} x {min(l['checkbox']['h'] for l in lines)}")
    s.append(f"  line tap target (checkbox plus label): min width {min(l['target']['w'] for l in lines)}, min height {min(l['target']['h'] for l in lines)}")
    s.append(f"  box buttons: min width {min(b['w'] for b in buttons)}, min height {min(b['h'] for b in buttons)}")
    s.append(f"  smallest vertical gap between line targets: {min(g for c in d['cards'] for g in c['gaps'])}")
    s.append("")
    s.append("AC-2 ticked line cue other than the checkbox")
    # Compare the same line position in different cards, one ticked and one not. Matching by
    # position (not by text) still works when a branch adds words such as "Packed" to ticked lines.
    diffs, text_diff = set(), False
    for c in d["cards"]:
        for i, l in enumerate(c["lines"]):
            if not l["checked"] or l["swap"]:
                continue
            for c2 in d["cards"]:
                if i >= len(c2["lines"]):
                    continue
                m = c2["lines"][i]
                if m["checked"] or m["swap"]:
                    continue
                for part in ("rowStyle", "labelStyle"):
                    for k in l[part]:
                        if l[part][k] != m[part][k]:
                            diffs.add(f"{part}.{k}")
                if l["text"] != m["text"]:
                    text_diff = True
    color_only = {"rowStyle.color", "labelStyle.color", "rowStyle.backgroundColor", "labelStyle.backgroundColor"}
    s.append(f"  style properties that differ between ticked and unticked lines: {sorted(diffs) or 'none'}")
    s.append(f"  of those, properties that do not use color: {sorted(diffs - color_only) or 'none'}")
    s.append(f"  ticked lines show different text from unticked lines: {text_diff}")
    s.append("")
    s.append("AC-3 item text size")
    s.append(f"  item text font size: min {min(l['itemFontPx'] for l in lines)} px")
    s.append("")
    s.append("AC-4 swap marker")
    for l in lines:
        if l["swap"]:
            s.append(f"  '{l['text']}': marker '{l['swap']['text']}' {l['swap']['fontPx']} px, before item name: {l['swap']['beforeItemName']}, row spans about {l['swap']['rows']} text lines")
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

        def card(name):
            return page.locator(f"xpath=//h3[normalize-space()='{name}']/ancestor::*[.//input or .//*[@role='checkbox']][1]")

        raj = card("Raj").get_by_role("checkbox")
        raj.nth(0).check()
        raj.nth(1).check()
        for box in card("Mei").get_by_role("checkbox").all():
            box.check()
        card("Mei").get_by_role("button", name=re.compile("mark box", re.I)).first.click()

        data = page.evaluate(MEASURE)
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
