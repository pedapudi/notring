#!/usr/bin/env python3
"""Do any two parts of the finished pen occupy the same space? python3 clash.py (two to three minutes) or python3 clash.py peg fold (seconds).
Without names, the pen is also checked with real threads, capped and posted: once, because its threads do not depend on the clip.
The parts that can be ordered are also checked for what JLCCNC's cutters can reach. Exits 1 if one of those clashes; the ideas are only reported."""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import gen, asm, clips, clip_ideas
SC = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
PEN = {"Section", "Housing", "Barrel", "Nib", "Feed", "RingF", "RingT", "Cap", "Knob", "Converter", "RedRing"}
# overlaps that are meant: a ring squeezed by the cap bore; the nib resting on its feed, which are reference shapes from photos
MEANT = [{"RingF", "Cap"}, {"RingT", "Cap"}, {"Nib", "Feed"}]
SMALL = 0.01                                 # mm3; meshing threads touch, and the kernel reports a few thousandths there

jobs = {}; ask = sys.argv[1:]; look = [gen.cmd("inspect.interference")]
asm.CLIP = clips.ALL["scale"]
for posted in (0, 1) if not ask else (): jobs["pen", "posted" if posted else "capped"] = asm.build(posted, threads=True) + look
for n, fns in {**clips.ALL, **{n: (f,) for n, f in clip_ideas.IDEAS.items()}}.items():
    if ask and n not in ask: continue
    asm.CLIP = fns; jobs[n, "capped"] = asm.build(0) + look
    if n not in clips.ALL: continue
    jobs[n, "posted"] = asm.build(1) + look
    part = gen.clip if n == "scale" else gen.collar if n == "collar" else lambda n=n: clips.clip(n); wall, R = (0.7, 0.5) if n == "collar" else (0.8, 0.65)
    jobs[n, "cutting"] = part() + [gen.cmd("inspect.machinability", machine="3plus2", min_wall_mm=wall, min_internal_radius_mm=R)]

def go(k):
    with tempfile.TemporaryDirectory() as d:
        json.dump({"commands": jobs[k]}, open(d+"/a.json", "w"))
        r = subprocess.run([SC, "run", d+"/a.json", "--results", "--quiet", "--json-out", d+"/a.out"], capture_output=True, text=True)
        if r.returncode: return k, None, r.stderr.strip()[-300:]
        out = json.load(open(d+"/a.out")); return k, (out["results"] if isinstance(out, dict) else out)[-1], ""
bad = 0
with ThreadPoolExecutor(min(8, (os.cpu_count() or 4)//2)) as ex:
    for (n, what), r, err in ex.map(go, jobs):
        firm = n == "pen" or n in clips.ALL
        if r is None: bad += firm; print(f"{n:8s} {what:8s} did not run: {err}"); continue
        if what == "cutting":
            kinds = {}
            for i in r.get("issues", []): kinds.setdefault(i["kind"].replace("_", " "), []).append(i.get("measured_mm") or 0)
            print(f"{n:8s} {what:8s} " + ("; ".join(f"{len(v)} x {k}" + (f", least {min(v):.2f}" if min(v) else "") for k, v in kinds.items()) or "nothing to report")); continue
        # the pen's own pairs count in the threaded runs; in the others, only pairs of a clip's body and a pen part
        counts = lambda i: {i["a"], i["b"]} not in MEANT and (n == "pen" or len({i["a"], i["b"]} & PEN) == 1)
        hit = [f"{i['a']} and {i['b']} {i['volume_mm3']:.3f} mm3" for i in r["interferences"] if i["volume_mm3"] > SMALL and counts(i)]
        hit += [f"{i['a']} and {i['b']} could not be compared" for i in r.get("unchecked", []) if counts(i)]
        bad += firm*len(hit); print(f"{n:8s} {what:8s} {'; '.join(hit) or 'clear'}")
sys.exit(bool(bad))
