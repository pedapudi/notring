#!/usr/bin/env python3
"""The 3D shapes for the explorer page: python3 explorer.py writes docs/models.json (about 20 s); docs/index.html draws it.
Every body of the capped pen, and each clip in place on the cap. A clip's points also carry where they go when its tip is lifted.
Knurl sleeves are reused from render.py's cache in scratch/."""
import base64, json, math, os, re, sys, tempfile
from array import array
from concurrent.futures import ThreadPoolExecutor
import gen, asm, render, clips, clip_ideas as ideas
steps = {z: render.knurl_step(z) for z in gen.knurl_zones()}
asm.CLIP = (); jobs = {"pen": render.scene("capped", steps)}
for n, fns in {**clips.ALL, **{n: (f,) for n, f in ideas.IDEAS.items()}}.items(): jobs[n] = [c for fn in fns for c in asm.placed(fn, *asm.cap_place(False))]
def go(n):
    with tempfile.TemporaryDirectory() as d:
        json.dump({"commands": jobs[n]}, open(d+"/a.json", "w"))
        r = render.sh("run", d+"/a.json", "--out", d+"/a.obj", "--chord", "0.03" if n == "pen" else "0.02", "--quiet")
        if r.returncode: sys.exit(n + r.stderr[-300:])
        return n, bodies(d+"/a.obj")
def bodies(path):
    """name -> (vertices (x,y,z,nx,ny,nz), triangles)"""
    V, N, out, cur = [], [], {}, None
    for l in open(path):
        k, *a = l.split()
        if k == "v": V.append(tuple(map(float, a)))
        elif k == "vn": N.append(tuple(map(float, a)))
        elif k == "o": cur = out.setdefault(re.sub(r" \(\d+\)$", "", l[2:].strip()), ({}, []))
        elif k == "f":
            ix = []
            for q in a:
                v, _, n = q.split("/"); ix.append(cur[0].setdefault((int(v), int(n)), len(cur[0])))
            cur[1].extend((ix[0], ix[i], ix[i+1]) for i in range(1, len(ix)-1))
    return {k: ([V[v-1] + N[n-1] for v, n in vs], fs) for k, (vs, fs) in out.items()}
# what each body is made of on the page: `clip` follows the clip colour, `mark` is a scale filled with enamel, `fine` one that is only engraved, too small for the little pictures
ROLE = dict(Collar="clip", Clip="clip", Beam="clip", Blade="clip", Bracket="clip", ClipFill="mark", ClipLaser="fine", ClipGrip="orange", Ticks="mark", Num="fine", Lever="orange", Grip="orange", Screw="brass", Pin="steel", Spring="steel", Roll="steel", Loop="steel", Wire="steel", Tang="steel")
def role(b):
    if b.startswith("Ticks") and int(b[5:]) % 5: return "fine"
    return next(v for k, v in sorted(ROLE.items(), key=lambda q: -len(q[0])) if b.startswith(k))

# where each point (axial, height) goes when the tip is lifted by LIFT. The shapes are those of bending beams: each short piece turns by moment x length / stiffness.
LIFT = 3.0; FL, CO = ideas.FL, ideas.CO
def turn(z, h, z0, h0, a): return z0+(z-z0)*math.cos(a)+(h-h0)*math.sin(a), h0+(h-h0)*math.cos(a)-(z-z0)*math.sin(a)
def leaf(z):                                                     # flexure: height gained and turn at z, per unit tip load over EI
    b, f = FL['zb'], 7.5; g = lambda q: (q-f)**3/6; sl = ((b-f)**2-(z-f)**2)/2; return (b-f)**2/2*(b-z)-(g(b)-g(z)), sl
va, sa = leaf(FL['za']); CF = LIFT/(va+sa*(FL['za']-7.5))
def strip(n):
    """clips.py: the spring's centreline from the clamp to the part it carries, as short pieces (z, h, how easily each bends x length), scaled for a lift of LIFT."""
    q = clips.spec(n, 0); lo = q['lo']; seg = lambda a, b, t, k=1, m=60: [(a[0]+(b[0]-a[0])*(i+.5)/m, a[1]+(b[1]-a[1])*(i+.5)/m, k/t**3*math.dist(a, b)/m) for i in range(m)]
    if n == "tongue": h = lo+0.675; p = seg((51, h), (30, h), 1.35)
    elif n == "peg": p = seg((47, 7.3), (37.45, 7.3), 0.9) + seg((37.45, 7.3), (37.45, lo), 1.2)
    else:
        t = 1.5; R = 1.1+t/2; c = (clips.spec(n)['end']-t-1.1, lo-1.1); p = seg((53, c[1]-R), (c[0], c[1]-R), t)
        arc = [(c[0]+R*math.sin(a), c[1]-R*math.cos(a)) for a in (math.pi*i/20 for i in range(21))]
        for a, b in zip(arc, arc[1:]): p += seg(a, b, t, m=1)
        p += [(z, h, e*(8.2/3 if any(11+5*i < z < 14.4+5*i for i in range(6)) else 1)) for z, h, e in seg((c[0], lo+t/2), (10, lo+t/2), t, m=200)]
    p = [(z, h, e*(z-7.7)) for z, h, e in p]; k = LIFT/sum(e*(z-7.7) for z, h, e in p); return [(z, h, e*k) for z, h, e in p]
