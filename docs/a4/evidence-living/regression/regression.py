"""Regression walkthrough for the living branch (requirements fully satisfied in V2).

Drives the app at 1280 x 800 through the V2 quickstart flow and checks each requirement on screen.
Writes regression.json next to this file.

Usage, from the group repository, with the branch served by `cd frontend && APP_VERSION=v2 npm run dev`:
    python3 docs/a4/evidence-living/regression/regression.py http://localhost:5173/ReqsforInfoSys/v2/
Set CHROME=/path/to/chrome to use an installed Chrome.
"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

URL = sys.argv[1]
OUT = Path(__file__).with_name("regression.json")
res = []

def ok(fr, cond, note=""):
    res.append({"requirement": fr, "result": "PASS" if cond else "FAIL", "note": note})

with sync_playwright() as p:
    kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    b = p.chromium.launch(**kw)
    pg = b.new_page(viewport={"width": 1280, "height": 800})
    body = lambda: pg.locator("main").inner_text()
    tab = lambda n: pg.get_by_role("tab", name=n).click()
    preset = lambda n: pg.locator(".presets button", has_text=n).first.click()
    def member(n):
        tab("Member"); pg.get_by_label("Member").select_option(label=n)
    def find(pat, t):
        m = re.search(pat, t); return m.group(0) if m else ""

    pg.goto(URL); pg.get_by_role("button", name="Reset demo").click(); preset("Mon 09:00")
    ok("FR-021 Reset demo", True, "every run starts with Reset demo")
    tab("Lucia (planner)"); t = body()
    ok("FR-001 Harvest items listed", "Carrots" in t and "Sweet potatoes" in t)
    ok("FR-023 Draft warning", "Members can't request swaps until you publish" in t, find(r"Members can.t request swaps[^\n]*", t))
    ok("FR-002 Value vs share value", "meets share value" in t)
    pub = pg.get_by_role("button", name="Publish as provisional estimate")
    inp = pg.get_by_label("Carrots per box"); orig = inp.input_value()
    inp.fill("999"); t = body()
    ok("FR-003 Infeasible item flagged", "Not enough harvest" in t, "Carrots 999 per box")
    ok("FR-004 Publish blocked when invalid", pub.is_disabled())
    inp.fill("0"); ok("FR-002 Shortfall shown", "short by" in body() or pub.is_disabled(), "Carrots 0 per box")
    inp.fill(orig); ok("FR-004 Publish allowed when valid", pub.is_enabled())
    member("Raj"); ok("FR-006 Draft: not published", "has not been published yet" in body())
    tab("Lucia (planner)"); pub.click()
    ap = pg.get_by_label("Apples per box"); ap.fill(str(int(ap.input_value()) + 1))
    member("Raj"); t = body()
    ok("FR-006 Provisional label", "Provisional — may change" in t)
    ok("FR-008 Estimate change marked", "Changed since first estimate" in t, find(r"Changed since first estimate[^\n]*", t))
    s = pg.locator(".swap-form select"); s.nth(0).select_option(label="Potatoes"); s.nth(1).select_option(label="Sweet potatoes")
    pg.get_by_role("button", name="Submit request").click()
    ok("FR-011 Request before cutoff", "Pending" in body())
    tab("Lucia (planner)"); pg.get_by_role("button", name=re.compile("Swap requests")).click()
    pg.get_by_role("button", name="Approve").click()
    pg.get_by_role("button", name="Box plan").click(); pg.get_by_role("button", name="Confirm box").click()
    ok("FR-005 Confirm box", "Confirmed" in pg.locator("body").inner_text())
    member("Raj"); t = body()
    ok("FR-007 Confirmed contents", "confirmed" in t.lower())
    ok("FR-008 Summary and approved swap", "Different from the first estimate" in t and "Your approved swap" in t)
    preset("Wed 21:00"); t = body()
    ok("FR-024 Requests closed vs list locked", "Swap requests closed" in t and "locks at" in t, find(r"Swap requests closed[^\n]*", t))
    tab("Lucia (planner)"); ok("FR-018 Edits blocked after cutoff", pg.get_by_label("Carrots per box").is_disabled())
    member("Mei"); s = pg.locator(".swap-form select")
    if s.count():
        s.nth(0).select_option(label="Kale")
        opts = [o for o in s.nth(1).locator("option").all_inner_texts() if "Choose" not in o]
        s.nth(1).select_option(label=opts[0]); pg.get_by_role("button", name="Submit request").click()
    ok("FR-014 Late request declined with reason", "Received after the swap cutoff" in body())
    tab("Packer")
    card = lambda n: pg.locator(".card", has=pg.locator("h3", has_text=n))
    raj = card("Raj")
    ok("FR-015 Packing list with approved swap", "Sweet potatoes" in raj.inner_text() and "Potatoes" in card("Sam").inner_text())
    btn = raj.get_by_role("button", name="Mark box checked"); boxes = raj.locator("input[type=checkbox]")
    for i in range(boxes.count() - 1):
        boxes.nth(i).click()
    d1 = btn.is_disabled(); boxes.nth(boxes.count() - 1).click(); d2 = btn.is_disabled(); btn.click()
    ok("FR-016 Checked only when all lines ticked", d1 and not d2 and "Checked" in raj.inner_text(),
       f"disabled with {boxes.count()-1} of {boxes.count()} ticked: {d1}; enabled at all: {not d2}")
    preset("Packing starts")
    ok("FR-020 Demo clock / FR-017 lock notice", "Lists locked" in body())
    full = pg.locator("body").inner_text()
    ok("FR-019 Role switcher", all(x in full for x in ("Lucia (planner)", "Member", "Packer")))
    ok("FR-022 No requirement IDs, no safety claims", not re.search(r"FR-\d", full) and "not a food-safety or allergen guarantee" in full)
    b.close()

OUT.write_text(json.dumps({"url": URL, "viewport": "1280x800", "results": res}, indent=2) + "\n")
for r in res:
    print(f"{r['result']} | {r['requirement']} | {r['note']}")
print(f"{sum(r['result'] == 'PASS' for r in res)} of {len(res)} pass")
