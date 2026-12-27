#!/usr/bin/env python3
"""Hexagonal drafting-style fountain pen after the Rotring 600: SolidCraft script generator.

Layout, reasons and sources are in DESIGN_NOTES.md. All dims mm.
Turned parts are half-sections (axial, radius) revolved about X, then trimmed to a hexagonal prism.

Local axial coordinates:
  section, nib  x  from the front face of the grip towards the barrel
  barrel        y  from the front hex shoulder (the cap seat) towards the tail
  cap, clip, knob  z  from the cap mouth towards the knob
T = (sign, offset) places a part's local axis into world x (asm.py).
"""
import json, math

P = dict(
    # --- hexagon
    AF=13.0,            # body across flats. The joint sets it: bore 7.7, tenon, M10, spigot, socket, cap. 0.8 walls throughout need 13.32; here spigot and cap get 0.72
    hex_R=1.5,          # long edges rounded: soft in the hand; leaves 0.75 of wall outside the socket corners
    ch=0.2,             # chamfer where parts meet: both sides of each seam, spigot tips, seating ring
    ch_free=0.3,        # chamfer on free edges: cap's top end, clip
    # --- hex key: male spigot at both ends of the barrel, female socket in the cap mouth
    key_AF=11.44, key_d=12.5, key_L=2.5,   # spigot across flats, turned corner diameter, length. Fits are centred for +-0.05 on both parts: 0.02 to 0.22 of play
    soc_AF=11.56, soc_R=1.0, soc_L=4.0, lead=0.9,   # socket; R1.0 suits a 2 mm cutter at this depth (R >= depth/10 + 0.5)
    # --- cap snap and seal: one 9 x 1 O-ring on the section and one on the tail, same place from the seat
    or_id=9.0, or_cs=1.0, or_z=5.7,
    or_groove=9.3, or_w=1.3,          # stretches the ring 3 %; ring in its groove is 11.3 across: it must pass the socket's flats untouched
    cap_bore=10.9,      # squeezes the ring 20 %
    det_d=11.12, det_w=1.4,               # snap groove in the cap bore: ring relaxes to 9 %, never below 4 % at the tolerance limits
    land_d=10.75,       # smooth land each side of the ring; pilots in cap_bore with 0.05 to 0.25 of play
    # --- section
    sec_L=30.0,         # grip face to cap seat
    grip_d=10.45,       # nose and knurl crest: 0.80 of the body, 0.9 wall round the nib unit's collar
    kn_blank=10.25,      # turned diameter before knurling (crest grows to grip_d)
    nose_L=3.2, ring_d=11.39, ring_L=1.2, # smooth nose; seating ring against the barrel spigot
    # nib unit bore, JoWo #6: collar, body, thread (at the BACK of the housing), converter
    col_d=8.6, col_L=2.5, hsg_d=7.65, hsg_L=13.0, thr_L=20.5, conv_front=7.2,
    conv_rear=7.7, conv_step=26.0,        # the converter's 7.3 tube starts about 28 behind the grip face
    ten_L=7.5, ten_neck=9.3, ten_relief=1.0,
    # --- barrel
    bar_L=61.0,         # hexagonal length
    conv_bore=9.0, tail_bore=7.4, bore_end=68.0,   # Schmidt K5 converter: dia 7.9 max, 76 long
    tail_L=18.0, tail_d=10.75, tail_kn_blank=10.5, tail_kn=10.7, tail_end=2.6,
    # --- cap
    hex_L=38.0, band_gap=1.0, band_L=5.0, band_d=12.7,
    neck_d=10.9, neck_end=51.0,           # end face of the neck: the clip's washer sits on it
    groove_d=11.45,                        # shadow groove before the band: 0.9 of wall over the nib bore
    nib_bore=9.6, nib_bore_end=43.5, tip_bore=9.0, tip_bore_end=48.9,   # over the nib's shoulders; its 118 deg cone ends just before the clip flat
    # stub: hollow and plain where the nib's tip is, threaded beyond it, closed at the end. So the nib never meets a thread and the cap is sealed without one.
    stub_bore=6.4, stub_bore_end=54.6, stub_thr=55.3, stub_end=59.0,    # 0.75 of wall round the hole; tip at 53.7; 3.1 of thread engaged, 4 turns
    # --- clip: one 7075 part, a truss whose joints are the 5 mm divisions of a ruler. Scale zero is the tip face.
    # Concave corners cut from the side go through 8 mm, so R1.5 (JLCCNC: R >= depth/10 + 0.5); windows are 1.5 deep, so R0.8.
    plate_t=2.0, plate_R=6.1, plate_f=1.0,          # washer end; its fillets must end below the lip face, or they leave sharp pockets beside the arm
    clip_w=8.2, clip_top=9.35, clip_t=1.5, clip_tip=5.0, clip_r=1.5,   # tip face from the cap mouth
    foot=(6.4, 8.6), foot_pre=0.2,                  # contact land; drawn this much low so it still presses on the cap with +-0.1 on the clip
    lip_L=1.0, flat_r=4.9, flat_play=0.15,          # lip bears on a flat milled on the cap neck; the foot sets the final angle
    rail_mark=2.2, rail_plain=1.4, strut=1.2, win_r=0.8, win_n=6, div=5.0,
    mark_w=1.0, mark_d=0.2, mark_5=1.1, mark_10=1.7,                   # milled divisions, open at the edge
    # --- collar: takes the clip's place on a pen without one. As thick as the clip's washer, because the knob cannot screw 2 mm further on;
    # its skirt covers the neck's flat. As wide as the band, and inside the hexagon, so the pen still lies on its flats.
    cover_bore=11.2, cover_L=1.4,
    # --- knob
    knob_end=63.7, knob_rel=8.2, knob_rel_end=55.5, knob_hole_end=60.3,   # plain entry over the stub and its thread run-out, then a blind tapped hole, 1.2 deeper than its full thread for the tap
    knob_kn_blank=10.7, knob_kn_L=6.7, end_L=1.8, end_depth=0.2,
    # its last step is a hexagon with a ring let into the end: the pen's own section. Corners stay inside the round part, so they are never struck first
    fin_AF=9.0, fin_L=0.8, fin_out=6.6, fin_in=3.2, fin_depth=0.3, fin_ch=0.2,
)
P['Rc'] = P['AF']/math.sqrt(3)            # corner radius of the hexagon = turned envelope

