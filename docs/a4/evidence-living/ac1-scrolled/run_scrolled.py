"""Run docs/a4/baseline/measure_packing.py with one added line: scroll each probed row into view.

The shared script clicks at viewport coordinates without scrolling, so lines on cards below the
800 px fold measure 0 x 0. This runner adds `scrollIntoView({block: 'center'})` at the top of
`probe_target` and changes nothing else.

Usage, from the group repository:
    CHROME=/usr/bin/google-chrome python3 docs/a4/evidence-living/ac1-scrolled/run_scrolled.py \
        http://localhost:5173/ReqsforInfoSys/v2/ docs/a4/evidence-living/ac1-scrolled
"""
import sys
from pathlib import Path

src = Path("docs/a4/baseline/measure_packing.py").read_text()
old = '''def probe_target(page, index):
    """Return (width, height) of the region around control `index` where a click toggles only that line."""
'''
assert src.count(old) == 1, "measure_packing.py changed; update this runner"
new = old + '''    page.evaluate("(i) => window.__a4.rowOf(window.__a4.boxes()[i]).scrollIntoView({block: 'center'})", index)
'''
sys.argv = ["measure_packing.py", *sys.argv[1:]]
exec(compile(src.replace(old, new), "measure_packing.py (scrolled)", "exec"), {"__name__": "__main__"})