STRIP = {n: strip(n) for n in clips.CLIPS}
def bent(n, z, y, h):
    p = STRIP[n]; lo = clips.spec(n, 0)['lo']; near = lambda: min(range(len(p)), key=lambda i: (p[i][0]-z)**2+(p[i][1]-h)**2)+1
    if n == "tongue": m = (0 if h < lo-0.02 and z > 15 else len(p) if abs(y) > 1.75 or z < 30 or z > 53.5 else sum(q[0] > z for q in p))
    elif n == "peg": m = len(p) if z < 37 or h > lo-0.02 else 0 if z > 47 else near()
    else: m = 0 if z < 53.01 and h < 8 and z > 20 else near()
    return z+sum(e*(h-b) for a, b, e in p[:m]), h-sum(e*(z-a) for a, b, e in p[:m])
def lifted(n, b, z, y, h):
    if n == "collar": return z, h
    if n in STRIP: return bent(n, z, y, h)
    if n == "lever":
        a = LIFT/(ideas.PIV-7.5)
        if b == "Lever": return turn(z, h, ideas.PIV, ideas.HP, a)
        if b.startswith("Spring"): return z, 6.4+(h-6.4)*(1-a*(ideas.SPR[int(b[-1])]-ideas.PIV)/ideas.FIT)
        return z, h
    if n == "flexure":
        if z < FL['za']+1.1 and (z <= FL['za'] or h > FL['lo']+FL['t']+0.02) or h > 9.0: q = turn(z, h, FL['za'], FL['lo']+FL['t']/2, sa*CF); return q[0], q[1]+va*CF
        return (z, h+leaf(z)[0]*CF) if z < FL['zb'] else (z, h)
    if n == "coil":
        if not b.startswith(("Wire", "Loop")): return z, h
        y0 = CO['post']+0.15+CO['d']/2; f = 1 if b == "Loop" or "arm" in b else min(1, max(0, (abs(y)-y0)/(CO['n']*(CO['d']+0.04)))); return turn(z, h, CO['z'], CO['h'], f*LIFT/(CO['z']-CO['tip']))
    x, L = 48.5-z, 41.0; return (z, h+LIFT*x*x*(3*L-x)/(2*L**3)) if x > 0 else (z, h)
b64 = lambda a: base64.b64encode(a.tobytes()).decode()
def record(owner, name, verts, tris, up=None):
    lo = [min(v[i] for v in verts) for i in range(3)]; q = max(max(v[i] for v in verts) - lo[i] for i in range(3))/65535
    pos = array("H", (min(65535, round((v[i]-lo[i])/q)) for v in verts for i in range(3))); nor = array("b", (round(max(-1, min(1, v[i]))*127) for v in verts for i in (3, 4, 5)))
    idx = array("H" if len(verts) < 65536 else "I", (i for t in tris for i in t))
    more = {}
    if up: m = max(max(abs(v) for v in u) for u in up)/32767 or 1e-9; more = dict(m=m, up=b64(array("h", (round(v/m) for u in up for v in u))))
    return dict(**more, owner=owner, name=name, lo=[round(v, 5) for v in lo], q=q, wide=idx.itemsize == 4, pos=b64(pos), nor=b64(nor), idx=b64(idx))
with ThreadPoolExecutor(6) as ex: done = dict(ex.map(go, jobs))
rows = []; off = gen.P['sec_L']
for n, bs in done.items():
    merged = {}
    for b, (vs, fs) in bs.items():
        V, F, U = merged.setdefault(b if n == "pen" else role(b), ([], [], [])); o = len(V); V += vs; F += [tuple(i+o for i in t) for t in fs]
        if n != "pen":
            for v in vs: z, h = lifted(n, b, off-v[0], v[1], v[2]); U.append((off-z-v[0], h-v[2]))
    for k, (V, F, U) in merged.items(): rows.append(record(n, k, V, F, U))
open("docs/models.json", "w").write("[\n" + ",\n".join(json.dumps(r) for r in rows) + "\n]\n")
print(os.path.getsize("docs/models.json")//1024, "KB")