# Threads: nominal, pitch, then the plain diameters the shop files carry: tap drill for the hole, mid-6g blank for the screw.
# The shop cuts threads from the drawing and asks for plain cylinders in the STEP file; MODEL_THREADS cuts the real helices.
# The nib unit is M7.4 with a plain 6.9 end that must pass the thread. Makers find M7.4 taps tight and M7.5 x 0.5 good, so the hole is M7.5.
# The owner taps it; the shop leaves the plain drill size.
THREADS = dict(nib=dict(d=7.5, P=0.5, drill=7.0), unit=dict(d=7.4, P=0.5, blank=7.33), grip=dict(d=10, P=0.5, drill=9.529, blank=9.93), knob=dict(d=8, P=0.75, drill=7.25, blank=7.9))
for _t in THREADS.values(): _t['name'] = f"M{_t['d']}x{_t['P']}"
P.update(thr_minor=THREADS['nib']['drill'], ten_major=THREADS['grip']['blank'], ten_minor=THREADS['grip']['drill'],
         m8_major=THREADS['knob']['blank'], m8_minor=THREADS['knob']['drill'])
MODEL_THREADS = False

# JoWo #6 nib outline: (distance from the tip, half width), read off the FPnibs drawing. 23.7 stand out of the grip.
NIB = [(0, 0.1), (2, 0.6), (4, 1.34), (6, 2.22), (7, 2.7), (8, 3.21), (9, 3.74), (10, 4.22), (11, 4.53)]

FINISHES = {   # render only
    "silver": dict(color="#dfe2e6", pbr=dict(metallic=0.12, roughness=0.42, dielectric_ior=1.5)),
    "black":  dict(color="#26282b", pbr=dict(metallic=0.25, roughness=0.50, dielectric_ior=1.5)),
    "steel":  dict(color="#eceef0", pbr=dict(metallic=0.12, roughness=0.22, dielectric_ior=1.5)),
    "plastic": dict(color="#121315", pbr=dict(metallic=0.0, roughness=0.5, dielectric_ior=1.5)),
    "white":  dict(color="#f4f4f2", pbr=dict(metallic=0.0, roughness=0.5, dielectric_ior=1.5)),
    # enamel. Blue: the pen's own rings. Orange: where a clip is pressed. Yellow: a scale to read
    **{n: dict(color=c, pbr=dict(metallic=0.0, roughness=0.45, dielectric_ior=1.5)) for n, c in (("blue", "#1450c8"), ("orange", "#f26a12"), ("yellow", "#f7c600"))},
}
BODY = "silver"
END = ("EndRing", "EndDisc")               # enamel
METAL = ("Cap", "Knob", "Collar", "Section", "Barrel")
def paint(names):
    other = "black" if BODY == "silver" else "silver"
    look = lambda n: FINISHES[BODY if n in METAL or n.startswith("Knurl") else other if n == "Clip" else
                              ("plastic" if other == "silver" else "yellow" if n.startswith("ClipFill") else "white") if n.startswith("Clip") else
                              "blue" if n in END else "steel" if n == "Nib" else "plastic"]
    return [cmd("appearance.assign", bodies=[n], **look(n)) for n in names]

# ---------------------------------------------------------------- helpers
T = (1, 0.0)
def tx(x): return T[1] + T[0]*x
def cmd(command, /, **params): return {"command": command, "params": params}
def r6(v): return round(v, 6)

def sketch(name, plane, *steps, **kw):
    return [cmd("sketch.create", plane=plane, name=name, **kw), *steps, cmd("sketch.finish")]
def poly(pts): return cmd("sketch.line", points=[[r6(a), r6(b)] for a, b in pts], closed=True)

def revolve(pts, name):
    """Closed (axial, radius) polygon in local coordinates, revolved about X."""
    return sketch("Profile_"+name, "XY", poly([(tx(x), r) for x, r in pts])) + [
        cmd("solid.revolve", axis={"type": "world", "axis": "X"}, angle=360, body_name=name)]

def hexagon(AF, brk=0.0, R=0.0):
    """Sketch steps on YZ for a hexagon with flats on +-Z; corners cut back by brk, or rounded to R."""
    rc = AF/math.sqrt(3)
    V = [(rc*math.cos(math.radians(60*k)), rc*math.sin(math.radians(60*k))) for k in range(6)]
    if not (R or brk): return [poly(V)]
    t = R*math.tan(math.radians(30)) if R else brk
    along = lambda a, b: (a[0]+(b[0]-a[0])/rc*t, a[1]+(b[1]-a[1])/rc*t)   # side length = rc
    ends = [(along(V[k], V[k-1]), along(V[k], V[(k+1) % 6])) for k in range(6)]
    if not R:
        return [poly([p for e in ends for p in e])]
    m = (rc - R*(2/math.sqrt(3) - 1))/rc                                  # arc midpoint on the corner ray
    st = []
    for k in range(6):
        st.append(cmd("sketch.arc.three_point", start=list(ends[k][0]), through=[V[k][0]*m, V[k][1]*m], end=list(ends[k][1])))
        st.append(cmd("sketch.line", points=[list(ends[k][1]), list(ends[(k+1) % 6][0])]))
    return st

def prism(name, x0, x1, op, target, **hexargs):
    lo, hi = sorted((tx(x0), tx(x1)))
    return sketch("Hex_"+name, "YZ", *hexagon(**hexargs), offset=r6(lo)) + [
        cmd("solid.extrude", distance=r6(hi-lo), operation=op, targets=[target])]

def hex_chamfer(body, x, c):
    """Chamfer the whole rounded outline of the body's hexagon at its end x: one pick, the chain is tangent."""
    return [cmd("solid.chamfer", edges=[[r6(tx(x)), 0, P['AF']/2]], distance=c, body=body)]

def unit(a, b, c):
    """Unit vector from c towards the middle of a and b."""
    dx, dy = (a[0]+b[0])/2 - c[0], (a[1]+b[1])/2 - c[1]; n = math.hypot(dx, dy); return dx/n, dy/n

