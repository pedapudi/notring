#!/usr/bin/env python3
"""Eight more clips, kept as ideas: they fit the cap and knob in the model, but have no shop drawing, tolerances or price.
  lever flexure roller coil     clips with a visible spring; lever, roller and coil need bought or bent parts
  facet ruler truss ruling      the first ideas; ruler and truss were combined into the scale truss (gen.clip)
Drawn touching the cap, for the assemblies. Coordinates as in clips.py: axial z from the cap mouth, height h above the pen axis, y across."""
import json, math, gen
from gen import P, cmd, tx, r6, sketch, poly, block
Z0, Z1, F = P['neck_end'], P['neck_end']+P['plate_t'], P['AF']/2
LIP = P['flat_r']+P['flat_play']
sym = lambda half: half + [(a, -y, R) for a, y, R in reversed(half)]
def outline(pts):
    """gen.outline, refusing corner radii that do not fit their sides."""
    n = len(pts); d = []
    for i, (x, y, R) in enumerate(pts):
        a, b = [math.atan2(q[1]-y, q[0]-x) for q in (pts[i-1], pts[(i+1) % n])]; t = abs((a-b+math.pi) % (2*math.pi) - math.pi)/2; d.append(R/math.tan(t) if R else 0)
    for i in range(n):
        L = math.dist(pts[i][:2], pts[(i+1) % n][:2]); assert d[i]+d[(i+1) % n] < L-0.005, f"corner radii at {pts[i]} and {pts[(i+1) % n]} need {d[i]+d[(i+1) % n]:.2f} of {L:.2f}"
    return gen.outline(pts)
def solid(name, prof, w):                            # side profile (z, h, corner radius) times a width
    return sketch("S"+name, "XZ", *outline([(tx(a), -h, R) for a, h, R in prof])) + [cmd("solid.extrude", distance=2*w, direction="symmetric", operation="new_body", body_name=name)]
def plan(name, pts, op="intersect", h0=2, dh=12, to=None):          # outline seen from above
    return sketch("P"+name, "XY", *outline([(tx(a), y, R) for a, y, R in pts])) + [cmd("solid.extrude", distance=dh, start_offset=r6(h0), operation=op, targets=[to or name])]
def cross(body, name, z, h, d, w=6):                 # hole across the clip
    return [cmd("solid.cylinder", diameter=d, height=2*w, base=[r6(tx(z)), -w, h], axis="Y", operation="cut", targets=[body])]
def rod(name, z, h, d, y0, L): return [cmd("solid.cylinder", diameter=d, height=L, base=[r6(tx(z)), y0, h], axis="Y", operation="new_body", body_name=name)]
def washer(body, top, w):
    return [dict(s, params=json.loads(json.dumps(s['params']).replace('"Clip"', f'"{body}"'))) for s in gen.washer(w, top)[0]]
box = lambda name, a, b, w, h0, h1, body: gen.block(name, a, b, w, h0, h1, operation="cut", targets=[body])
FINISH = dict(gen.FINISHES, brass=dict(color="#c9a24a", pbr=dict(metallic=0.15, roughness=0.4, dielectric_ior=1.5)))
def look(names, f): return [cmd("appearance.assign", bodies=names, **FINISH[f])]

