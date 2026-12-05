"""Lesson 12.2: why AI engineer pay figures disagree, and where an offer sits.
Every figure is read from pay_sources.json, which cites each source and the date it was read (see docs/SOURCES.md).
Nothing here is a prediction. The offer in the demo is a made-up example."""
import argparse, json
from pathlib import Path

SOURCES = json.loads((Path(__file__).with_name('pay_sources.json')).read_text())
PCTS = ('p10', 'p25', 'p50', 'p75', 'p90')


def k(v):
    return f"${v // 1000:,}K" if v % 1000 == 0 else f"${v:,}"


def table():
    rows = sorted(SOURCES, key=lambda s: s['p50'])
    print(f"{'Source':<25}{'Measures':<35}{'Median':>9}{'n':>7}  Read")
    for s in rows:
        src = s['source'] + ('*' if s.get('via') else '')
        print(f"{src:<25}{s['what']:<35}{k(s['p50']):>9}{s['n']:>7,}  {s['date']}")
    print("* as quoted by Motiontic, checked 2026-11-01")
    lo, hi = rows[0], rows[-1]
    print(f"Highest median / lowest: {hi['p50'] / lo['p50']:.2f}x. Same job family, different populations and measures.")


def where(value, src):
    """Return a plain-words position of value inside a source's published percentiles."""
    pts = [(p, src[p]) for p in PCTS if p in src]
    if value < pts[0][1]:
        return f"below {pts[0][0]} ({k(pts[0][1])})"
    for (pa, va), (pb, vb) in zip(pts, pts[1:]):
        if va <= value < vb:
            return f"between {pa} ({k(va)}) and {pb} ({k(vb)})"
    return f"at or above {pts[-1][0]} ({k(pts[-1][1])})"


def offer(base, stock, bonus):
    tc = base + stock + bonus
    by = {s['key']: s for s in SOURCES}
    print(f"Example offer: base {k(base)} + stock {k(stock)}/yr + bonus {k(bonus)} = total {k(tc)}")
    print(f"Total comp vs Levels.fyi AI Engineer title:  {where(tc, by['levels_title'])}")
    print(f"Base vs Apiva stated base ranges:            {where(base, by['apiva_posted'])}")
    print(f"Base vs Recruiting From Scratch posted base: {where(base, by['rfs_posted'])}")
    print("Compare base with base, and total with total.")
    return tc


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--offer', type=int)
    ap.add_argument('--stock', type=int, default=0)
    ap.add_argument('--bonus', type=int, default=0)
    a = ap.parse_args()
    offer(a.offer, a.stock, a.bonus) if a.offer else table()
