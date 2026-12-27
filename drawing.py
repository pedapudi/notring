# /// script
# dependencies = ["matplotlib"]
# ///
"""2D drawings for the shop, one PDF per part: uv run drawing.py
The STEP file defines the shape. JLCCNC takes threads, tolerances and finish from the drawing only, so that is what these hold.
The outline is the same profile polygon gen.py revolves, and every number comes from gen.P. Threads come from gen.THREADS."""
import math, textwrap, gen, clips
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
P = gen.P

def profile(fn, body):
    """Half-section polygons (axial, radius) of the named revolves in a part script."""
    out, name = [], None
    for c in fn():
        if c["command"] == "sketch.create": name = c["params"]["name"]
        if c["command"] == "sketch.line" and name in ["Profile_"+b for b in body]: out.append(c["params"]["points"])
    return out

p = P; S = p['sec_L']; L = p['bar_L']; k = p['key_L']; zo = p['or_z']; x_ten = S-k
kn = {n: (a, a+l) for n, (_, a, l, _) in gen.knurl_zones().items()}
KN = "Diamond knurl 30 deg, pitch 0.8 (DIN 82 RGE style), CUT not rolled (thin wall). Crest dia {} max"
def thr(key, screw, where, extra=""):
    t = gen.THREADS[key]; kind, cls, dia = ("EXTERNAL", "6g", f"plain blank dia {t['blank']}") if screw else ("INTERNAL", "6H", f"plain tap drill dia {round(t['drill'], 2)}")
    return f"THREAD {t['name'].replace('x', ' x ')} - {cls}, {kind}, right hand, pitch {t['P']}. {where}. STEP shows a {dia} here.{extra}"
# thread zones for the thin line on the section view: part -> (key, screw, from, to)
ZONES = {"section": [("grip", 1, x_ten+p['ten_relief'], x_ten+p['ten_L'])], "barrel": [("grip", 0, -k, p['ten_L']+0.5-k)],
         "cap": [("knob", 1, p['stub_thr'], p['stub_end'])], "knob": [("knob", 0, p['knob_rel_end'], p['stub_end']+0.1)], "collar": []}
