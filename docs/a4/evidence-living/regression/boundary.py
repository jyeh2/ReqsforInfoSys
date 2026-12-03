"""AC-1 and AC-2 boundary checks for the living branch: one-tap untick, no line movement, text contrast.

Flow as in measure_packing.py: Reset, publish, Raj requests Potatoes -> Sweet potatoes, approve, confirm,
Packer view, tick Raj's first three lines. Writes boundary.json next to this file.

Usage, from the group repository:
    python3 docs/a4/evidence-living/regression/boundary.py http://localhost:5173/ReqsforInfoSys/v2/
"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

URL = sys.argv[1]
CONTRAST = r"""
(el) => {
  const rgb = (s) => (s.match(/[\d.]+/g) || []).map(Number);
  const lum = ([r, g, b]) => { const f = (c) => { c /= 255; return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
                               return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const bgOf = (e) => { while (e) { const c = rgb(getComputedStyle(e).backgroundColor); if (c.length === 3 || (c[3] ?? 1) > 0) return c.slice(0, 3); e = e.parentElement; } return [255, 255, 255]; };
  const fg = rgb(getComputedStyle(el).color).slice(0, 3), bg = bgOf(el);
  const [a, b] = [lum(fg), lum(bg)].sort((x, y) => y - x);
  return Math.round(((a + 0.05) / (b + 0.05)) * 100) / 100;
}
"""
with sync_playwright() as p:
    kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    b = p.chromium.launch(**kw)
    pg = b.new_page(viewport={"width": 1280, "height": 800}, has_touch=True)
    pg.goto(URL); pg.get_by_role("button", name="Reset demo").click()
    pg.get_by_role("tab", name="Lucia (planner)").click()
    pg.get_by_role("button", name="Publish as provisional estimate").click()
    pg.get_by_role("tab", name="Member").click(); pg.get_by_label("Member").select_option(label="Raj")
    s = pg.locator(".swap-form select"); s.nth(0).select_option(label="Potatoes"); s.nth(1).select_option(label="Sweet potatoes")
    pg.get_by_role("button", name="Submit request").click()
    pg.get_by_role("tab", name="Lucia (planner)").click()
    pg.get_by_role("button", name=re.compile("Swap requests")).click(); pg.get_by_role("button", name="Approve").click()
    pg.get_by_role("button", name="Box plan").click(); pg.get_by_role("button", name="Confirm box").click()
    pg.get_by_role("tab", name="Packer").click()
    raj = pg.locator(".card", has=pg.locator("h3", has_text="Raj"))
    lines = raj.locator("li")
    before = [lines.nth(i).bounding_box() for i in range(lines.count())]
    order_before = [lines.nth(i).inner_text().splitlines()[0] for i in range(lines.count())]
    for i in range(3):
        lines.nth(i).locator("label").click()
    after = [lines.nth(i).bounding_box() for i in range(lines.count())]
    order_after = [lines.nth(i).inner_text().splitlines()[0] for i in range(lines.count())]
    cb0 = lines.nth(0).locator("input")
    lines.nth(0).locator("label").click(); untick_one_tap = not cb0.is_checked(); lines.nth(0).locator("label").click()
    contrast = {}
    for name, sel in {"ticked item": ".is-packed .pack-item", "ticked status": ".is-packed .pack-status",
                      "unticked item": ".pack-line:not(.is-packed) .pack-item", "unticked status": ".pack-line:not(.is-packed) .pack-status",
                      "swap marker": ".swap-marker", "replaced item": ".pack-replaces"}.items():
        vals = pg.eval_on_selector_all(sel, f"els => els.map({CONTRAST})")
        contrast[name] = min(vals)
    b.close()

res = {"lines_moved_on_tick": before != after, "order_changed_on_tick": order_before != order_after,
       "one_tap_unticks": untick_one_tap, "min_contrast": contrast,
       "all_contrast_at_least_4_5": all(v >= 4.5 for v in contrast.values())}
Path(__file__).with_name("boundary.json").write_text(json.dumps(res, indent=2) + "\n")
print(json.dumps(res, indent=2))