# ---- Lever: press the tail, the tip lifts. Bracket + lever + one 1.5 pin + two stock springs, Lee Spring LCM050AB 01 S: 0.508 wire, 3.71 OD, 5.51 free, 2.74 solid, 4.70 N/mm
PIV, HP = 38.5, 9.2; SPR = (45.7, 50.1); FIT = 4.3   # spring centres; height when fitted
def lever():
    bw, lw = 4.6, 3.1
    st = solid("Bracket", [(PIV-2.1, HP+2.1, 2.09), (PIV-2.1, 6.9, 2.0), (44.6, 6.9, 0), (44.6, 5.65, 0), (Z0-1, 5.65, 0), (Z0-1, LIP, 0), (Z1, LIP, 0), (Z1, 7.8, 0), (44.0, 7.8, 1.5), (PIV+3.0, HP+2.1, 1.5)], bw)
    st += washer("Bracket", 7.8, bw) + box("Slot", PIV-4, Z1+1, lw+0.05, 6.4, 13, "Bracket") + box("Front", PIV-4, 44.6, lw+0.05, 4, 7, "Bracket") + cross("Bracket", "x", PIV, HP, 1.5)
    # lever: foot, straight arm, eye between the cheeks, thumb plate that also stops on the cheeks
    st += solid("Lever", [(5.0, 9.1, 0.4), (5.0, 7.6, 0), (6.2, F, 0.5), (8.8, F, 0.5), (11.0, 7.9, 1.5), (30, 7.9, 2), (34, 7.0, 2), (41.5, 7.0, 1.5), (43.7, 9.6, 1.0), (62.6, 9.6, 0.5), (62.6, 11.7, 0.8), (57, 11.2, 8), (40, 11.4, 8), (33, 11.1, 8)], bw+1)
    st += plan("Lever", sym([(5.0, 1.3, 0.8), (33, 2.6, 3), (35.5, lw, 1.0), (43.9, lw, 0.7), (43.9, bw, 0.7), (62.6, bw, 1.5)])) + cross("Lever", "y", PIV, HP, 1.55)
    for i in range(5): st += box(f"G{i}", 54.6+1.5*i, 55.3+1.5*i, 6, 10.85, 13, "Lever")
    for i, z in enumerate(SPR): st += [cmd("solid.cylinder", diameter=4.1, height=r6(FIT-3.2), base=[r6(tx(z)), 0, 9.6], axis="Z", operation="cut", targets=["Lever"])]
    st += rod("Pin", PIV, HP, 1.5, -4.5, 9)     # stock 1.5 x 9, 0.1 below the cheeks each side
    bodies = []
    for i, z in enumerate(SPR):                       # as fitted
        n = 5.3; H = FIT-0.51; pts = []
        for k in range(int(n*16)+1):
            a = 2*math.pi*k/16; g = k/(n*16); s = min(1, max(0, (g*n-0.8)/(n-1.6))); pts.append((z+1.6*math.cos(a), 1.6*math.sin(a), 6.655+H*s))
        st += sweep(f"Spring{i}", pts, 0.5); bodies.append(f"Spring{i}")
    return st + look(["Bracket"], "black") + look(["Lever"], "orange") + look(["Pin", *bodies], "steel")

def sweep(name, pts, d, curve="sketch.spline3d"):
    """Wire of diameter d along 3D points (z, y, h)."""
    p = [[r6(tx(a)), r6(y), r6(h)] for a, y, h in pts]
    return [cmd("sketch.create", plane="XY", name="Path"+name), cmd("sketch.options", sketch_3d=True), cmd(curve, points=p), cmd("sketch.finish"),
            cmd("solid.pipe", path_sketch="Path"+name, path=["w1"], diameter=d, operation="new_body", body_name=name)]