AL = "6061-T6. Bead blast, then anodise. All fits apply after anodising"
SHEETS = {
 "section": (gen.section, ["Section"], AL, [
  (17.0, p['thr_minor']/2, f"PLAIN HOLE dia {p['thr_minor']} +0.1/0, x = {p['hsg_L']+0.4} to {p['thr_L']}. Do NOT thread it: the customer taps it after delivery"),
  (x_ten+5, 5.0, thr("grip", 1, f"Full thread x = {x_ten+p['ten_relief']} to {x_ten+p['ten_L']} ({p['ten_L']-p['ten_relief']:.1f} long)", " Screws into the barrel")),
  (31.0, p['conv_rear']/2, f"Bore dia {p['conv_rear']} +0.1/0 from the rear to x = {p['conv_step']:.0f}, then dia {p['conv_front']} +0.1/0 to x = {p['thr_L']} (converter)"),
  (1.2, p['col_d']/2, f"Bore dia {p['col_d']} +/-0.05, depth {p['col_L']} (nib unit collar)"),
  (8.0, p['hsg_d']/2, f"Bore dia {p['hsg_d']} +/-0.05 to x = {p['hsg_L']} (nib unit body)"),
  (sum(kn['KnurlGrip'])/2, p['grip_d']/2, KN.format(p['grip_d']) + f", x = {p['nose_L']} to {kn['KnurlGrip'][1]:.1f}"),
  (S-zo-1.6, p['land_d']/2, f"Dia {p['land_d']} +/-0.05, both sides of the groove"),
  (S-zo, p['or_groove']/2, f"O-ring groove dia {p['or_groove']} +/-0.05 x {p['or_w']} +0.1/0, centre at x = {S-zo:.1f} (ring {p['or_id']:g} x {p['or_cs']:.0f})"),
  (x_ten-0.6, p['ring_d']/2, f"Dia {p['ring_d']} +/-0.05. Rear face square to the thread axis (seats on the barrel)")]),
 "barrel": (gen.barrel, ["Barrel", "KeyF", "KeyT"], AL, [
  (3.0, p['ten_minor']/2, thr("grip", 0, f"Blind, from the front end face: full thread {p['ten_L']+0.5:.0f} deep min, plain hole {p['ten_L']+3:.1f} deep", " Takes the section")),
  (-k/2, p['key_AF']/2, f"Hexagon {p['key_AF']} +/-0.05 across flats, both ends, {k} long, flats parallel to the outer flats within 0.5 deg"),
  (30.0, p['AF']/2, f"Outer hexagon {p['AF']} +/-0.05 across flats, long edges R{p['hex_R']}, chamfer {p['ch']} all round at both ends. Both cap seats square to the axis"),
  (L+4.3, p['tail_d']/2, f"Dia {p['tail_d']} +/-0.05, both sides of the groove"),
  (L+zo, p['or_groove']/2, f"O-ring groove dia {p['or_groove']} +/-0.05 x {p['or_w']} +0.1/0, centre {zo} from the rear cap seat"),
  (sum(kn['KnurlTail'])/2, p['tail_kn']/2, KN.format(p['tail_kn'])),
  (L+3, p['tail_bore']/2, f"Bore dia {p['conv_bore']}, then dia {p['tail_bore']} +0.1/0 to {p['bore_end']} from the front cap seat")]),
 "cap": (gen.cap, ["Cap"], AL, [
  (2.0, p['soc_AF']/2, f"Hexagonal socket {p['soc_AF']} +/-0.05 across flats, {p['soc_L']} deep, corners R{p['soc_R']}, parallel to the outer flats within 0.5 deg"),
  (zo, p['det_d']/2, f"Snap groove dia {p['det_d']} +/-0.05 x {p['det_w']}, centre {zo} +/-0.05 from the mouth"),
  (18.0, p['cap_bore']/2, f"Bore dia {p['cap_bore']} +/-0.05, Ra 1.6 where the O-ring slides (first 8 mm)"),
  (40.0, p['nib_bore']/2, f"Bore dia {p['nib_bore']} +0.1/0 to {p['nib_bore_end']} from the mouth, then dia {p['tip_bore']} +0.1/0 to {p['tip_bore_end']}, then dia {p['stub_bore']} +0.1/0 to {p['stub_bore_end']}, drill points as in STEP. Blind: the end stays closed"),
  (p['stub_end']-1.5, p['m8_major']/2, thr("knob", 1, f"Full thread x = {p['stub_thr']} to the end, run-out up to 0.6 beyond it. Plain dia {p['m8_major']} 0/-0.1 from there to the neck", " Takes the knob")),
  (p['neck_end']-0.6, p['neck_d']/2, f"One flat milled on the neck, {p['flat_r']:.2f} +/-0.05 from the axis, {p['lip_L']+0.2:.1f} long from the neck's end face, parallel to an outer flat within 0.5 deg, its end edge chamfered 0.3. See STEP"),
  (28.0, p['AF']/2, f"Outer hexagon {p['AF']} +/-0.05 across flats, long edges R{p['hex_R']}, to match the barrel. Chamfer all round: {p['ch']} at the mouth, {p['ch_free']} at the top end")]),
 "collar": (gen.collar, ["Collar"], AL, [
  (p['neck_end']+1.4, 4.05, f"Hole dia 8.1 +0.1/0, through a wall {p['plate_t']} +/-0.1 thick. Its two faces parallel and square to the hole: the knob clamps them"),
  (p['neck_end']+0.6, p['band_d']/2, f"Outside dia {p['band_d']} +/-0.1. Chamfers {p['ch_free']} per STEP"),
  (p['neck_end']-0.6, p['cover_bore']/2, f"Counterbore dia {p['cover_bore']} +0.1/0, {p['cover_L']} deep, flat floor, inside corner R0.2 max")]),
 "knob": (gen.knob, ["Knob"], AL, [
  (p['stub_end']-1, p['m8_minor']/2, thr("knob", 0, f"Blind: full thread x = {p['knob_rel_end']} to {p['stub_end']+0.1:.1f}, drill to {p['knob_hole_end']} plus its point. Plain dia {p['knob_rel']} +0.1/0 before it, to x = {p['knob_rel_end']}", " Screws on to the cap. Open end face square to the thread axis (it clamps the clip)")),
  (sum(kn['KnurlKnob'])/2, p['neck_d']/2, KN.format(p['neck_d'])),
  (p['neck_end']+p['plate_t']+0.5+p['knob_kn_L']+0.4+p['end_L']/2, p['neck_d']/2-p['end_depth'], f"Groove {p['end_L']} wide x {p['end_depth']} deep, filled with blue enamel after anodising (by customer)"),
  (p['knob_end']-p['fin_L']/2, p['fin_AF']/2, f"Hexagon {p['fin_AF']:g} across flats, {p['fin_L']} long, on the thread axis. Any angle. Corners sharp, end edges chamfered {p['fin_ch']}"),
  (p['knob_end']-p['fin_depth'], (p['fin_out']+p['fin_in'])/4, f"Ring groove in the end face, dia {p['fin_in']} to {p['fin_out']}, {p['fin_depth']} deep, flat floor. Filled like the other groove")]),
}
CLIP = [(z, y, view, t) for z, y, view, t in [
  (p['neck_end']+1, 0, "side", f"Hole dia 8.1 +0.1/0 through the washer end. Outline there R{p['plate_R']}, joined to the arm by R{p['plate_f']}"),
  (p['neck_end']-0.5, p['flat_r']+p['flat_play'], "side", f"KEY FACE, {p['flat_r']+p['flat_play']:.2f} +/-0.1 from the hole centre, flat across the full {p['clip_w']} width. Inside corner with the washer face R0.2 max: finish it from below"),
  (sum(p['foot'])/2, p['AF']/2-p['foot_pre'], "side", f"FOOT FACE, {p['AF']/2-p['foot_pre']:.2f} +/-0.1 from the hole centre, parallel to the key face"),
  (30.0, p['clip_top']-p['clip_t'], "side", f"Arm {p['clip_t']} +/-0.1 thick (it is a spring), top face {p['clip_top']} from the hole centre. Inside corners R{p['clip_r']}. Chamfer {p['ch_free']}: both lower edges, top edge on the unmarked side, whole outline of the knob end"),
  (p['clip_tip']+15, 1.6, "top", f"{p['win_n']} triangular windows, through, corners R{p['win_r']}, top edges chamfered {p['ch']}. Struts {p['strut']}, plain rail {p['rail_plain']}, marked rail {p['rail_mark']}"),
  (p['clip_tip']+20, -p['clip_w']/2+1, "top", f"8 milled divisions, {p['mark_w']} wide x {p['mark_d']} deep, open at the edge, {p['mark_5']} and {p['mark_10']} long with a round end, on centres 5, 10, 15 ... 40 +/-0.1 from the tip face"),
  (p['clip_tip'], -1.5, "top", "TIP FACE is the zero of the scale. Break its edge and the marked long edge by 0.1 max"),
  (p['clip_tip']+27, -p['clip_w']/2+gen.LASER_EDGE+0.4, "top", f"OPTIONAL laser marking after anodising, per clip_laser.dxf (1:1): 32 lines {gen.LASER_W} x 0.8, at every millimetre between the divisions, starting {gen.LASER_EDGE} from the marked edge. Incomplete lines are acceptable")]]