def outline(pts):
    """Sketch steps for a closed polygon of (x, y, corner radius)."""
    n = len(pts); ends = []; st = []
    for i, (x, y, R) in enumerate(pts):
        if not R: ends.append(((x, y), None, (x, y))); continue
        u, v = [(q[0]-x, q[1]-y) for q in (pts[i-1], pts[(i+1) % n])]; lu, lv = math.hypot(*u), math.hypot(*v)
        half = math.acos((u[0]*v[0] + u[1]*v[1])/lu/lv)/2; d = R/math.tan(half)
        a, b = (x+u[0]/lu*d, y+u[1]/lu*d), (x+v[0]/lv*d, y+v[1]/lv*d); e = unit(a, b, (x, y)); m = R/math.sin(half) - R
        ends.append((a, (x+e[0]*m, y+e[1]*m), b))
    for i, (a, m, b) in enumerate(ends):
        if m: st.append(cmd("sketch.arc.three_point", start=[r6(v) for v in a], through=[r6(v) for v in m], end=[r6(v) for v in b]))
        st.append(cmd("sketch.line", points=[[r6(v) for v in b], [r6(v) for v in ends[(i+1) % n][0]]]))
    return st

def block(name, x0, x1, half, z0, z1, **op):
    """Box from axial x0 to x1, y = +-half, height z0 to z1."""
    lo, hi = sorted((tx(x0), tx(x1)))
    return sketch("Box_"+name, "YZ", poly([(-half, z0), (half, z0), (half, z1), (-half, z1)]), offset=r6(lo)) + [
        cmd("solid.extrude", distance=r6(hi-lo), **op)]

def thread(body, key, cls, x, r, start, length):
    """Cut the helix (6H in a hole, 6g on a screw, at mid-tolerance) in the cylinder of radius r at x, from the end at `start`."""
    if not MODEL_THREADS: return []
    return [cmd("solid.thread", face=[r6(tx(x)), r6(r), 0], designation=THREADS[key]['name'], modeled=True, length=length,
                **{"class": cls, "from": [r6(tx(start)), r6(r), 0]})]

def oring(name, z):
    p = P; r = (p['or_groove'] + p['or_cs'])/2
    return sketch("Ring_"+name, "XY", cmd("sketch.circle.center", center=[r6(tx(z)), r6(r)], diameter=p['or_cs'])) + [
        cmd("solid.revolve", axis={"type": "world", "axis": "X"}, angle=360, body_name=name)] + paint([name])

def groove(z, r):
    """Outer-profile points of an O-ring groove centred at z in a land of radius r."""
    h, g = P['or_w']/2, P['or_groove']/2
    return [(z-h, r), (z-h, g), (z+h, g), (z+h, r)]

# ---------------------------------------------------------------- parts
def section():
    p = P; S = p['sec_L']; rg = p['grip_d']/2; rk = p['kn_blank']/2; rl = p['land_d']/2
    x_ring = S - p['key_L'] - p['ring_L']; x_ten = S - p['key_L']; x_end = x_ten + p['ten_L']
    x_land = S - p['or_z'] - 2.0
    outer = [(0, rg-0.4), (0.4, rg), (p['nose_L'], rg), (p['nose_L'], rk), (x_land-0.5, rk), (x_land, rl),
             *groove(S-p['or_z'], rl), (x_ring, rl), (x_ring, p['ring_d']/2-p['ch']), (x_ring+p['ch'], p['ring_d']/2), (x_ten-p['ch'], p['ring_d']/2), (x_ten, p['ring_d']/2-p['ch']),
             (x_ten, p['ten_neck']/2), (x_ten+p['ten_relief'], p['ten_neck']/2), (x_ten+p['ten_relief'], p['ten_major']/2),
             (x_end-0.5, p['ten_major']/2), (x_end, p['ten_major']/2-0.35)]
    rc, rh, rm, rv = p['col_d']/2, p['hsg_d']/2, p['thr_minor']/2, p['conv_front']/2
    inner = [(x_end, p['conv_rear']/2), (p['conv_step'], p['conv_rear']/2), (p['conv_step'], rv), (p['thr_L'], rv), (p['thr_L'], rm), (p['hsg_L']+0.4, rm), (p['hsg_L'], rh), (p['col_L'], rh), (p['col_L'], rc), (0, rc)]
    return (revolve(outer + inner, "Section") + thread("Section", "grip", "6g", x_ten+5, p['ten_major']/2, x_end-0.5, p['ten_L']-p['ten_relief']-0.5)
            + thread("Section", "nib", "6H", 17, rm, p['thr_L'], p['thr_L']-p['hsg_L']-0.4) + paint(["Section"]))

def barrel():
    p = P; Rc = p['Rc']; L = p['bar_L']; k = p['key_L']; rk = p['key_d']/2
    rt = p['tail_d']/2; xe = L + p['tail_L']; rm = p['ten_minor']/2; rb = p['conv_bore']/2; rtb = p['tail_bore']/2
    thr = p['ten_L'] - k + 3.0                # 3 mm of run-out past the tenon
    pts = [(0, Rc), (L, Rc), (L, rt), *groove(L+p['or_z'], rt), (L+p['or_z']+1.2, rt),
           (L+p['or_z']+1.2, p['tail_kn_blank']/2), (xe-p['tail_end'], p['tail_kn_blank']/2), (xe-p['tail_end'], p['tail_kn']/2),
           (xe-0.6, p['tail_kn']/2), (xe, p['tail_kn']/2-0.6), (xe, 0), (p['bore_end'], 0), (p['bore_end'], rtb), (L-1.0, rtb), (L-2.0, rb),
           (thr, rb), (thr, rm), (0, rm)]
    st = revolve(pts, "Barrel") + prism("Barrel", -1, xe+1, "intersect", "Barrel", AF=p['AF'], R=p['hex_R']) + hex_chamfer("Barrel", 0, p['ch']) + hex_chamfer("Barrel", L, p['ch'])
    # the same hexagonal key at both ends
    for nm, root, tip, bore in (("KeyF", 0, -k, [(-k, 5.05), (0.45-k, rm), (0, rm)]),      # thread lead-in
                                ("KeyT", L, L+k, [(L+k, rtb), (L, rtb)])):
        s = 0.3 if tip < root else -0.3
        st += revolve([(root, rk), (tip+s, rk), (tip, rk-0.3)] + bore, nm)
        st += prism(nm, min(root, tip)-1, max(root, tip)+1, "intersect", nm, AF=p['key_AF'])
        st += [cmd("solid.chamfer", edges=[[r6(tx(tip)), r6(p['key_AF']/2*math.cos(a)), r6(p['key_AF']/2*math.sin(a))] for a in (math.radians(30+60*i) for i in range(6))],
                   distance=p['ch'], tangent_chain=False, body=nm)]
        st += [cmd("solid.combine", target="Barrel", tools=[nm], operation="join")]
    return st + thread("Barrel", "grip", "6H", 5, rm, 0.45-k, p['ten_L']+0.5) + paint(["Barrel"])