# ---- Flexure: the same lever cut from one block. A 0.8 leaf is both hinge and spring; the slot over it closes before it can yield
FL = dict(za=37.5, zb=47.0, lo=6.85, t=0.8, slot=2.0, tail=1.5, stop=0.9)
def flex_half(z): return 2.1 + (min(z, 36)-5)*(4.1-2.1)/31
def flexure():
    f = FL; w = 4.1; top = f['lo']+f['t']; s = top+f['slot']; T = s+f['tail']; r = f['slot']/2
    prof = [(5.0, 8.9, 0.4), (5.0, 7.6, 0), (6.2, F, 0.5), (8.8, F, 0.5), (11.0, 7.7, 1.5), (30, 7.7, 2), (33.5, f['lo'], 2), (f['zb'], f['lo'], 1.0), (f['zb'], 5.7, 0), (Z0-1, 5.7, 0), (Z0-1, LIP, 0), (Z1, LIP, 0),
            (Z1, s-f['stop'], 0), (51.4, s-f['stop'], 0), (51.4, top, 0.3), (f['za']-0.0, top, 0.9), (f['za'], s, 0.9), (62.6, s, 0), (62.6, T+0.4, 0), (57.5, T, 3), (36, T, 12)]
    st = solid("Clip", prof, w+1) + plan("Clip", sym([(5.0, 2.1, 1.0), (36, w, 4), (62.6, w, 1.5)])) + washer("Clip", 7.0, w)
    st += plan("Win", [(39.5, 2.2, 1.9), (51.5, 2.2, 1.9), (51.5, -2.2, 1.9), (39.5, -2.2, 1.9)], "cut", s-0.5, 4, "Clip")      # shows the leaf
    zs = [11.5+4.0*i for i in range(7)]; rail = 1.15; q = 0.95                # lattice between two rails, following the taper
    for i in range(5):
        a, m, b = zs[i], zs[i+1], zs[i+2]; g = 1 if i % 2 else -1; hw = lambda z: flex_half(z)-rail
        st += plan(f"T{i}", [(a+q, g*hw(a+q), 0.55), (b-q, g*hw(b-q), 0.55), (m, -g*(hw(m)-0.75), 0.55)], "cut", 5, 8, "Clip")
    for i in range(4): st += box(f"G{i}", 56.0+1.5*i, 56.7+1.5*i, 6, T-0.2, 13, "Clip")
    return st + look(["Clip"], "black") + fills([(56.0+1.5*i, 56.7+1.5*i) for i in range(4)], T, w)
def fills(zs, T, w):
    st = []
    for i, (a, b) in enumerate(zs): st += gen.block(f"R{i}", a, b, w-0.35, T-0.2, T-0.03, operation="new_body", body_name=f"Grip{i}")
    return st + look([f"Grip{i}" for i in range(len(zs))], "orange")

# ---- Roller: two spring rails and a pair of ball bearings (681XZZ, 1.5 x 4 x 2) for a foot. Rungs every 10 mm from the roller
RO = dict(z=7.5, D=4.0, rail=1.9, t=1.5, rung=1.3)
def roller():
    r = RO; w = 4.1; T = P['clip_top']; u = T-r['t']; h = F+r['D']/2; e = 1.75
    z = r['z']; st = solid("Clip", [(z-e, h+e, 1.7), (z-e, h-e, 1.7), (z+e+0.1, h-e, 1.0), (11.0, u, 1.0), (Z0-1, u, 1.5), (Z0-1, LIP, 0), (Z1, LIP, 0), (Z1, T, 0), (11.2, T, 1.5), (z+e, h+e, 1.0)], w)
    st += washer("Clip", T, w); i = w-r['rail']; g = r['rung']/2
    st += box("Fork", 0, 11.6, i, 3, 14, "Clip")
    stops = [11.6] + [r['z']+10*k for k in (1, 2, 3)] + [47.5]
    for k, (a, b) in enumerate(zip(stops, stops[1:])):
        a += g if k else -1.0; b -= g if k < 3 else 0; st += plan(f"O{k}", [(a, i, 0.8), (b, i, 0.8), (b, -i, 0.8), (a, -i, 0.8)] if k else [(a, i, 0), (b, i, 0.8), (b, -i, 0.8), (a, -i, 0)], "cut", 5, 8, "Clip")
    st += cross("Clip", "x", r['z'], h, 1.5) + rod("Pin", r['z'], h, 1.5, -w, 2*w)
    for k, y in enumerate((-2.05, 0.05)):
        st += rod(f"Roll{k}", r['z'], h, r['D'], y, 2.0) + [cmd("solid.cylinder", diameter=1.5, height=3, base=[r6(tx(r['z'])), y-0.5, h], axis="Y", operation="cut", targets=[f"Roll{k}"])]
    return st + look(["Clip"], "black") + look(["Pin", "Roll0", "Roll1"], "steel")