def round_(pts, m=9):
    """Points along a closed polygon of (x, y, corner radius)."""
    out = []
    for i, (x, y, R) in enumerate(pts):
        if not R: out.append((x, y)); continue
        u, v = [(q[0]-x, q[1]-y) for q in (pts[i-1], pts[(i+1) % len(pts)])]; lu, lv = math.hypot(*u), math.hypot(*v)
        h = math.acos((u[0]*v[0]+u[1]*v[1])/lu/lv)/2; d = R/math.tan(h); e = gen.unit((x+u[0]/lu, y+u[1]/lu), (x+v[0]/lv, y+v[1]/lv), (x, y)); c = (x+e[0]*R/math.sin(h), y+e[1]*R/math.sin(h))
        a0 = math.atan2(y+u[1]/lu*d-c[1], x+u[0]/lu*d-c[0]); da = (math.atan2(y+v[1]/lv*d-c[1], x+v[0]/lv*d-c[0])-a0+math.pi) % (2*math.pi)-math.pi
        out += [(c[0]+R*math.cos(a0+da*n/m), c[1]+R*math.sin(a0+da*n/m)) for n in range(m+1)]
    return out

def clip_sheet():
    """Top view, side view and washer-end view, straight from the outlines gen.py cuts."""
    fig = plt.figure(figsize=(11.69, 8.27)); ax = fig.add_axes([0.05, 0.50, 0.9, 0.39]); ax.set_aspect("equal"); ax.axis("off")
    z0, z1, zt, w, t = p['neck_end'], p['neck_end']+p['plate_t'], p['clip_tip'], p['clip_w']/2, p['clip_top']; TOP, END = 17.0, 66.0
    pg = lambda q, dx=0, dy=0, **k: ax.fill([a+dx for a, _ in q], [b+dy for _, b in q], **{**dict(fc="white", ec="black", lw=0.9), **k})
    pg([(z0, -p['plate_R']), (z1, -p['plate_R']), (z1, p['plate_R']), (z0, p['plate_R'])], dy=TOP)
    pg(round_([(zt, -w, 0), (z1, -w, 0), (z1, w, 0), (zt, w, 2.0)]), dy=TOP)
    for l in gen.clip_windows(): pg(round_(l), dy=TOP, fc="0.85")
    for d, l in gen.clip_marks_at(): pg([(zt+d-p['mark_w']/2, -w), (zt+d+p['mark_w']/2, -w), (zt+d+p['mark_w']/2, -w+l), (zt+d-p['mark_w']/2, -w+l)], dy=TOP, fc="0.6", lw=0.5)
    for l in gen.clip_laser(): pg(l, dy=TOP, fc="black", lw=0)
    pg([(z0, -p['plate_R']), (z1, -p['plate_R']), (z1, p['flat_r']+p['flat_play']), (z0, p['flat_r']+p['flat_play'])]); pg(round_(gen.clip_side(p['foot_pre'])))
    for s in (-1, 1): ax.plot([z0, z1], [s*4.05]*2, "k--", lw=0.5)
    ax.plot([zt-2, z1+2], [0, 0], "k-.", lw=0.5)
    ax.add_patch(plt.Circle((END, 0), p['plate_R'], fc="white", ec="black", lw=0.9)); pg([(END-w, 4.3), (END-w, t), (END+w, t), (END+w, 4.3)], ec="none"); ax.plot([END-w, END-w, END+w, END+w], [4.35, t, t, 4.35], "k", lw=0.9)
    ax.plot([END-w, END+w], [p['flat_r']+p['flat_play']]*2, "k--", lw=0.5); ax.add_patch(plt.Circle((END, 0), 4.05, fc="white", ec="black", lw=0.9))
    for i, (z, y, view, _) in enumerate(CLIP, 1):
        dy = TOP if view == "top" else 0; lab = {1: (57.5, -9), 2: (44, -3), 3: (7.5, 0), 4: (30, 2), 5: (20, TOP+7), 6: (25, TOP-7), 7: (0, TOP-1.5), 8: (36, TOP-7)}[i]
        ax.annotate(str(i), (z, y+dy), lab, ha="center", va="center", fontsize=9, bbox=dict(boxstyle="circle", fc="white"), arrowprops=dict(arrowstyle="->", lw=0.6))
    dim = lambda a, b, y, txt: (ax.annotate("", (a, y), (b, y), arrowprops=dict(arrowstyle="<->", lw=0.6)), ax.text((a+b)/2, y+0.4, txt, ha="center", fontsize=8.5))
    dim(zt, z1, -9, f"{z1-zt:.1f}"); dim(END-w, END+w, t+1, f"{2*w:.1f}"); dim(z0, z1, TOP+8.3, f"{z1-z0:.1f}")
    ax.set_xlim(-3, 75); ax.set_ylim(-11, TOP+10)
    text(fig, "clip", "7075-T6. Bead blast, then anodise (black for a silver pen, clear for a black one); rack it only in the dia 8.1 hole. All fits apply after anodising", [(0, 0, n[3]) for n in CLIP], "Top, side and washer-end views.")

