#!/usr/bin/env python3
"""Fountain pen (drafting-tool look) - SolidCraft script generator.
All dims mm. Each part is a half-section (x axial, y radius) revolved about X."""
import json, math, sys

P = dict(
    D=13.0,             # body OD (cap, collar, barrel)
    stub_d=10.0,        # sealing stub OD (section nose, barrel tail)
    det_d=9.6,          # detent groove bottom dia
    det_s=5.0,          # detent centre, from cap-mouth seat plane
    det_w=1.2,
    cap_bore=10.3,
    gl_d=11.3,          # cap O-ring gland bottom dia (ring 9.5x0.8)
    gl_w=1.2,
    glA=1.8, glB=5.0,   # gland centres from mouth
    hs_major=7.4, hs_minor=6.9,   # JoWo #6 housing thread M7.4x0.5 (Beaufort Ink tap tt/7.4x0.5)
    sec_bore=8.0, hs_depth=8.0,
    stub_L=22.0, collar_L=5.0, tenon_L=11.0,
    ten_major=10.5, ten_neck=9.6, ring_w=1.4,
    bar_L=70.0, bar_land=10.9, bar_minor=9.7, conv_bore=8.4,
    tail_L=12.0,
    cap_L=46.0, cone_x=30.0, nose_r=3.0,
)
P['cap_wall'] = (P['D']-P['cap_bore'])/2

def run(steps, name):
    json.dump({"commands": steps}, open(f"build/{name}.json", "w"), indent=1)

def profile(segs, name):
    """segs: list of ('L',[pts]) or ('A',p0,p1,through)"""
    out = [{"command": "sketch.create", "params": {"plane": "XY", "name": "Profile_"+name}}]
    for s in segs:
        if s[0] == 'L':
            out.append({"command": "sketch.line", "params": {"points": [list(p) for p in s[1]]}})
        else:
            out.append({"command": "sketch.arc.three_point",
                        "params": {"start": list(s[1]), "end": list(s[2]), "through": list(s[3])}})
    out.append({"command": "sketch.finish", "params": {}})
    out.append({"command": "solid.revolve", "params": {"axis": {"type": "world", "axis": "X"}, "angle": 360, "body_name": name}})
    return out

def cap():
    """All-straight profile: cylinder, conical nose, flat tip. Inner cavity is the nose offset by cap_wall."""
    p = P; R0 = p['D']/2; rb = p['cap_bore']/2; rg = p['gl_d']/2
    L = p['cap_L']; xo = p['cone_x']; rn = p['nose_r']; w = p['cap_wall']
    sl = (rn-R0)/(L-xo); c = math.sqrt(1+sl*sl)
    xb = xo + (rb + w*c - R0)/sl            # inner cone meets the bore
    xi_end = L - w
    ri_end = R0 + sl*(xi_end-xo) - w*c
    gA, gB, gw = p['glA'], p['glB'], p['gl_w']/2
    segs = [('L', [(0.5,R0),(0,R0-0.5),(0,rb+0.6),(0.5,rb),(gA-gw,rb),(gA-gw,rg),(gA+gw,rg),(gA+gw,rb),
            (gB-gw,rb),(gB-gw,rg),(gB+gw,rg),(gB+gw,rb),(xb,rb),(xi_end,ri_end),
            (xi_end,0),(L,0),(L,rn),(xo,R0),(0.5,R0)])]
    return profile(segs, "Cap"), dict(slope=sl, xb=xb, ri_end=ri_end)