def cap():
    p = P; Rc = p['Rc']; rb = p['cap_bore']/2; rs = p['soc_AF']/2; rd = p['det_d']/2; H = p['hex_L']
    w = p['det_w']/2; zo = p['or_z']; b0 = H + p['band_gap']; b1 = b0 + p['band_L']; rn = p['neck_d']/2; ze = p['neck_end']
    rw = p['nib_bore']/2; rt = p['tip_bore']/2; rm = p['m8_major']/2; rs2 = p['stub_bore']/2; COT = math.tan(math.radians(59)); step = p['sec_L'] + 2.5
    outer = [(0, Rc), (H, Rc), (H, p['groove_d']/2), (b0, p['groove_d']/2), (b0, p['band_d']/2-0.2), (b0+0.2, p['band_d']/2),
             (b1-0.4, p['band_d']/2), (b1, p['band_d']/2-0.4), (b1, rn), (ze, rn)]
    inner = [(ze, rm), (p['stub_end']-0.4, rm), (p['stub_end'], rm-0.4), (p['stub_end'], 0), (p['stub_bore_end']+rs2/COT, 0), (p['stub_bore_end'], rs2), (p['tip_bore_end']+(rt-rs2)/COT, rs2), (p['tip_bore_end'], rt), (p['nib_bore_end'], rt), (p['nib_bore_end'], rw), (step+rb-rw, rw), (step, rb),
             (zo+w, rb), (zo+w-0.15, rd), (zo-w+0.15, rd), (zo-w, rb), (p['soc_L']+p['lead'], rb), (p['soc_L'], rs), (0, rs)]     # `lead`: 20 deg ramp that squeezes the ring
    return (revolve(outer + inner, "Cap") + prism("Cap", -1, p['stub_end']+1, "intersect", "Cap", AF=p['AF'], R=p['hex_R']) + hex_chamfer("Cap", 0, p['ch']) + hex_chamfer("Cap", H, p['ch_free'])
            + prism("Socket", -1, p['soc_L'], "cut", "Cap", AF=p['soc_AF'], R=p['soc_R'])
            + block("NeckFlat", ze-p['lip_L']-0.2, ze, 4, p['flat_r'], 9, operation="cut", targets=["Cap"])
            + [cmd("solid.chamfer", edges=[[tx(ze), 0, p['flat_r']]], distance=0.3, body="Cap")]
            + thread("Cap", "knob", "6g", ze+2, rm, p['stub_end']-0.4, p['stub_end']-0.4-p['stub_thr']) + paint(["Cap"]))

def clip_side(pre):
    """Side profile (axial, height, corner radius)."""
    p = P; F = p['AF']/2 - pre; t = p['clip_top']; u = t - p['clip_t']; z0 = p['neck_end']; zt = p['clip_tip']; a, b = p['foot']; R = p['clip_r']
    return [(zt, t, 0), (zt, t-1.0, 0), (a, F, 0.4), (b, F, 0.4), (b+(u-F)*1.4, u, R), (z0-p['lip_L'], u, R),
            (z0-p['lip_L'], p['flat_r']+p['flat_play'], 0), (z0+p['plate_t'], p['flat_r']+p['flat_play'], 0), (z0+p['plate_t'], t, 0)]

def clip_windows():
    """Triangles between the rails (axial, y, corner radius). Struts meet the marked rail (-y) at the tens, the plain rail at the fives."""
    p = P; q = p['div']; lo = -p['clip_w']/2 + p['rail_mark']; hi = p['clip_w']/2 - p['rail_plain']; H = hi - lo
    g = p['strut']/2*math.hypot(q, H)/H; v = g*H/q; out = []           # inset that leaves half a strut each side
    for i in range(p['win_n']):
        c = p['clip_tip'] + (i+2)*q; base, apex = (hi, lo+v) if i % 2 == 0 else (lo, hi-v)
        out.append([(c-q+g, base, p['win_r']), (c+q-g, base, p['win_r']), (c, apex, p['win_r'])])
    return out

def clip_marks_at():
    """(distance from the tip, length) of the milled divisions."""
    return [(d, P['mark_5'] if d % 10 else P['mark_10']) for d in range(5, 45, 5)]

def clip_slots(name, h, dh, over, **op):
    """The milled divisions: slots open at the marked edge (run `over` past it), with the round end the cutter leaves."""
    p = P; r = p['mark_w']/2; y0 = -p['clip_w']/2; q = lambda a, y: [r6(tx(a)), r6(T[0]*y)]; st = []
    for d, l in clip_marks_at():
        a = p['clip_tip'] + d; y1 = y0 + l - r
        st += [cmd("sketch.line", points=[q(a-r, y1), q(a-r, y0-over), q(a+r, y0-over), q(a+r, y1)]),
               cmd("sketch.arc.three_point", start=q(a+r, y1), through=q(a, y1+r), end=q(a-r, y1))]
    return sketch(name, "XY", *st) + [cmd("solid.extrude", distance=dh, start_offset=r6(h), **op)]

LASER = [(d, 0.8) for d in range(1, 41) if d % 5]                       # optional millimetres: distance from the tip, length
LASER_W, LASER_EDGE = 0.2, 0.4                                          # line width, distance from the edge
def clip_laser():
    """Laser marks as rectangles (axial, y)."""
    y = -P['clip_w']/2 + LASER_EDGE; z = P['clip_tip']; w = LASER_W/2
    return [[(z+d-w, y), (z+d+w, y), (z+d+w, y+l), (z+d-w, y+l)] for d, l in LASER]

def on_top(name, loops, h, dh, **op):
    """Outlines in (axial, y) on a level h. y turns with the part, so a cap facing either way is the same part, not its mirror image."""
    turn = lambda q: (r6(tx(q[0])), r6(T[0]*q[1]), *q[2:])
    steps = [c for l in loops for c in (outline([turn(q) for q in l]) if len(l[0]) == 3 else [poly([turn(q) for q in l])])]
    return sketch(name, "XY", *steps) + [cmd("solid.extrude", distance=dh, start_offset=r6(h), **op)]

