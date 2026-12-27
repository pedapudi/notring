"""Capped and posted assemblies (world x: grip face at 0, pen axis +X)."""
import json, gen
from gen import P
CLIP = (lambda: gen.clip(pre=0), gen.clip_marks)
NO_CLIP = (gen.collar,)                     # set asm.CLIP to this for the pen without a clip

def placed(fn, sign, off):
    gen.T = (sign, off)
    try:
        return fn()
    finally:
        gen.T = (1, 0.0)

def cap_place(posted):
    """The cap seats on the front hex shoulder when capped and on the rear one when posted."""
    return (1, P['sec_L'] + P['bar_L']) if posted else (-1, P['sec_L'])

# Turn of each screw about the pen axis that brings its helix into mesh, as tightening would: the middle of the clash-free
# range found with inspect.interference. It depends on where each thread starts, so find it again if a thread moves. The knob has one angle capped and one posted, because the cap then points the other way.
MESH = {"Section": 216, "Housing": 216+249, "Knob": (294, 282)}

def build(posted, threads=False):
    """threads: cut the real helices (slower); the renders do not show them, so they leave them plain."""
    gen.MODEL_THREADS = threads; S = P['sec_L']; rings = [gen.oring("RingF", S - P['or_z']), gen.oring("RingT", S + P['bar_L'] + P['or_z'])]
    st = placed(gen.section, 1, 0.0) + placed(gen.nib_unit, 1, 0.0) + gen.converter() + placed(gen.barrel, 1, S) + rings[0] + rings[1]
    for fn in (gen.cap, *CLIP, gen.knob, gen.end_ring):
        st += placed(fn, *cap_place(posted))
    gen.MODEL_THREADS = False
    if threads: st += [gen.cmd("solid.move", bodies=[b], axis=[1, 0, 0], origin=[0, 0, 0], angle=f"{(a[posted] if b == 'Knob' else a) % 360} deg", translate=[0, 0, 0])
                       for b, a in MESH.items()]
    return st

if __name__ == "__main__":
    for posted in (0, 1):
        json.dump({"commands": build(posted, threads=True)}, open(f"build/asm_{'posted' if posted else 'capped'}.json", "w"))