def section():
    p = P; rs = p['stub_d']/2; rd = p['det_d']/2; R0 = p['D']/2
    Ls, Lc, Lt = p['stub_L'], p['collar_L'], p['tenon_L']
    xd = Ls - p['det_s']; hw = p['det_w']/2
    rb = p['sec_bore']/2; rm = p['hs_minor']/2
    xc = Ls+Lc; xe = xc+Lt
    rt = p['ten_major']/2; rn = p['ten_neck']/2
    segs = [('L', [(0,rm+0.3),(0,rs-0.4),(0.4,rs),(xd-hw-0.3,rs),(xd-hw,rd),(xd+hw,rd),(xd+hw+0.3,rs),(Ls,rs),
        (Ls,R0-0.5),(Ls+0.5,R0),(xc,R0),(xc,rn),(xc+p['ring_w'],rn),(xc+p['ring_w'],rt),(xe-0.5,rt),(xe,rt-0.5),
        (xe,rb),(p['hs_depth'],rb),(p['hs_depth'],rm),(0.3,rm),(0,rm+0.3)])]
    return profile(segs, "Section")

def barrel():
    p = P; R0 = p['D']/2; rs = p['stub_d']/2; rd = p['det_d']/2
    L = p['bar_L']; Lt = p['tail_L']; hw = p['det_w']/2
    xd = L + p['det_s']; xt = L + Lt
    rl = p['bar_land']/2; rm = p['bar_minor']/2; rc = p['conv_bore']/2
    xl = 2.2; xth = p['tenon_L'] + 0.6; xend = L - 4.0
    segs = [('L', [(0,R0),(L-0.5,R0),(L,R0-0.5),(L,rs),(xd-hw-0.3,rs),(xd-hw,rd),(xd+hw,rd),(xd+hw+0.3,rs),(xt-0.8,rs),(xt,rs-0.8),
        (xt,0),(xend,0),(xend,rc),(xth,rc),(xth,rm),(xl,rm),(xl,rl),(0.4,rl),(0,rl+0.4),(0,R0)])]
    return profile(segs, "Barrel")

if __name__ == "__main__":
    c, info = cap(); run(c, "cap"); run(section(), "section"); run(barrel(), "barrel")
    print(info)


def nib_unit():
    """Simplified JoWo #6 unit in section-local coords (x=0 at stub tip face, nib points to -x).
    Housing flange/bore and nib width are ASSUMED; thread M7.4x0.5 is the sourced value."""
    st = []
    def revolve_poly(pts, name):
        st.extend(profile([('L', pts + [pts[0]])], name))
    revolve_poly([(-1.5,3.15),(-1.5,4.5),(0,4.5),(0,3.7),(8,3.7),(8,3.15)], "Housing")
    revolve_poly([(13,0),(13,1.6),(8.5,1.6),(8.5,2.9),(-8,2.9),(-17.5,1.0),(-17.5,0)], "Feed")
    revolve_poly([(-19.5,2.9),(6,2.9),(6,3.15),(-19.5,3.15)], "NibTube")
    # planform (straight lines) intersected with the tube, upper ~220 deg only
    st += [{"command":"sketch.create","params":{"plane":"XY","name":"NibPlanform"}},
           {"command":"sketch.line","params":{"points":[[6,3.3],[-6,3.3],[-19.5,0.5],[-19.5,-0.5],[-6,-3.3],[6,-3.3]],"closed":True}},
           {"command":"sketch.finish","params":{}},
           {"command":"solid.extrude","params":{"distance":5,"start_offset":-1,"operation":"intersect","targets":["NibTube"]}},
           {"command":"sketch.create","params":{"plane":"XY","name":"NibSlit"}},
           {"command":"sketch.line","params":{"points":[[-19.6,0.06],[-10.0,0.06],[-10.0,-0.06],[-19.6,-0.06]],"closed":True}},
           {"command":"sketch.finish","params":{}},
           {"command":"solid.extrude","params":{"distance":5,"start_offset":-1,"operation":"cut","targets":["NibTube"]}},
           {"command":"sketch.create","params":{"plane":"XY","name":"NibHole"}},
           {"command":"sketch.circle.center","params":{"center":[-9.5,0],"diameter":1.0}},
           {"command":"sketch.finish","params":{}},
           {"command":"solid.extrude","params":{"distance":5,"start_offset":-1,"operation":"cut","targets":["NibTube"]}}]
    return st
