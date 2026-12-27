#!/usr/bin/env python3
"""Three rectangular clips, each one piece of 7075 that bends in its own way. They fit the same cap and knob as gen.clip.
  tongue  a flat plate hung on a tongue cut from its own middle; press the tail
  peg     a lever on a square spring eye, like a clothes peg; press the tail
  fold    one strip folded back over the knob; slides on
python3 clips.py writes build/clip_<name>.json. A clip is data: its side profile, and the outlines cut through it from above.
Coordinates as in gen.py: axial z from the cap mouth, height h above the pen axis, y across. Reasons are in DESIGN_NOTES.md."""
import json, gen
from gen import P, cmd, tx, r6
Z0, Z1, F = P['neck_end'], P['neck_end']+P['plate_t'], P['AF']/2
LIP = P['flat_r']+P['flat_play']             # bears on the flat of the cap neck
TIP = P['clip_tip']; END = 62.6              # the tail stops 1.1 short of the knob's end
CH, CL, RC = 0.5, 0.3, 1.5                   # chamfer round the top; along the lower edges; corners seen from above
GROOVES = [(56.2+2*i, 57.2+2*i) for i in range(3)]; GD = 0.2                      # thumb grip, filled with orange enamel; 1.0 suits a 1 mm cutter
TICKS = [(TIP+d, 1.7 if d % 10 == 0 else 0.7) for d in range(5, 45, 5)]; TD = 0.2  # ruler divisions: position, length from the edge. The tens cross the whole rail: a shorter mark would leave a sliver

def foot(pre, top): return [(TIP, top, 0), (TIP, F-pre+1.5, 0), (6.6, F-pre, 0.5), (8.8, F-pre, 0.5)]   # sloped lead-in, then the land that presses on the cap
def rect(a, b, y0, y1, R): return [(a, y1, R), (b, y1, R), (b, y0, R), (a, y0, R)]

# Pressing: a thumb at 59 bends a spring at z by (59-z) while the foot rises by (z-7.7) of that bend. So the spring must sit well forward of the
# knob, or the thumb has no leverage, and whatever carries the thumb's load to it must be much stiffer than the spring.
def tongue(pre):
    w, b, s, lo, T, t = 4.6, 1.7, 1.4, 8.0, 10.0, 1.35; o = b+s; za = 30.0; ze = Z1+s; R = 0.75
    # window and slot share the line y = o, so two straight rails run from tip to tail. The tongue is milled thinner than they are, so it does the bending
    return dict(w=w, T=T, end=END, block=6.4, neck=b, lo=lo, ruler=True, thumb=True,
                side=foot(pre, T) + [(10.8, lo, 1.5), (END, lo, 0), (END, T, 0)],
                cuts=[rect(11.0, za-2.4, -o, o, 1.0), [(za, b, R-0.06), (Z1, b, 0), (Z1, -b, 0), (za, -b, R-0.06), (za, -o, R-0.06), (ze, -o, 0.99), (ze, o, 0.99), (za, o, R-0.06)]],
                thin=([(za-0.5, o-0.2, 0.7), (49.6, o-0.2, 0), (49.6, -o+0.2, 0), (za-0.5, -o+0.2, 0.7)], lo+t), stop=((52.0, o+0.5, lo), (52.0, o+0.5, 6.4)))

def peg(pre):
    w, t, f, lo, gap = 4.1, 0.9, 37.0, 6.85, 2.0; d = lo+t; u = d+gap; T = u+1.6; J = 60.0; jt = u-1.6; r = gap/2-0.01
    # the spring is the thin floor of the eye, 0.35 clear of the cap. The jaw behind it stops the lever before the floor can bend for good
    return dict(w=w, T=T, end=END, lo=u, ruler=False, thumb=True,
                side=foot(pre, T) + [(12.0, u, 1.5), (f, u, 1.4), (f, lo, 1.4), (47.0, lo, 1.0), (47.0, 5.8, 0), (Z0-1, 5.8, 0), (Z0-1, LIP, 0), (Z1, LIP, 0), (Z1, 5.8, 0), (J, 5.8, 0.3), (J, jt, 0.3),
                                     (50.0, jt, 1.0), (48.6, d, 1.0), (f+1.2, d, r), (f+1.2, u, r), (END, u, 0), (END, T, 0)],
                cuts=[rect(11.0, 33.0, -1.0, 1.0, 0.99)], stop=((59.0, 3.0, u), (59.0, 3.0, jt)))

def fold(pre):
    w, t, lo, gap, e = 4.1, 1.5, 5.8, 2.2, 59.5; u = lo+t+gap; T = u+t; r = gap/2-0.01
    return dict(w=w, T=T, end=e, lo=u, ruler=False, thumb=False,
                side=foot(pre, T) + [(11.6, u, 1.5), (e-t, u, r), (e-t, lo+t, r), (Z0-1, lo+t, 0), (Z0-1, LIP, 0), (Z1, LIP, 0), (Z1, lo, 0), (e, lo, r+t), (e, T, r+t)],
                cuts=[rect(11.0+5*i, 14.4+5*i, -2.6, 2.6, 0.7) for i in range(6)], stop=None)