def washer(w, t):
    """The knob end every clip shares: a disc with a neck of half width w up to height t, joined to body Clip, and the hole for the cap's stub."""
    p = P; z0 = p['neck_end']; z1 = z0 + p['plate_t']; R = p['plate_R']; f = p['plate_f']
    # the neck meets the disc in a fillet tangent to both: its centre is f outside each
    yc = w + f; hc = math.sqrt((R+f)**2 - yc**2); k = R/(R+f); m = lambda a, b, c: tuple(c_ + f*d for c_, d in zip(c, unit(a, b, c)))
    pa, pb = (yc*k, hc*k), (w, hc); mid = m(pa, pb, (yc, hc)); flip = lambda q: [r6(-q[0]), r6(q[1])]; arc = "sketch.arc.three_point"
    st = sketch("ClipPlate", "YZ", cmd(arc, start=[r6(v) for v in pa], through=[r6(v) for v in mid], end=[r6(v) for v in pb]),
                 cmd("sketch.line", points=[[w, r6(hc)], [w, t], [-w, t], [-w, r6(hc)]]),
                 cmd(arc, start=flip(pb), through=flip(mid), end=flip(pa)), cmd(arc, start=flip(pa), through=[0, -R], end=[r6(v) for v in pa]),
                 offset=r6(min(tx(z0), tx(z1)))) + [cmd("solid.extrude", distance=p['plate_t'], operation="new_body", body_name="Washer"),
                 cmd("solid.combine", target="Clip", tools=["Washer"], operation="join")]
    st += sketch("KnobHole", "YZ", cmd("sketch.circle.center", center=[0, 0], diameter=8.1), offset=r6(min(tx(z0-2), tx(z1+1)))) + [
        cmd("solid.extrude", distance=p['plate_t']+3, operation="cut", targets=["Clip"])]
    return st, hc, mid

def clip(pre=None):
    """pre = 0 draws it as it sits on the cap (assemblies); otherwise the free shape the shop cuts."""
    p = P; z0 = p['neck_end']; z1 = z0 + p['plate_t']; w = p['clip_w']/2; t = p['clip_top']; R = p['plate_R']
    side = clip_side(p['foot_pre'] if pre is None else pre)
    st = sketch("ClipSide", "XZ", *outline([(tx(a), -h, rr) for a, h, rr in side])) + [
        cmd("solid.extrude", distance=p['clip_w'], direction="symmetric", operation="new_body", body_name="Clip")]
    plate, hc, mid = washer(w, t); st += plate
    st += on_top("Windows", clip_windows(), t-p['clip_t']-1, p['clip_t']+2, operation="cut", targets=["Clip"])
    st += clip_slots("Divisions", t-p['mark_d'], 1, 0.5, operation="cut", targets=["Clip"])
    nk = (w, (hc + p['flat_r'] + p['flat_play'])/2)                        # the short side between the washer's fillet and the lip face
    c = p['ch_free']; z = lambda a: r6(tx(a)); Y = lambda y: r6(T[0]*y); za = (p['clip_tip']+z0)/2; ch = lambda edges, d, **k: cmd("solid.chamfer", edges=edges, distance=d, body="Clip", **k)
    # both lower outlines from tip to lip; the knob end's whole outline with the top edge on the plain side.
    # The marked edge and the tip face stay square: they are the scale. The washer's inner face too: a cutter cannot follow it up under the lip.
    st += [ch([[z(za), y, t-p['clip_t']] for y in (-w, w)], c),
           ch([[z(za), Y(w), t], [z(z1), 0, t], [z(z1), 0, -R]] + [[z(z1), s*q[0], r6(q[1])] for s in (-1, 1) for q in (mid, nk, (w, (hc+t)/2))], c, tangent_chain=False)]
    st += [ch([[z((a[0]+b[0])/2), Y(a[1]), t]], p['ch']) for a, b, _ in clip_windows()]
    # pocket-side corner of the tip; the marked side stays square because it is the scale's zero
    st += [cmd("solid.fillet", edges=[[r6(tx(p['clip_tip'])), r6(T[0]*w), t-0.5]], radius=2.0, body="Clip")]
    return st + paint(["Clip"])

CLIP_MARKS = [n if i == 0 else f"{n} ({i+1})" for n, c in (("ClipFill", 8), ("ClipLaser", len(LASER))) for i in range(c)]
def clip_marks():
    """Paint in the milled divisions and the optional laser millimetres: assemblies only."""
    p = P; t = p['clip_top']
    st = clip_slots("Fill", t-p['mark_d'], p['mark_d'], 0, operation="new_body", body_name="ClipFill")
    return st + on_top("Laser", clip_laser(), t, 0.02, operation="new_body", body_name="ClipLaser") + paint(CLIP_MARKS)

def collar():
    p = P; z0 = p['neck_end']; z1 = z0 + p['plate_t']; a = z0 - p['cover_L']; r = p['band_d']/2; c = p['ch_free']
    return revolve([(a, p['cover_bore']/2), (a, r-c), (a+c, r), (z1-c, r), (z1, r-c), (z1, 4.05), (z0, 4.05), (z0, p['cover_bore']/2)], "Collar") + paint(["Collar"])

def knob():
    p = P; z0 = p['neck_end'] + p['plate_t']; ze = p['knob_end']; r = p['neck_d']/2; k0 = z0 + 0.5; k1 = k0 + p['knob_kn_L']
    r0 = k1 + 0.4; r1 = r0 + p['end_L']; rf = r - p['end_depth']; rb = p['m8_minor']/2; rr = p['knob_rel']/2; zr = p['knob_rel_end']; zh = p['knob_hole_end']
    zf = ze - p['fin_L']; c = p['fin_ch']; a = p['fin_AF']/2; ra = 2*a/math.sqrt(3); ro, ri, zg = p['fin_out']/2, p['fin_in']/2, ze-p['fin_depth']
    pts = [(z0, rr), (z0, r), (k0, r), (k0, p['knob_kn_blank']/2), (k1, p['knob_kn_blank']/2), (k1, r),
           (r0, r), (r0, rf), (r1, rf), (r1, r), (zf-c, r), (zf, r-c), (zf, ra), (ze, ra), (ze, ro), (zg, ro), (zg, ri), (ze, ri), (ze, 0), (zh+rb/math.tan(math.radians(59)), 0), (zh, rb), (zr, rb), (zr, rr)]
    # turned round first, then six flats milled down to the step, then the edges broken
    hexa = [[r6(ra*math.cos(math.pi*k/3)), r6(ra*math.sin(math.pi*k/3))] for k in range(6)]
    st = revolve(pts, "Knob") + sketch("Flats", "YZ", poly(hexa), cmd("sketch.circle.center", center=[0, 0], diameter=2*r), offset=r6(min(tx(zf), tx(ze)))) + [
        cmd("solid.extrude", distance=p['fin_L'], operation="cut", targets=["Knob"]),
        cmd("solid.chamfer", edges=[[r6(tx(ze)), r6(a*math.cos(math.pi*(k+.5)/3)), r6(a*math.sin(math.pi*(k+.5)/3))] for k in range(6)], distance=c, body="Knob")]
    return st + thread("Knob", "knob", "6H", zr+2, rb, zr, p['stub_end']+0.1-zr) + paint(["Knob"])

