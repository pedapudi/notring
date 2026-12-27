"""Product-style renders with real knurl geometry.
Usage: python3 render.py silver|black [scale|tongue|peg|fold|collar] [capped open posted detail threads clip ...]
Knurl sleeves take ~30 s each, so they are built once into scratch/ and reused until their dimensions change."""
import json, math, sys, subprocess, os, hashlib, gen, asm, clips
from concurrent.futures import ThreadPoolExecutor
SC = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
OUT = os.path.abspath("scratch")
# the sleeves stand in for the knurled surface, so the blanks under them are drawn below the valleys
SHOW = dict(kn_blank=9.85, tail_kn_blank=10.1, knob_kn_blank=10.3)

def sh(*a): return subprocess.run([SC, *a], capture_output=True, text=True)

def knurl_step(name):
    script = json.dumps({"commands": gen.knurl(name)})
    path = f"{OUT}/{name}_{hashlib.sha1(script.encode()).hexdigest()[:8]}.step"
    if not os.path.exists(path):
        open(f"{OUT}/{name}.json", "w").write(script)
        r = sh("run", f"{OUT}/{name}.json", "--out", path, "--quiet")
        if r.returncode: sys.exit(f"{name}: {r.stderr[-300:]}")
    return path

def clip_bodies():
    """Names the clip's own bodies end up with: those it makes, less the tools it uses up."""
    st = [c for fn in asm.CLIP for c in fn()]; made = [c["params"].get("body_name") for c in st if c["params"].get("operation") == "new_body"]
    used = {t for c in st if c["command"] == "solid.combine" for t in c["params"]["tools"]}
    return ["Clip", *gen.CLIP_MARKS] if asm.CLIP == clips.ALL["scale"] else [b for b in dict.fromkeys(made) if b not in used]

def scene(state, steps_dir):
    P = gen.P; saved = {k: P[k] for k in SHOW}; P.update(SHOW)
    st = asm.build(state == "posted", threads=state == "threads")
    P.update(saved)
    place = {"section": (1, 0.0), "barrel": (1, P['sec_L']), "cap": asm.cap_place(state == "posted")}
    for name, (part, start, L, _) in gen.knurl_zones().items():
        sign, off = place[part]; x = off + sign*start
        st.append(gen.cmd("file.insert_step", path=steps_dir[name]))
        st.append(gen.cmd("solid.move", bodies=[name], translate=[min(x, x + sign*L), 0, 0]))
        st += gen.paint([name])
    if state == "open":
        st.append(gen.cmd("solid.move", bodies=["Cap", *clip_bodies(), "Knob", "RedRing", "KnurlKnob"], translate=[0, -24, 0]))
    if state == "threads":                     # unscrewed: section out of the barrel, knob and clip off the cap
        for bodies, move in ((["Section", "Housing", "Feed", "Nib", "RingF", "KnurlGrip"], [-14, 0, 0]), (["Cap"], [30, -22, 0]),
                             (clip_bodies(), [26, -22, 0]), (["Knob", "RedRing", "KnurlKnob"], [16, -22, 0])):
            st.append(gen.cmd("solid.move", bodies=bodies, translate=move))
    return st

SHOTS = {  # state, target x/y, yaw, pitch, distance (yaw 0 looks along +Y, tail to the right)
    "capped": ("capped", (38, 0), -0.35, 0.45, 250), "open": ("open", (42, -11), 0.0, 1.05, 255),
    "posted": ("posted", (65, 0), -0.35, 0.45, 310), "detail": ("open", (0, -10), -0.3, 0.85, 120),
    "threads": ("threads", (16, -11), -0.25, 0.8, 175),
    "clip": ("capped", (-3, 2), math.pi - 0.6, 0.75, 130)}

def shot(name, look, steps, clip="scale"):
    state, (x, y), yaw, pitch, dist = SHOTS[name]
    st = scene(state, steps) + [gen.cmd("render.camera.set", camera=dict(target=[x, y, 0], yaw=yaw, pitch=pitch, distance=dist, fov=0.35))]
    tag = f"{look}_{name}" if clip == "scale" else f"{look}_{clip}_{name}"; f = f"{OUT}/r_{tag}.json"; json.dump({"commands": st}, open(f, "w"))
    r = sh("render", f, "--out", f"build/{tag}.png", "--width", "1800", "--height", "900" if state != "capped" else "700", "--overwrite")
    return f"{tag} rc={r.returncode} {r.stderr.strip()[-250:]}"

if __name__ == "__main__":
    look = sys.argv[1]; names = [a for a in sys.argv[2:] if a in SHOTS] or ["capped", "open", "posted"]; clip = next((a for a in sys.argv[2:] if a in clips.ALL), "scale")
    asm.CLIP = clips.ALL[clip]; gen.BODY = look; os.makedirs(OUT, exist_ok=True)
    with ThreadPoolExecutor(3) as ex:
        steps = dict(zip(gen.knurl_zones(), ex.map(knurl_step, gen.knurl_zones())))
    for n in names: print(shot(n, look, steps, clip))