PRE = dict(tongue=0.4, peg=0.4, fold=0.5)    # the foot is drawn this much low, so it still presses on the cap with +-0.1 on the clip
CLIPS = dict(tongue=tongue, peg=peg, fold=fold)
def spec(name, pre=None): return CLIPS[name](PRE[name] if pre is None else pre)
def outline(q): return [(TIP, -q['w'], RC), (q['end'], -q['w'], RC if q['thumb'] else 0), (q['end'], q['w'], RC if q['thumb'] else 0), (TIP, q['w'], RC)]
def ticks(q, over=0.0): return [rect(z-0.5, z+0.5, -q['w']-over, -q['w']+l, 0) for z, l in TICKS] if q['ruler'] else []

def clip(name, pre=None):
    """pre = 0 draws it as it sits on the cap (assemblies); otherwise the free shape the shop cuts."""
    q = spec(name, pre); w, T = q['w'], q['T']; z = lambda a: r6(tx(a)); on = dict(operation="cut", targets=["Clip"])
    st = gen.sketch("ClipSide", "XZ", *gen.outline([(tx(a), -h, R) for a, h, R in q['side']])) + [
        cmd("solid.extrude", distance=2*w, direction="symmetric", operation="new_body", body_name="Clip")]
    ch = lambda e, d: [cmd("solid.chamfer", edges=e, distance=d, body="Clip")]; both = lambda a, h: [[z(a), y, r6(h)] for y in (-w, w)]
    corner = lambda a, h: [cmd("solid.fillet", edges=both(a, h), radius=RC, body="Clip")]
    # the lower chamfer runs round the tail, so its corners come first; it stops at the tip, whose corners cut through the sloped lead-in
    st += (corner(END, T-0.8) if q['thumb'] else []) + ch(both(25, q['lo']), CL) + corner(TIP, T-0.8)
    st += ch(both((TIP+Z0)/2, T) + [[z(TIP), 0, T]] + ([[z(END), 0, T]] if q['thumb'] else []), CH)
    if 'neck' in q:                                                                # tongue: a wide block carries the lip, a narrow neck carries the tongue
        st += gen.washer(4.1, q['block'])[0] + gen.block("Lip", Z0-1, Z0, 4.1, LIP, q['block'], operation="join", targets=["Clip"])
        st += gen.block("Neck", Z0, Z1, q['neck'], q['block']-0.3, q['lo']+0.3, operation="join", targets=["Clip"])
        st += [cmd("solid.fillet", edges=[[z(Z0), 0, h]], radius=R, body="Clip") for h, R in ((q['lo'], 0.8), (q['block'], 0.74))]   # what a cutter leaves from the sides
    else: st += gen.washer(w, 6.4)[0]
    st += gen.on_top("Cuts", q['cuts'], q['lo']-0.5, T, **on)
    if 'thin' in q: st += gen.on_top("Thin", [q['thin'][0]], q['thin'][1], 5, **on)
    if q['thumb']: st += gen.on_top("Grooves", [rect(a, b, -w-1, w+1, 0) for a, b in GROOVES], T-GD, 2, **on)
    if q['ruler']: st += gen.on_top("Ruler", ticks(q, 1), T-TD, 2, **on)
    return st + gen.paint(["Clip"])

def marks(name):
    """Enamel in the grooves and divisions: assemblies only."""
    q = spec(name, 0); st = []; new = lambda n: dict(operation="new_body", body_name=n)
    for n, loops, d, c in (("ClipGrip", [rect(a, b, -q['w']+CH, q['w']-CH, 0) for a, b in GROOVES] if q['thumb'] else [], GD, "orange"),
                           ("ClipFill", [[(a, max(y, CH-q['w']), 0) for a, y, _ in l] for l in ticks(q)], TD, "yellow")):
        for i, l in enumerate(loops): st += gen.on_top(f"{n}{i}", [l], q['T']-d, d-0.03, **new(f"{n}{i}")) + [cmd("appearance.assign", bodies=[f"{n}{i}"], **gen.FINISHES[c])]
    return st

# Everything that can go between the cap and the knob, drawn as it sits on the cap: set asm.CLIP to one of these
ALL = {"scale": (lambda: gen.clip(pre=0), gen.clip_marks), **{n: (lambda n=n: clip(n, 0), lambda n=n: marks(n)) for n in CLIPS}, "collar": (gen.collar,)}

if __name__ == "__main__":
    for n in CLIPS: json.dump({"commands": clip(n)}, open(f"build/clip_{n}.json", "w"), indent=1)