def end_ring():
    """The enamel in the knob's two grooves: assemblies only, so knob.step holds one solid."""
    p = P; r = p['neck_d']/2; r0 = p['neck_end'] + p['plate_t'] + 0.5 + p['knob_kn_L'] + 0.4
    return revolve([(r0, r-p['end_depth']), (r0+p['end_L'], r-p['end_depth']), (r0+p['end_L'], r), (r0, r)], "EndRing") + revolve([
        (p['knob_end']-p['fin_depth'], p['fin_in']/2), (p['knob_end'], p['fin_in']/2), (p['knob_end'], p['fin_out']/2), (p['knob_end']-p['fin_depth'], p['fin_out']/2)], "EndDisc") + paint(END)

# Side view from two photos of different units, FPnibs' and Goulet's, which agree to about 0.15 mm in height; the edges are from Goulet's, the squarer view.
# The nib lies along the feed: its top runs almost parallel to the axis, and the tip is well above it.
NIB_SEC = [(-0.7, 3.4, 3.0, 0.35), (-12.7, 4.53, 2.75, -0.1), (-23.5, 1.0, 2.3, 2.2)]   # x, half width, height of the top line, height of the edges
FEED_LOW = [(-0.7, -2.65), (-4.9, -2.5), (-8.7, -2.0), (-13.2, -1.0), (-16.4, 0.1), (-19.6, 1.95)]   # underside, meeting the nib 4 behind the tip
def nib_height(d, w=0.0):
    """Height of the nib's top surface d behind the tip, w off the middle."""
    x = d - 23.7; a, b = (NIB_SEC[0], NIB_SEC[1]) if x > NIB_SEC[1][0] else (NIB_SEC[1], NIB_SEC[2]); f = (x-a[0])/(b[0]-a[0])
    top = a[2] + f*(b[2]-a[2]); R = [(q[1]**2 + (q[2]-q[3])**2)/2/(q[2]-q[3]) for q in (a, b)]; R = R[0] + f*(R[1]-R[0])
    return top - R + math.sqrt(R*R - w*w)

def nib_unit():
    """JoWo #6 nib unit, reference geometry: outline from the FPnibs drawing (DESIGN_NOTES.md), side view from their photo."""
    lip, tip, t = -0.7, -23.7, 0.25; arc = "sketch.arc.three_point"
    st = revolve([(lip, 0.6), (lip, 4.5), (0, 4.5), (0, 4.22), (2.0, 4.22), (2.0, 3.75), (12.6, 3.75), (12.6, 3.7), (17.0, 3.7),
                  (17.0, 3.4), (20.1, 3.4), (20.1, 1.15), (24.1, 1.15), (24.1, 0.6)], "Housing")
    def arcs(name, r_in, close):                                         # one cross-section of the nib per station
        out = []
        for k, (x, w, top, edge) in enumerate(NIB_SEC):
            R = (w*w + (top-edge)**2)/2/(top-edge); zc = top - R; a = min(math.asin(min(1, w/R)) + 0.09, 1.35)
            p = lambda r, q: [r6(r*math.sin(q)), r6(zc + r*math.cos(q))]
            out += sketch(f"{name}{k}", "YZ", cmd(arc, start=p(R-t, -a), through=p(R-t, 0), end=p(R-t, a)), *close(p, R, a), offset=x)
        return out + [cmd("solid.loft", sections=[{"sketch": f"{name}{k}"} for k in range(len(NIB_SEC))], operation="new_body", body_name=name)]
    st += arcs("Nib", t, lambda p, R, a: [cmd("sketch.line", points=[p(R-t, a), p(R, a)]), cmd(arc, start=p(R, a), through=p(R, 0), end=p(R, -a)), cmd("sketch.line", points=[p(R, -a), p(R-t, -a)])])
    side = [(lip, 3.4)] + [(tip+d, w) for d, w in reversed(NIB)]
    st += sketch("NibPlan", "XY", *[cmd("sketch.spline.fit_point", points=[[r6(x), r6(s*w)] for x, w in side[1:]]) for s in (1, -1)],
                 *[cmd("sketch.line", points=[[r6(x), r6(s*w)] for x, w in side[:2]]) for s in (1, -1)],
                 cmd("sketch.line", points=[[lip, 3.4], [lip, -3.4]]), cmd("sketch.line", points=[[tip, NIB[0][1]], [tip, -NIB[0][1]]])) + [
        cmd("solid.extrude", distance=8, start_offset=-1, operation="intersect", targets=["Nib"])]
    cut = [cmd("solid.extrude", distance=8, operation="cut", targets=["Nib"])]
    st += sketch("NibSlit", "XY", poly([(tip-0.1, 0.05), (-12.5, 0.05), (-12.5, -0.05), (tip-0.1, -0.05)])) + cut
    st += sketch("NibHole", "XY", cmd("sketch.circle.center", center=[-12.3, 0], diameter=0.9)) + cut
    st += [cmd("solid.sphere", center=[tip+0.35, 0, NIB_SEC[-1][2]-0.2], diameter=0.7, operation="new_body", body_name="Tipping"), cmd("solid.combine", target="Nib", tools=["Tipping"], operation="join")]
    # feed: underside curve, plan taper and a round belly, fins cut from below, then fitted under the nib
    low = [[x, -z] for x, z in FEED_LOW]
    st += sketch("FeedSide", "XZ", cmd("sketch.spline.fit_point", points=low), cmd("sketch.line", points=[low[-1], [low[-1][0], -3.2], [lip, -3.2], low[0]])) + [
        cmd("solid.extrude", distance=6.4, direction="symmetric", operation="new_body", body_name="Feed")]
    st += revolve([(-20, 0), (lip, 0), (lip, 3.1), (-20, 3.1)], "FeedRound") + [cmd("solid.combine", target="Feed", tools=["FeedRound"], operation="intersect")]
    plan = [(lip, 3.1), (-10.5, 3.1), (-19.8, 0.8)]
    st += sketch("FeedPlan", "XY", poly(plan + [(x, -y) for x, y in reversed(plan)]), offset=-4) + [cmd("solid.extrude", distance=8, operation="intersect", targets=["Feed"])]
    for k in range(11):
        xs = -1.9 - k
        slot = lambda y0, y1: poly([(xs-0.25, y0), (xs+0.25, y0), (xs+0.25, y1), (xs-0.25, y1)])          # round a solid core
        for nm, z, loops in (("Fin", 0.3, [slot(1.5, 4), slot(-4, -1.5)]), ("FinLow", -1.3, [slot(-4, 4)])):
            st += sketch(f"{nm}{k}", "XY", *loops, offset=z) + [cmd("solid.extrude", distance=4, direction="negative", operation="cut", targets=["Feed"])]
    st += arcs("Over", t, lambda p, R, a: [cmd("sketch.line", points=[p(R-t, a), [6, p(R-t, a)[1]], [6, 8], [-6, 8], [-6, p(R-t, -a)[1]], p(R-t, -a)])]) + [
        cmd("solid.combine", target="Feed", tools=["Over"], operation="cut")]
    return st + thread("Housing", "unit", "6g", 15, 3.7, 17.0, 4.0) + paint(["Housing", "Feed", "Nib"])