# ---- Coil: one length of 1.2 spring wire, two coils on a 3 mm pin, straight to a loop at the tip
CO = dict(z=47.9, h=7.95, d=1.2, D=4.5, n=2, tip=7.5, loop=1.6, post=2.35)
def coil():
    k = CO; w = k['post']; R = k['D']/2; y0 = w+0.15+k['d']/2; y1 = y0+k['n']*(k['d']+0.04)
    st = solid("Clip", [(k['z']-2.6, k['h']+2.0, 1.99), (k['z']-2.6, 5.7, 1.2), (Z0-1, 5.7, 0), (Z0-1, LIP, 0), (Z1, LIP, 0), (Z1, k['h']+2.0, 0.8)], w)
    st += washer("Clip", 7.6, w) + rod("Pin", k['z'], k['h'], 3.0, -y1-0.6, 2*y1+1.2) + cross("Clip", "x", k['z'], k['h'], 3.0)
    ht = F+k['d']/2; a0 = math.pi/2                       # angle from the pin's rear side; the wire leaves the top of the coil towards the tip
    N = 20*k['n']; helix = [(k['z']+R*math.cos(a0+2*math.pi*j/20), y0+(y1-y0)*j/N, k['h']+R*math.sin(a0+2*math.pi*j/20)) for j in range(N+1)]
    zt = k['tip']; L = k['loop']; up = lambda q: ht+0.9*math.sin(q)                # the loop lifts, so cloth slides under it
    loop = [(zt-L*math.sin(q), L*math.cos(q), up(q)) for q in [math.pi*j/8 for j in range(9)]]
    st += sweep("Loop", loop, k['d'])
    for nm, s in (("WireL", 1), ("WireR", -1)):
        m = lambda pts: [(z, s*y, h) for z, y, h in pts]
        st += sweep(nm, m(helix), k['d']) + sweep(nm+"arm", m([helix[-1], loop[0]]), k['d'], "sketch.line3d")
    for nm, s in (("TangL", 1), ("TangR", -1)): st += [cmd("solid.cylinder", diameter=k['d'], height=1.6, base=[r6(tx(k['z'])), r6(min(s*y0, s*(y0-1.6))), r6(k['h']+R)], axis="Y", operation="new_body", body_name=nm)]
    return st + look(["Clip"], "black") + look(["Pin", "WireL", "WireR", "WireLarm", "WireRarm", "Loop", "TangL", "TangR"], "steel")