def notes_for(n, q):
    """(point, view, label position, text) for one of the rectangular clips."""
    w, T, lo = q['w'], q['T'], q['lo']; F = p['AF']/2; f = F-clips.PRE[n]; Z0, Z1 = clips.Z0, clips.Z1; LIP = clips.LIP; both = "Mill the side profile from both sides"
    common = [((Z1, 2.0), "side", (66.5, -6.5), f"Hole dia 8.1 +0.1/0 through the washer end, {p['plate_t']} thick, outline R{p['plate_R']} there"),
              ((Z0-0.5, LIP), "side", (45.5, -3), f"KEY FACE, {LIP:.2f} +/-0.1 from the hole centre, flat across 8.2. Inside corner with the washer face R0.2 max: finish it from below"),
              ((7.7, f), "side", (13, 0.5), f"FOOT FACE, {f:.2f} +/-0.1 from the hole centre, parallel to the key face. It is meant to sit {clips.PRE[n]} lower than the cap it presses on")]
    end = ((TIPX+0.2, 0), "top", (0, 0), f"Chamfer {clips.CH} round the whole top edge, {clips.CL} along the lower outside edges. Corners R{clips.RC} seen from above")
    grip = ((clips.GROOVES[1][0]+0.5, w-1), "top", (58.7, w+4), f"3 grooves {clips.GROOVES[0][1]-clips.GROOVES[0][0]:.1f} wide x {clips.GD} deep, 2.0 apart (customer fills them with orange enamel)")
    if n == "tongue":
        t = q['thin'][1]-lo; own = [((40, 0), "top", (40, w+4), f"SPRING: this tongue is {t:.2f} +/-0.05 thick, milled down from the top. The plate round it is {T-lo:.1f}. Slots 1.4 wide, inside corners R0.69 or larger"),
                 ((Z0+1, 7.2), "side", (44.5, 13.5), f"The tongue hangs on this neck, {2*q['neck']:.1f} wide. GAP {lo-q['block']:.1f} +/-0.1 each side of it, milled from the sides, stops the tail"),
                 ((clips.TICKS[2][0], -w+0.3), "top", (25, -w-4), f"8 divisions 1.0 wide x {clips.TD} deep at the edge, on centres 5, 10, 15 ... 40 +/-0.1 from the tip face; {clips.TICKS[0][1]} long, the tens right across the rail")]
    elif n == "peg":
        own = [((42, 7.3), "side", (38, 1.5), f"SPRING: the floor of the eye is 0.90 +/-0.05 thick, 10 long. {both}, inside corners R0.99 or larger"),
               ((55, 9.0), "side", (66.5, 6), "GAP 1.6 +/-0.1 stops the tail before the spring bends for good"), ((22, 0), "top", (22, w+4), "Slot 2.0 wide, through")]
    else:
        own = [((57.5, T-0.7), "side", (66.5, 9), f"SPRING: one strip {T-lo:.2f} +/-0.05 thick from here to the foot, and the same round the bend. {both}, inside bend R1.09"),
               ((22.7, 0), "top", (22.7, w+4), "6 windows 3.4 x 5.2, through, corners R0.7, 5.0 apart")]
    return common + own + [end] + ([grip] if q['thumb'] else [])

