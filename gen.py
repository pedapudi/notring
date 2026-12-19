#!/usr/bin/env python3
"""Hexagonal drafting-style fountain pen: SolidCraft script generator.

Reference pens: Kaweco Special (octagonal body, flat chamfered ends) and Rhodia scRipt (faceted aluminium body).
All dims mm. Turned parts are half-sections (x axial, y radius) revolved about X, then trimmed to an
N-sided prism. T = (sign, offset) places a part's local x into world x (used by asm.py).
"""
import json, math

P = dict(
    corner=0.45,        # prism corner break: distance cut back along each edge (0 = sharp)
    N=6,                # sides of the body prism (6 = hexagon, 8 = octagon)
    AF=12.7,            # across-flats (body)
    ch_end=1.3,         # chamfer on the closed ends (cap tip)
    ch_seam=1.0,        # chamfer at every joint (cap mouth, collar, barrel shoulder): thin, even reveal
    stub_d=9.8,         # sealing stub OD (section nose, barrel tail)
    det_d=9.4,          # detent groove bottom dia
    det_s=5.0,          # detent centre, from cap-mouth seat plane
    det_w=1.2,
    cap_bore=10.1,
    gl_d=11.1,          # cap O-ring gland bottom dia (ring 9.5 x 0.8)
    gl_w=1.2,
    glA=1.8, glB=5.0,   # gland centres from mouth
    hs_major=7.4, hs_minor=6.9,   # JoWo #6 housing thread M7.4x0.5 (Beaufort Ink tap tt/7.4x0.5)
    sec_bore=7.7, hs_depth=8.0,
    stub_L=22.0, collar_L=5.0, tenon_L=11.0,
    ten_major=10.5, ten_neck=9.6, ring_w=1.4,
    bar_L=74.0, bar_land=10.9, bar_minor=9.7, conv_bore=9.0,
    tail_L=6.0,
    cap_L=47.0, cap_end=1.5,
    key_s=3.4, key_d=1.0,        # cap alignment pin: distance from mouth, diameter
    slot_s=2.6, slot_w=1.3, slot_floor_d=9.3,   # keyway on the stub (floor dia)
)
P['Rc'] = P['AF']/2/math.cos(math.pi/P['N'])   # turned envelope radius (octagon corners)

# Finish palette (render only): dark anodise body, natural-anodise section, steel nib.
FINISH = {
    "Cap":     dict(color="#30343b", pbr=dict(metallic=0.35, roughness=0.45, dielectric_ior=1.5)),
    "Barrel":  dict(color="#30343b", pbr=dict(metallic=0.35, roughness=0.45, dielectric_ior=1.5)),
    "Section": dict(color="#dfe3e8", pbr=dict(metallic=0.2, roughness=0.35, dielectric_ior=1.5)),
    "Pin":     dict(color="#c3c8ce", pbr=dict(metallic=0.5, roughness=0.3, dielectric_ior=1.5)),
    "NibTube": dict(color="#e9ebee", pbr=dict(metallic=0.15, roughness=0.25, dielectric_ior=1.5)),
    "Feed":    dict(color="#141518", pbr=dict(metallic=0.0, roughness=0.55, dielectric_ior=1.5)),
    "Housing": dict(color="#2b2d32", pbr=dict(metallic=0.0, roughness=0.5, dielectric_ior=1.5)),
}
def paint(names):
    return [{"command": "appearance.assign", "params": dict(bodies=[n], **FINISH[n])} for n in names]

T = (1, 0.0)
def tx(x): return T[1] + T[0]*x

def run(steps, name):
    json.dump({"commands": steps}, open(f"build/{name}.json", "w"), indent=1)

def revolve(pts, name):
    """Closed polygon of (x, r) points, local coords."""
    pts = [(tx(x), r) for x, r in pts]
    return [{"command": "sketch.create", "params": {"plane": "XY", "name": "Profile_"+name}},
            {"command": "sketch.line", "params": {"points": [list(p) for p in pts] + [list(pts[0])]}},
            {"command": "sketch.finish", "params": {}},
            {"command": "solid.revolve", "params": {"axis": {"type": "world", "axis": "X"}, "angle": 360, "body_name": name}}]

