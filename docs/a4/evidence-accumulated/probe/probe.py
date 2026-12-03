"""Scratch verification probe for Step 5 (accumulated mode). Not committed to any branch.

Usage: python probe.py <branch url> <v2 url> <out dir>
Drives the same flow as measure_packing.py, then:
  - AC-2: computed style of the item text (inner span) ticked vs unticked; contrast of item text
  - AC-4: DOM and visual order of the swap marker vs the item name
  - AC-1/AC-2 boundaries: tap on a ticked line unticks it; lines do not move on tick; FR-016 disabled state
  - Regression: screenshots of planner, requests and member views on branch and V2, pixel diff;
    packing list contents (item lines) on branch vs V2; lock notice after "Packing starts".
"""
import json, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops

CHROME = os.environ.get("CHROME")


def flow(page, url):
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


def card(page, name):
    return page.locator(f"xpath=//h3[normalize-space()='{name}']/ancestor::*[.//input][1]")


def lines_text(page):
    """Item lines per card, with markers and 'Packed' labels stripped, so V2 and branch compare."""
    out = {}
    for name in ["Raj", "Mei", "Sam", "Dana"]:
        items = []
        for li in card(page, name).locator("li").all():
            t = re.sub(r"\s+", " ", li.inner_text()).strip()
            t = re.sub(r"(?i)swap for [A-Za-z ]+?:\s*", "", t)          # branch marker (before)
            t = re.sub(r"(?i)\s*swap for [A-Za-z ]+$", "", t)           # V2 tag (after)
            t = re.sub(r"\s*✓?\s*Packed$", "", t)
            items.append(t.strip())
        out[name] = items
    return out


def shots(page, out, tag):
    page.get_by_role("tab", name="Lucia (planner)").click()
    page.get_by_role("button", name="Box plan").click()
    page.wait_for_timeout(200)
    page.screenshot(path=str(out / f"{tag}-planner.png"), full_page=True)
    page.get_by_role("button", name=re.compile("^Swap requests")).click()
    page.wait_for_timeout(200)
    page.screenshot(path=str(out / f"{tag}-requests.png"), full_page=True)
    page.get_by_role("tab", name="Member").click()
    for m in ["raj", "mei"]:
        page.get_by_label("Member").select_option(m)
        page.wait_for_timeout(200)
        page.screenshot(path=str(out / f"{tag}-member-{m}.png"), full_page=True)


def pixdiff(a, b):
    A, B = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if A.size != B.size:
        return f"size differs {A.size} vs {B.size}"
    bbox = ImageChops.difference(A, B).getbbox()
    return "identical" if bbox is None else f"differs in region {bbox}"


JS_STYLE = r"""
(li) => {
  const s = (sel) => { const e = li.querySelector(sel); if (!e) return null; const c = getComputedStyle(e);
    return {textDecorationLine: c.textDecorationLine, color: c.color, fontSize: c.fontSize, fontWeight: c.fontWeight, opacity: c.opacity}; };
  let bgEl = li.querySelector('label'); let bg = 'rgba(0, 0, 0, 0)';
  while (bgEl) { const b = getComputedStyle(bgEl).backgroundColor; if (b !== 'rgba(0, 0, 0, 0)' && b !== 'transparent') { bg = b; break; } bgEl = bgEl.parentElement; }
  return {item: s('.pack-item'), packed: s('.pack-packed'), text: li.innerText.replace(/\s+/g,' ').trim(), bg};
}
"""


def lum(rgb):
    v = [int(x) / 255 for x in re.findall(r"\d+", rgb)[:3]]
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


