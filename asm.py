"""Capped and posted assemblies (world x: section tip at 0, pen axis +X)."""
import json, gen
from gen import P

def placed(fn, sign, off):
    gen.T = (sign, off)
    try:
        return fn()
    finally:
        gen.T = (1, 0.0)

def build(posted):
    bar_off = P['stub_L'] + P['collar_L']
    st = placed(gen.section, 1, 0.0) + placed(gen.nib_unit, 1, 0.0) + placed(gen.barrel, 1, bar_off)
    st += placed(gen.cap, 1, bar_off + P['bar_L']) if posted else placed(gen.cap, -1, P['stub_L'])
    return st

if __name__ == "__main__":
    for posted in (0, 1):
        json.dump({"commands": build(posted)}, open(f"build/asm_{'posted' if posted else 'capped'}.json", "w"))