# ---------------------------------------------------------------- knurls (renders only; the shop gets a callout)
def knurl_zones():
    """name -> (part, start, length, crest radius), local coordinates."""
    p = P; L = p['bar_L']; k0 = p['neck_end'] + p['plate_t'] + 0.5; t0 = L + p['or_z'] + 1.2
    return {"KnurlGrip": ("section", p['nose_L'], p['sec_L']-p['or_z']-2.5-p['nose_L'], p['grip_d']/2),
            "KnurlTail": ("barrel", t0, L+p['tail_L']-p['tail_end']-t0, p['tail_kn']/2),
            "KnurlKnob": ("cap", k0, p['knob_kn_L'], p['neck_d']/2)}

def knurl(name, pitch=0.95, depth=0.25, helix=30, bore=4.6):
    """Diamond knurl as a right-twisted star prism intersected with a left-twisted one, bored to a sleeve at x = 0."""
    _, _, L, rc = knurl_zones()[name]
    n = round(2*math.pi*rc/pitch); tw = math.degrees(L*math.tan(math.radians(helix))/rc)
    star = [(r*math.cos(a), r*math.sin(a)) for k in range(n) for r, a in ((rc, 2*math.pi*k/n), (rc-depth, 2*math.pi*(k+0.5)/n))]
    st = []
    for nm, s in ((name, 1), ("Left", -1)):
        st += sketch("Path"+nm, "XY", cmd("sketch.line", points=[[0, 0], [L, 0]])) + sketch("Star"+nm, "YZ", poly(star))
        st += [cmd("solid.sweep", sketch="Star"+nm, path_sketch="Path"+nm, path=["l1"], twist=f"{s*tw} deg", operation="new_body", body_name=nm)]
    st += [cmd("solid.combine", target=name, tools=["Left"], operation="intersect")]
    return st + sketch("Bore", "YZ", cmd("sketch.circle.center", center=[0, 0], diameter=2*bore)) + [
        cmd("solid.extrude", distance=L, operation="cut", targets=[name])]