def octagon(name, x0, x1):
    """Intersect body `name` with an N-sided prism (flat on +Z) between local x0..x1."""
    a = P['AF']/2; n = P['N']; rc = a/math.cos(math.pi/n)
    # vertices at angles 90deg +- 180/n ... so that a flat faces +Z (sketch x=Y, y=Z)
    V = [(rc*math.cos(math.pi/2 + math.pi/n + 2*math.pi*k/n), rc*math.sin(math.pi/2 + math.pi/n + 2*math.pi*k/n)) for k in range(n)]
    t = P['corner']; pts = []
    for k in range(n):
        v, pv, nx = V[k], V[k-1], V[(k+1) % n]
        def toward(o):
            d = math.hypot(o[0]-v[0], o[1]-v[1]); return (v[0]+(o[0]-v[0])/d*t, v[1]+(o[1]-v[1])/d*t)
        pts += [toward(pv), toward(nx)] if t > 0 else [v]
    pts = [[round(x, 6), round(y, 6)] for x, y in pts]
    lo, hi = sorted((tx(x0), tx(x1)))
    return [{"command": "sketch.create", "params": {"plane": "YZ", "offset": lo, "name": "Prism_"+name}},
            {"command": "sketch.line", "params": {"points": pts, "closed": True}},
            {"command": "sketch.finish", "params": {}},
            {"command": "solid.extrude", "params": {"distance": hi-lo, "operation": "intersect", "targets": [name]}}]

def top_cut(name, tag, x0, x1, width, z_floor, targets):
    """Axial keyway on the underside (-Z) flat, floor at z=-z_floor, from local x0..x1."""
    a, b = sorted((tx(x0), tx(x1)))
    w = width/2
    return [{"command": "sketch.create", "params": {"plane": "XY", "offset": -8.0, "name": f"{tag}_{name}"}},
            {"command": "sketch.line", "params": {"points": [[a, w], [b, w], [b, -w], [a, -w]], "closed": True}},
            {"command": "sketch.finish", "params": {}},
            {"command": "solid.extrude", "params": {"distance": 8.0 - z_floor, "direction": "positive", "operation": "cut", "targets": targets}}]

def cap():
    p = P; Rc = p['Rc']; cs = p['ch_seam']; ce = p['ch_end']; rb = p['cap_bore']/2; rg = p['gl_d']/2
    L = p['cap_L']; xe = L - p['cap_end']
    gA, gB, gw = p['glA'], p['glB'], p['gl_w']/2
    pts = [(cs, Rc), (0, Rc-cs), (0, rb+0.6), (0.5, rb), (gA-gw, rb), (gA-gw, rg), (gA+gw, rg), (gA+gw, rb),
           (gB-gw, rb), (gB-gw, rg), (gB+gw, rg), (gB+gw, rb), (xe, rb), (xe, 0), (L, 0), (L, Rc-ce), (L-ce, Rc)]
    st = revolve(pts, "Cap") + octagon("Cap", -1, L+1)
    # alignment pin on the underside flat: dowel pressed into a radial hole, rides in the stub keyway
    zf = p['AF']/2; kx = p['key_s']
    st += [{"command": "sketch.create", "params": {"plane": "XY", "offset": -(zf+0.2), "name": "PinHole"}},
           {"command": "sketch.circle.center", "params": {"center": [tx(kx), 0], "diameter": p['key_d']}},
           {"command": "sketch.finish", "params": {}},
           {"command": "solid.extrude", "params": {"distance": 1.9, "direction": "positive", "operation": "cut", "targets": ["Cap"]}},
           {"command": "sketch.create", "params": {"plane": "XY", "offset": -zf, "name": "PinSk"}},
           {"command": "sketch.circle.center", "params": {"center": [tx(kx), 0], "diameter": p['key_d']}},
           {"command": "sketch.finish", "params": {}},
           {"command": "solid.extrude", "params": {"distance": zf - (p['slot_floor_d']/2 + 0.1), "direction": "positive", "body_name": "Pin"}}]
    return st + paint(["Cap", "Pin"])

def section():
    p = P; rs = p['stub_d']/2; rd = p['det_d']/2; Rc = p['Rc']; ch = p['ch_seam']
    Ls, Lc, Lt = p['stub_L'], p['collar_L'], p['tenon_L']
    xd = Ls - p['det_s']; hw = p['det_w']/2
    rb = p['sec_bore']/2; rm = p['hs_minor']/2
    xc = Ls+Lc; xe = xc+Lt
    rt = p['ten_major']/2; rn = p['ten_neck']/2
    pts = [(0, rm+0.3), (0, rs-0.4), (0.4, rs), (xd-hw-0.3, rs), (xd-hw, rd), (xd+hw, rd), (xd+hw+0.3, rs), (Ls, rs),
           (Ls, Rc-ch), (Ls+ch, Rc), (xc-ch, Rc), (xc, Rc-ch), (xc, rn), (xc+p['ring_w'], rn), (xc+p['ring_w'], rt), (xe-0.5, rt), (xe, rt-0.5),
           (xe, rb), (p['hs_depth'], rb), (p['hs_depth'], rm), (0.3, rm)]
    st = revolve(pts, "Section") + octagon("Section", -1, xe+1)
    st += top_cut("Section", "Key", -0.1, Ls - p['slot_s'], p['slot_w'], p['slot_floor_d']/2, ["Section"])
    return st + paint(["Section"])