def main():
    branch, v2, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    r = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, **({"executable_path": CHROME} if CHROME else {}))

        # ---------- branch: Packer checks ----------
        page = browser.new_context(viewport={"width": 1280, "height": 800}, has_touch=True).new_page()
        flow(page, branch)
        page.get_by_role("tab", name="Packer").click()
        page.wait_for_timeout(300)
        raj = card(page, "Raj")
        lis = raj.locator("li")
        rects_before = [lis.nth(i).bounding_box() for i in range(lis.count())]
        raj_btn = raj.get_by_role("button").first
        r["FR016_raj_button_disabled_before_any_tick"] = raj_btn.is_disabled()

        # tap (touch) on the item text of line 1 -> ticks; tap again -> unticks (AC-1 boundary)
        lbl = lis.nth(0).locator("label")
        lbl.locator(".pack-item").tap()
        r["tap_on_text_ticks"] = lis.nth(0).locator("input").is_checked()
        ticked_style = lis.nth(0).evaluate(JS_STYLE)
        unticked_style = lis.nth(2).evaluate(JS_STYLE)
        rects_after = [lis.nth(i).bounding_box() for i in range(lis.count())]
        r["lines_move_on_tick"] = rects_before != rects_after
        r["AC2_ticked"] = ticked_style
        r["AC2_unticked"] = unticked_style
        r["AC2_contrast_item_ticked"] = contrast(ticked_style["item"]["color"], ticked_style["bg"])
        r["AC2_contrast_item_unticked"] = contrast(unticked_style["item"]["color"], unticked_style["bg"])
        r["AC2_contrast_packed_label"] = contrast(ticked_style["packed"]["color"], ticked_style["bg"])
        lbl.locator(".pack-item").tap()
        r["second_tap_unticks"] = not lis.nth(0).locator("input").is_checked()

        # AC-4: marker position relative to item name
        sw = raj.locator(".pack-swap")
        r["AC4_swap_markers_in_raj"] = sw.count()
        swap_li = sw.first.locator("xpath=ancestor::li[1]")
        mb, ib = sw.first.bounding_box(), swap_li.locator(".pack-item").bounding_box()
        r["AC4_marker_box"], r["AC4_item_box"] = mb, ib
        r["AC4_marker_before_item_visually"] = (mb["y"] + mb["height"] <= ib["y"] + 1) or (abs(mb["y"] - ib["y"]) < 4 and mb["x"] < ib["x"])
        r["AC4_marker_before_item_in_dom"] = swap_li.evaluate("li => { const m = li.querySelector('.pack-swap'), i = li.querySelector('.pack-item'); return !!(m.compareDocumentPosition(i) & Node.DOCUMENT_POSITION_FOLLOWING); }")
        r["AC4_swap_markers_total"] = page.locator(".pack-swap").count()

        # FR-016: tick all Raj lines -> button enabled; untick one -> disabled
        for cb in raj.get_by_role("checkbox").all():
            cb.check()
        r["FR016_enabled_when_all_ticked"] = not raj_btn.is_disabled()
        raj.get_by_role("checkbox").nth(3).uncheck()
        r["FR016_disabled_after_untick"] = raj_btn.is_disabled()
        raj.get_by_role("checkbox").nth(3).check()
        raj_btn.click()
        r["FR016_badge_after_mark"] = raj.locator(".badge").count() == 1
        for cb in raj.get_by_role("checkbox").all():
            cb.uncheck()
        r["FR016_unmark_still_possible_button_text"] = raj_btn.inner_text()
        r["branch_lines"] = lines_text(page)
        # lock notice after packing starts (FR-017 / FR-024)
        page.get_by_role("button", name="Packing starts").click()
        page.wait_for_timeout(200)
        r["branch_lock_notice"] = page.locator(".notice").all_inner_texts()

        # ---------- regression screenshots: branch vs V2 ----------
        pb = browser.new_context(viewport={"width": 1280, "height": 800}, has_touch=True).new_page()
        flow(pb, branch); shots(pb, out, "branch")
        pv = browser.new_context(viewport={"width": 1280, "height": 800}, has_touch=True).new_page()
        flow(pv, v2); shots(pv, out, "v2")
        pv.get_by_role("tab", name="Packer").click(); pv.wait_for_timeout(300)
        r["v2_lines"] = lines_text(pv)
        pv.get_by_role("button", name="Packing starts").click(); pv.wait_for_timeout(200)
        r["v2_lock_notice"] = pv.locator(".notice").all_inner_texts()
        browser.close()

    r["packing_lines_identical_to_v2"] = r["branch_lines"] == r["v2_lines"]
    r["screens_vs_v2"] = {v: pixdiff(out / f"branch-{v}.png", out / f"v2-{v}.png")
                          for v in ["planner", "requests", "member-raj", "member-mei"]}
    (out / "probe.json").write_text(json.dumps(r, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(r, indent=2, ensure_ascii=False))


main()