TIPX = clips.TIP
def flex_sheet(n):
    """One of the rectangular clips: top, side and washer-end views from the outlines clips.py cuts."""
    q = clips.spec(n); w, T = q['w'], q['T']; UP = 23.5; END = 80.0; Z0, Z1 = clips.Z0, clips.Z1; e = q['end']
    fig = plt.figure(figsize=(11.69, 8.27)); ax = fig.add_axes([0.05, 0.47, 0.9, 0.41]); ax.set_aspect("equal"); ax.axis("off")
    pg = lambda pts, dx=0, dy=0, **k: ax.fill([a+dx for a, _ in pts], [b+dy for _, b in pts], **{**dict(fc="white", ec="black", lw=0.9), **k})
    R = p['plate_R']; washer = lambda: pg([(Z0, -R), (Z1, -R), (Z1, q.get('block', 6.4)), (Z0, q.get('block', 6.4))])
    pg([(Z0, -R), (Z1, -R), (Z1, R), (Z0, R)], dy=UP); pg(round_(clips.outline(q)), dy=UP)
    if 'thin' in q: pg(round_(q['thin'][0]), dy=UP, lw=0.5)
    for l in q['cuts']: pg(round_(l), dy=UP, fc="0.85")
    for l in ([clips.rect(a, b, -w, w, 0) for a, b in clips.GROOVES] if q['thumb'] else []) + clips.ticks(q): pg(round_(l), dy=UP, fc="0.6", lw=0.5)
    washer()
    if 'neck' in q: b = q['block']; pg([(Z0-1, clips.LIP), (Z1, clips.LIP), (Z1, b), (Z0-1, b)]); pg([(Z0, b), (Z1, b), (Z1, q['lo']), (Z0, q['lo'])])
    pg(round_(q['side']))
    if 'neck' not in q: ax.plot([Z0, Z0, Z1, Z1], [clips.LIP, -R, -R, 5.8], "k", lw=0.9)
    for s in (-1, 1): ax.plot([Z0, Z1], [s*4.05]*2, "k--", lw=0.5)
    ax.plot([3, e+2], [0, 0], "k-.", lw=0.5)
    ax.add_patch(plt.Circle((END, 0), R, fc="white", ec="black", lw=0.9)); b = q.get('block', T); h = 4.95
    pg([(END-4.1, h), (END-4.1, b), (END+4.1, b), (END+4.1, h)], ec="none"); ax.plot([END-4.1, END-4.1, END+4.1, END+4.1], [h, b, b, h], "k", lw=0.9)
    if 'neck' in q: pg([(END-q['neck'], b), (END+q['neck'], b), (END+q['neck'], q['lo']), (END-q['neck'], q['lo'])]); pg([(END-w, q['lo']), (END+w, q['lo']), (END+w, T), (END-w, T)])
    ax.plot([END-4.1, END+4.1], [clips.LIP]*2, "k--", lw=0.5); ax.add_patch(plt.Circle((END, 0), 4.05, fc="white", ec="black", lw=0.9))
    notes = notes_for(n, q)
    for i, ((x, y), view, (lx, ly), _) in enumerate(notes, 1):
        dy = UP if view == "top" else 0
        ax.annotate(str(i), (x, y+dy), (lx, ly+dy), ha="center", va="center", fontsize=9, bbox=dict(boxstyle="circle", fc="white"), arrowprops=dict(arrowstyle="->", lw=0.6))
    dim = lambda a, b, y, t: (ax.annotate("", (a, y), (b, y), arrowprops=dict(arrowstyle="<->", lw=0.6)), ax.text((a+b)/2, y+0.4, t, ha="center", fontsize=8.5))
    dim(TIPX, e, -9.5, f"{e-TIPX:.1f}"); dim(TIPX, Z1, -13, f"{Z1-TIPX:.1f}"); dim(END-w, END+w, T+1, f"{2*w:.1f}")
    ax.annotate("", (END+9, 0), (END+9, T), arrowprops=dict(arrowstyle="<->", lw=0.6)); ax.text(END+9.6, T/2, f"{T:.2f}", fontsize=8.5, va="center")
    ax.set_xlim(-3, 93); ax.set_ylim(-14, UP+10)
    text(fig, "clip_"+n, "7075-T6. Bead blast, then anodise (black for a silver pen, clear for a black one); rack it only in the dia 8.1 hole. All fits apply after anodising", [(0, 0, t[3]) for t in notes], "Top, side and washer-end views.")