# ---------------------------------------------------------------- checks on the numbers themselves
def check():
    p = P; v = {}
    wall = lambda name, od, bore: v.__setitem__(name, round((od-bore)/2, 3))
    round_ = lambda AF, R: 2*(AF/math.sqrt(3) - R*(2/math.sqrt(3)-1))          # diameter over rounded corners
    wall("cap at socket corners", round_(p['AF'], p['hex_R']), round_(p['soc_AF'], p['soc_R'])); wall("cap at hex socket", p['AF'], p['soc_AF']); wall("cap at snap groove", p['AF'], p['det_d'])
    wall("cap groove over nib", p['groove_d'], p['nib_bore']); wall("cap neck over nib", p['neck_d'], p['tip_bore']); wall("section at nib collar", p['grip_d'], p['col_d'])
    kn = 0.8                                     # twice the depth of a full 90 deg knurl of 0.8 pitch
    wall("section under knurl", p['kn_blank']-kn, p['hsg_d']); wall("tail under knurl", p['tail_kn_blank']-kn, p['tail_bore']); wall("knob under knurl, plain entry", p['knob_kn_blank']-kn, p['knob_rel']); wall("knob under knurl, to M8 major", p['knob_kn_blank']-kn, 8.0)
    wall("collar skirt", p['band_d'], p['cover_bore']+0.1)
    wall("cap stub, plain", p['m8_major'], p['stub_bore']); wall("section under O-ring", p['or_groove'], p['conv_front'])
    wall("section tenon at thread root", THREADS['grip']['d']-1.2269*THREADS['grip']['P'], p['conv_rear']); wall("section tenon neck", p['ten_neck'], p['conv_rear']); wall("tail under O-ring", p['or_groove'], p['tail_bore'])
    wall("barrel spigot at thread root", p['key_AF'], THREADS['grip']['d'])
    squeeze = lambda bore: round(1 - (bore-p['or_groove'])/2/p['or_cs'], 3)
    v["cap neck, bore corner to clip flat"] = round(math.hypot(p['neck_end']-p['lip_L']-0.2-p['tip_bore_end'], p['flat_r']-p['tip_bore']/2), 2)
    v["THINNEST WALL"] = min(v.values())
    # clip as a cantilever from the root radius to the foot; between the windows only the two rails are counted, so it is a low estimate
    E, sy = 71.7e3, 420.0; zc = sum(p['foot'])/2; L = p['neck_end'] - p['lip_L'] - p['clip_r'] - zc; n = 4000; c = s = 0
    zw = [q[0] for w_ in clip_windows() for q in w_]; rails = p['rail_mark'] + p['rail_plain']
    for i in range(n):
        a = (i+0.5)*L/n; win = min(zw) < zc+a < max(zw); t = p['clip_t']; cut = lambda q: q*q/2*(t/2 - q/3)**2      # second moment a chamfer q takes away
        I = (rails if win else p['clip_w'])*t**3/12 - 3*cut(p['ch_free']) - win*2*cut(p['ch']); c += a*a/(E*I)*L/n; s = max(s, a*t/2/I)
    v.update({"clip force on 0.5 cloth, N": round((0.5+p['foot_pre'])/c, 1), "clip force on 1.0 cloth, N": round((1+p['foot_pre'])/c, 1),
              "clip lift before it bends": round(sy*c/s - p['foot_pre'], 1), "clip gap for cloth": round(p['clip_top'] - p['clip_t'] - p['AF']/2, 2),
              "washer fillet ends below lip face by": round(p['flat_r'] + p['flat_play'] - math.sqrt((p['plate_R']+p['plate_f'])**2 - (p['clip_w']/2+p['plate_f'])**2), 3), "clip strut": p['strut'], "clip narrowest rail": p['rail_plain']})
    # ISO 965-1: 6H minor diameter range; 6g major diameter range
    for k, t in THREADS.items():
        D1 = t['d'] - 1.082532*t['P']; TD1, es, Td = {0.5: (0.140, 0.020, 0.106), 0.75: (0.190, 0.022, 0.140)}[t['P']]
        if 'drill' in t: v[f"{t['name']}-6H minor {D1:.3f} to {D1+TD1:.3f}"] = f"{t['drill']} {'ok' if D1 <= t['drill'] <= D1+TD1 else 'OUT'}"
        if 'blank' in t: v[f"{t['name']}-6g major {t['d']-es-Td:.3f} to {t['d']-es:.3f}"] = f"{t['blank']} {'ok' if t['d']-es-Td <= t['blank'] <= t['d']-es else 'OUT'}"
    # worst cases with both parts +-0.05
    span = lambda big, small: f"{big-small-0.1:.2f} to {big-small+0.1:.2f}"; sq = lambda b, g: 1-(b-g)/2/p['or_cs']
    v.update({"play, hexagon in socket": span(p['soc_AF'], p['key_AF']), "play, land in cap bore": span(p['cap_bore'], p['land_d']), "play, seat ring in socket": span(p['soc_AF'], p['ring_d']),
              "squeeze range, sliding": f"{sq(p['cap_bore']+.05, p['or_groove']-.05):.3f} to {sq(p['cap_bore']-.05, p['or_groove']+.05):.3f}", "squeeze range, snapped": f"{sq(p['det_d']+.05, p['or_groove']-.05):.3f} to {sq(p['det_d']-.05, p['or_groove']+.05):.3f}"})
    v["clip foot preload range"] = f"{p['foot_pre']-0.1-0.025:.3f} to {p['foot_pre']+0.1+0.025:.3f}"; v["clip lip gap range"] = f"{p['flat_play']-0.15:.2f} to {p['flat_play']+0.15:.2f}"
    half = math.sqrt((p['key_d']/2)**2 - (p['key_AF']/2)**2)
    # every nib edge and the top line, at the heights measured from the photo, against the bore it sits in when capped
    zn = p['sec_L'] + 23.7; bore = lambda z: next(d for e, d in ((p['nib_bore_end'], p['nib_bore']), (p['tip_bore_end'], p['tip_bore']), (99, p['stub_bore'])) if z <= e)/2
    gap = lambda d, w: bore(zn-d) - max(math.hypot(w, nib_height(d, w)), nib_height(d)); at = lambda d: next(a[1] + (d-a[0])/(b[0]-a[0])*(b[1]-a[1]) for a, b in zip(NIB, NIB[1:]) if d <= b[0])
    v["nib to cap, over its shoulders"] = round(min(gap(k/20, at(k/20)) for k in range(221) if zn-k/20 <= p['tip_bore_end']), 2); v["nib to cap, in the stub"] = round(min(gap(k/20, at(k/20)) for k in range(221) if zn-k/20 > p['tip_bore_end']+0.8), 2)
    v["nib thread engagement"] = round(16.9 - p['hsg_L'] - 0.4, 2)
    conv_end = 20.1 + 76.0                       # K5 butts on the housing's rear face
    v.update({"O-ring squeeze, sliding": squeeze(p['cap_bore']), "O-ring squeeze, snapped": squeeze(p['det_d']),
              "cap rotation play, deg": round(math.degrees((p['soc_AF']-p['key_AF'])/2/half), 2),
              "socket corner clearance": round(p['soc_AF']/math.sqrt(3) - p['soc_R']*(2/math.sqrt(3)-1) - p['key_d']/2, 3),
              "converter end clearance": round(p['sec_L'] + p['bore_end'] - conv_end, 2),
              "nib tip clearance": round(p['stub_bore_end'] - p['sec_L'] - 23.7, 2), "knob thread engagement": round(p['stub_end']-0.4-p['knob_rel_end'], 2),
              "length capped": p['tail_L'] + p['bar_L'] + p['knob_end'],
              "length unposted": 23.7 + p['sec_L'] + p['bar_L'] + p['tail_L'],
              "length posted": 23.7 + p['sec_L'] + p['bar_L'] + p['knob_end']})
    return v

def converter():
    """Schmidt K5 for the interference check: 76 long. Tube 7.3 and band 7.9 from sellers; the knob and all positions are scaled from a photo."""
    return revolve([(20.2, 1.3), (20.2, 3.4), (28.0, 3.4), (28.0, 3.65), (59, 3.65), (59, 3.95), (74, 3.95), (74, 3.35), (96.2, 3.35), (96.2, 0), (24.6, 0), (24.6, 1.3)],
                   "Converter") + paint(["Converter"])

PARTS = dict(section=section, barrel=barrel, cap=cap, clip=clip, collar=collar, knob=knob, nib=nib_unit)

if __name__ == "__main__":
    for name, fn in PARTS.items():
        json.dump({"commands": fn()}, open(f"build/{name}.json", "w"), indent=1)
    for k, val in check().items(): print(f"{k:32s} {val}")