# ---------------------------------------------------------------- the first ideas: straight-sided outlines, on a plate the shape of a taut belt round circles
def hull(circles,n=120):
    pts=sorted({(round(cx+r*math.cos(2*math.pi*i/n),5),round(cy+r*math.sin(2*math.pi*i/n),5)) for cx,cy,r in circles for i in range(n)})
    def half(p):
        o=[]
        for q in p:
            while len(o)>1 and (o[-1][0]-o[-2][0])*(q[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(q[0]-o[-2][0])<=0: o.pop()
            o.append(q)
        return o
    a=half(pts); b=half(pts[::-1]); return a[:-1]+b[:-1]
def join(t, *o): return [cmd("solid.combine", target=t, tools=list(o), operation="join")]
def side(name, pts, w): return solid(name, [(z, h, 0) for z, h in pts], w/2)
def slab(name, pts, z0, z1):                         # (y, h) polygon between two axial positions
    lo, hi = sorted((tx(z0), tx(z1))); return sketch("Y"+name, "YZ", poly(pts), offset=r6(lo)) + [cmd("solid.extrude", distance=r6(hi-lo), operation="new_body", body_name=name)]
def above(name, loops, h0, dh, **op):                # (z, y) polygons
    return sketch("P"+name, "XY", *[poly([(tx(z), y) for z, y in l]) for l in loops]) + [cmd("solid.extrude", distance=dh, start_offset=r6(h0), **op)]
def bore(t):
    lo, hi = sorted((tx(Z0-3), tx(Z1+1))); return sketch("H"+t, "YZ", cmd("sketch.circle.center", center=[0, 0], diameter=8.1), offset=r6(lo)) + [cmd("solid.extrude", distance=r6(hi-lo), operation="cut", targets=[t])]
def end(t, plate, z0, z1, top=8, lip=True):          # the plate under the knob, the lip on the cap's flat, the hole
    return slab("Pl"+t, plate, z0, z1) + join(t, "Pl"+t) + (block("Lip"+t, Z0-1, Z0+.5, 2.2, LIP, top, operation="new_body", body_name="Lip"+t) + join(t, "Lip"+t) if lip else []) + bore(t)
W = lambda h: P['AF']/math.sqrt(3)-(h-F)*2/math.sqrt(3)      # width between the two neighbouring flats, extended upwards

def facet():
    t = 9.1; c = P['AF']/math.sqrt(3)
    st = side("Clip", [(Z1, F), (Z1, t), (7.2, t), (6.5, t-.7), (6.5, F+.4), (6.9, F), (9.5, F), (11.6, 7.7), (Z0-1.2, 7.7), (Z0, 6.7), (Z0, F)], 12)
    st += slab("Tz", [(W(F)/2, F), (W(t)/2, t), (-W(t)/2, t), (-W(F)/2, F)], 0, 60) + [cmd("solid.combine", target="Clip", tools=["Tz"], operation="intersect")]
    return st + end("Clip", [(c, 0), (W(t)/2, t), (-W(t)/2, t), (-c, 0), (-c/2, -F), (c/2, -F)], Z0, Z1) + look(["Clip"], "black")
def ruler():
    t = 9.1; w = 3.7
    st = side("Clip", [(Z1, 6.4), (Z1, t), (5, t), (5, t-1.0), (6.6, F+.3), (7.1, F), (8.6, F), (11.4, 7.8), (Z0-1.2, 7.8), (Z0, 6.6), (Z0, 6.4)], 2*w)
    st += slab("Bv", [(w, 6), (w, 8.5), (w-1.0, t), (-w, t), (-w, 6)], 0, 60) + [cmd("solid.combine", target="Clip", tools=["Bv"], operation="intersect")]
    st += end("Clip", hull([(0, 0, 6.2), (2.7, t-1, 1), (-2.7, t-1, 1)]), Z0, Z1) + look(["Clip"], "black")
    for i in range(1, 41):
        l = 2.6 if i % 10 == 0 else 2.0 if i % 5 == 0 else 1.3
        st += above(f"Ticks{i}", [[(4.9+i, 2.6), (5.1+i, 2.6), (5.1+i, 2.6-l), (4.9+i, 2.6-l)]], t, .02, operation="new_body", body_name=f"Ticks{i}")
    for i in (1, 2, 3, 4):
        st += sketch(f"N{i}", "XY", cmd("sketch.text", text=str(i), at=[r6(tx(5+10*i)), -.3], height=2.1, angle=180, align="center")) + [cmd("solid.extrude", distance=.02, start_offset=t, operation="new_body", body_name=f"Num{i}")]
    return st + look([f"Ticks{i}" for i in range(1, 41)] + [f"Num{i}" for i in (1, 2, 3, 4)], "white")
def rounded(p,r=.7,k=7):    # inward-rounded triangle
    out=[]
    for i in range(3):
        A,B,C=p[i-1],p[i],p[(i+1)%3]; u=[(A[j]-B[j]) for j in(0,1)]; v=[(C[j]-B[j]) for j in(0,1)]; lu=math.hypot(*u); lv=math.hypot(*v); u=[e/lu for e in u]; v=[e/lv for e in v]
        th=math.acos(u[0]*v[0]+u[1]*v[1]); m=[u[0]+v[0],u[1]+v[1]]; lm=math.hypot(*m); cc=[B[j]+m[j]/lm*r/math.sin(th/2) for j in(0,1)]
        p1=[B[j]+u[j]*r/math.tan(th/2) for j in(0,1)]; p2=[B[j]+v[j]*r/math.tan(th/2) for j in(0,1)]; a1=math.atan2(p1[1]-cc[1],p1[0]-cc[0]); a2=math.atan2(p2[1]-cc[1],p2[0]-cc[0]); da=(a2-a1+math.pi)%(2*math.pi)-math.pi
        out+=[(cc[0]+r*math.cos(a1+da*e/k),cc[1]+r*math.sin(a1+da*e/k)) for e in range(k+1)]
    return out
def truss():
    t = 9.2; w = 4.0; y = w-1.2; a = 11.0; n = 10; q = (Z0-3-a)/(n+1); g = .5*math.hypot(q, 2*y)/(2*y)     # struts 1 mm wide between rails of 1.2
    st = side("Clip", [(Z1, 6.4), (Z1, t), (6.3, t), (5.5, t-.8), (5.5, F+.4), (5.9, F), (9.0, F), (11, 7.7), (Z0-1.2, 7.7), (Z0, 6.5), (Z0, 6.4)], 2*w)
    st += end("Clip", hull([(0, 0, 6.2), (3, t-1, 1), (-3, t-1, 1)]), Z0, Z1); wins = []
    for i in range(n): s = 1 if i % 2 else -1; c = a+(i+1)*q; wins.append(rounded([(c-q+g, s*y), (c+q-g, s*y), (c, -s*(y-g*2*y/q))]))
    return st + above("Win", wins, 6.0, 5, operation="cut", targets=["Clip"]) + look(["Clip"], "black")
def ruling():                                        # two blades like the drafting pen's, squeezed by a thumbscrew. The lower one must come up 0.15 to clear this cap
    st = side("Beam", [(Z1-1, 6.4), (Z1-1, 8.3), (33.5, 8.3), (32.5, 7.6), (32.5, 6.8), (Z0-.8, 6.8), (Z0, 6.4)], 5) + end("Beam", hull([(0, 0, 6.2), (1.9, 7.7, .6), (-1.9, 7.7, .6)]), Z0, Z0+1)
    low = [(z, 6.35+(9.1-6.35)*(1-math.cos(math.pi*(z-8)/24))/2) for z in range(8, 33, 2)]; T = 1.0
    st += side("Blade", [(5, 7.1)] + low + [(Z0, 9.1), (Z0+1, 9.1), (Z0+1, 8), (Z1, 8), (Z1, 9.1+T), (32, 9.1+T)] + [(z, h+T) for z, h in reversed(low[1:-1])] + [(8, 6.35+T), (5, 8.0)], 6)
    leaf = [(60, 2.5), (30, 2.5), (24, 2.9), (18, 2.8), (12, 2.0), (8, 1.2), (5, .6)]
    st += above("Leaf", [leaf + [(z, -y) for z, y in reversed(leaf)]], 5, 8, operation="intersect", targets=["Blade"]) + end("Blade", hull([(0, 0, 6.2), (1.9, 9.5, .6), (-1.9, 9.5, .6)]), Z0+1, Z1, lip=False)
    sx = tx(37.5); n = 28; star = [(sx+q*math.cos(math.pi*i/n), q*math.sin(math.pi*i/n)) for i in range(2*n) for q in [3.3 if i % 2 == 0 else 2.95]]
    for b, d in (("Beam", 2.05), ("Blade", 2.9)): st += sketch("Sc"+b, "XY", cmd("sketch.circle.center", center=[r6(sx), 0], diameter=d)) + [cmd("solid.extrude", distance=10, start_offset=6, operation="cut", targets=[b])]
    st += [cmd("solid.cylinder", diameter=2.0, height=4, base=[r6(sx), 0, 6.8], axis="Z", operation="new_body", body_name="Screw")]
    st += sketch("Star", "XY", poly(star)) + [cmd("solid.extrude", distance=2.6, start_offset=10.15, operation="new_body", body_name="Head")] + join("Screw", "Head")
    return st + look(["Beam", "Blade"], "silver") + look(["Screw"], "brass")

IDEAS = dict(lever=lever, flexure=flexure, roller=roller, coil=coil, facet=facet, ruler=ruler, truss=truss, ruling=ruling)