def laser_dxf():
    """1:1 artwork: the top face's outline for position, and the marks as closed shapes. z runs along x from the tip face, the marked edge at y = 0."""
    out = ["0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]; L, w = p['neck_end']+p['plate_t']-p['clip_tip'], p['clip_w']
    for layer, loop in [("OUTLINE", [(0, 0), (L, 0), (L, w), (2, w), (0, w-2)])] + [("LASER", [(a-p['clip_tip'], b+w/2) for a, b in l]) for l in gen.clip_laser()]:
        for (a, b), (c, d) in zip(loop, loop[1:]+loop[:1]):
            out += ["0", "LINE", "8", layer, "10", f"{a:.4f}", "20", f"{b:.4f}", "30", "0", "11", f"{c:.4f}", "21", f"{d:.4f}", "31", "0"]
    open("build/clip_laser.dxf", "w").write("\n".join(out + ["0", "ENDSEC", "0", "EOF", ""]))

def sheet(name):
    fn, bodies, finish, notes = SHEETS[name]
    fig = plt.figure(figsize=(11.69, 8.27)); ax = fig.add_axes([0.05, 0.51, 0.9, 0.35]); ax.set_aspect("equal"); ax.axis("off")
    polys = profile(fn, bodies); R = max(q[1] for g in polys for q in g); xs = [q[0] for g in polys for q in g]; x0, x1 = min(xs), max(xs)
    for g in polys:
        ax.fill(*zip(*g), fc="white", ec="black", lw=0.9, hatch="////"); ax.fill([q[0] for q in g], [-q[1] for q in g], fc="white", ec="black", lw=0.9, hatch="////")
    ax.plot([x0-0.4*R, x1+0.4*R], [0, 0], "k-.", lw=0.5)
    for key, screw, a, b in ZONES[name]:           # ISO 6410: thin line at the thread's root
        t = gen.THREADS[key]; r = t['d']/2 - (0.61*t['P'] if screw else 0)
        for s in (1, -1): ax.plot([a, b], [s*r]*2, "k", lw=0.6)
        ax.text((a+b)/2, 0.25, t['name'].replace('x', '×') + ("-6g" if screw else "-6H"), ha="center", va="bottom", fontsize=8, weight="bold")
    for i, (x, r, _) in enumerate(notes, 1):
        up = i % 2; y = 1.64*R*(1 if up else -1)
        ax.annotate(str(i), (x, r if up else -r), (x, y), ha="center", va="center", fontsize=9, bbox=dict(boxstyle="circle", fc="white"), arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.annotate("", (x0, -2.1*R), (x1, -2.1*R), arrowprops=dict(arrowstyle="<->", lw=0.6)); ax.text((x0+x1)/2, -2.37*R, f"{x1-x0:.1f}", ha="center", fontsize=9)
    ax.set_xlim(x0-0.7*R, x1+0.7*R); ax.set_ylim(-2.6*R, 1.9*R)
    text(fig, name, finish, notes, f"Axial section, revolved profile. x is measured from the {'front cap seat' if name == 'barrel' else 'grip face' if name == 'section' else 'cap mouth'}.")

def text(fig, name, finish, notes, view):
    fig.text(0.05, 0.93, f"Hexagonal fountain pen: {name}", fontsize=15, weight="bold")
    fig.text(0.05, 0.90, f"{view} Shape per the STEP file of the same name. All dimensions in mm. Quantity 1.", fontsize=9)
    y = 0.47; n = sum(t.startswith("THREAD") for _, _, t in notes)
    if n: fig.text(0.05, 0.875, f"{n} THREAD{'S' if n > 1 else ''} TO CUT, bold below. The STEP file has plain cylinders there: cut the threads from this drawing.", fontsize=10, weight="bold")
    for i, (_, _, t) in enumerate(notes, 1): 
        lines = textwrap.wrap(f"{i}.  {t}", 135, subsequent_indent="      ")
        fig.text(0.06, y, "\n".join(lines), va="top", fontsize=8.8, weight="bold" if t.startswith("THREAD") else "normal"); y -= 0.012 + 0.022*len(lines)
    y -= 0.01
    for t in (f"Material and finish: {finish}.", "General tolerance ISO 2768-m. Break sharp edges 0.1 to 0.2" + (", chamfers per STEP." if name.startswith(("clip", "collar")) else ", O-ring groove edges 0.1 max. Other chamfers per STEP."),
              "Single part, no threads." if name.startswith(("clip", "collar")) else "The threads mate with other parts of the same pen, which may be ordered separately: please keep to the thread classes given."): fig.text(0.06, y, t, fontsize=8.8); y -= 0.03
    fig.savefig(f"build/{name}.pdf"); plt.close(fig)

if __name__ == "__main__":
    for n in SHEETS: sheet(n)
    clip_sheet(); laser_dxf()
    for n in clips.CLIPS: flex_sheet(n)