def barrel():
    p = P; Rc = p['Rc']; cs = p['ch_seam']; rs = p['stub_d']/2
    L = p['bar_L']; Lt = p['tail_L']; xt = L + Lt
    rl = p['bar_land']/2; rm = p['bar_minor']/2; rc = p['conv_bore']/2
    xl = 2.2; xth = p['tenon_L'] + 0.6; xend = L - 4.0
    pts = [(cs, Rc), (L-cs, Rc), (L, Rc-cs), (L, rs), (xt-0.6, rs), (xt, rs-0.6),
           (xt, 0), (xend, 0), (xend, rc), (xth, rc), (xth, rm), (xl, rm), (xl, rl), (0.4, rl), (0, rl+0.4), (0, Rc-cs)]
    st = revolve(pts, "Barrel") + octagon("Barrel", -1, xt+1)
    st += top_cut("Barrel", "Key", L + p['slot_s'], xt + 0.1, p['slot_w'], p['slot_floor_d']/2, ["Barrel"])
    return st + paint(["Barrel"])

def nib_unit():
    """JoWo #6 nib unit in section-local coords (x=0 at stub tip face, nib points to -x).
    Sourced: housing thread M7.4x0.5, ~35 mm unit, size-6 = ~6 mm nib+feed, ~8.5 mm nib shoulder arc.
    Assumed: housing flange, nib wrap angle (~156 deg), planform, feed fin pitch."""
    st = []
    rF, tN = 2.75, 0.25                       # feed radius, nib sheet thickness  (nib+feed = 6.0 dia)
    tip = -21.0
    st += revolve([(-1.2, 3.05), (-1.2, 4.5), (0, 4.5), (0, 3.7), (8, 3.7), (8, 3.05)], "Housing")
    st += revolve([(13.5, 0), (13.5, 1.6), (8.5, 1.6), (8.5, rF), (-4, rF), (-18.5, 1.3), (-19.5, 1.0), (-19.5, 0)], "Feed")
    # feed comb: slots under the exposed part
    for k in range(11):
        xs = -2.0 - 1.0*k
        st += [{"command": "sketch.create", "params": {"plane": "XY", "offset": -1.5, "name": f"Fin{k}"}},
               {"command": "sketch.line", "params": {"points": [[xs+0.25, 4], [xs-0.25, 4], [xs-0.25, -4], [xs+0.25, -4]], "closed": True}},
               {"command": "sketch.finish", "params": {}},
               {"command": "solid.extrude", "params": {"distance": 3, "direction": "negative", "operation": "cut", "targets": ["Feed"]}}]
    st += revolve([(tip, rF), (6, rF), (6, rF+tN), (tip, rF+tN)], "NibTube")
    pf = [[6, 3.4], [-5.5, 3.4], [-7.5, 3.0], [-9.5, 2.5], [-12, 1.85], [-15.5, 1.2], [-19, 0.7], [tip, 0.45],
          [tip, -0.45], [-19, -0.7], [-15.5, -1.2], [-12, -1.85], [-9.5, -2.5], [-7.5, -3.0], [-5.5, -3.4], [6, -3.4]]
    zc = (rF+tN)*math.cos(math.radians(78))   # keep the upper ~156 deg of the wrap
    st += [{"command": "sketch.create", "params": {"plane": "XY", "name": "NibPlanform"}},
           {"command": "sketch.line", "params": {"points": pf, "closed": True}},
           {"command": "sketch.finish", "params": {}},
           {"command": "solid.extrude", "params": {"distance": 5, "start_offset": zc, "operation": "intersect", "targets": ["NibTube"]}},
           {"command": "sketch.create", "params": {"plane": "XY", "name": "NibSlit"}},
           {"command": "sketch.line", "params": {"points": [[tip-0.1, 0.05], [-12.6, 0.05], [-12.6, -0.05], [tip-0.1, -0.05]], "closed": True}},
           {"command": "sketch.finish", "params": {}},
           {"command": "solid.extrude", "params": {"distance": 5, "start_offset": 0, "operation": "cut", "targets": ["NibTube"]}},
           {"command": "sketch.create", "params": {"plane": "XY", "name": "NibHole"}},
           {"command": "sketch.circle.center", "params": {"center": [-12.3, 0], "diameter": 0.9}},
           {"command": "sketch.finish", "params": {}},
           {"command": "solid.extrude", "params": {"distance": 5, "start_offset": 0, "operation": "cut", "targets": ["NibTube"]}}]
    return st + paint(["Housing", "Feed", "NibTube"])

if __name__ == "__main__":
    run(cap(), "cap"); run(section(), "section"); run(barrel(), "barrel"); run(nib_unit(), "nib")
    print("Rc", round(P['Rc'], 3))
