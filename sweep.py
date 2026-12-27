"""Mass and balance of the pen with each clip or the collar, converter in and no ink. Usage: python3 sweep.py [barrel lengths, default the current one]"""
import sys, json, subprocess, os, gen, asm, clips
from concurrent.futures import ThreadPoolExecutor
SC = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
DENS = dict(Section=2.70, Barrel=2.70, Cap=2.70, Knob=2.70, Collar=2.70, Clip=2.81, Nib=7.85, Housing=1.3, Feed=1.3, EndRing=1.2, EndDisc=1.2, RingF=1.2, RingT=1.2)
CONVERTER = (3.1, 20.5 + 38)          # g (assumed, empty) and centre, mm from the grip face; the modelled envelope is not weighed
CAP = ("Cap", "Clip", "Collar", "Knob", "EndRing", "EndDisc"); TIP = -23.7

def measure(job):
    L, clip, steps = job; f = f"scratch/sweep_{L:g}_{clip}"
    json.dump({"commands": steps}, open(f+".json", "w"))
    subprocess.run([SC, "run", f+".json", "--save", f+".sc", "--quiet"], check=True, capture_output=True)
    d = json.loads(subprocess.check_output([SC, "eval", f+".sc"]))
    b = {x['name']: (x['volume_mm3']/1000*DENS[x['name']], x['center_of_mass'][0], x['bbox']['max'][0]) for x in d['bodies'] if x['name'] in DENS}
    def state(names, end):
        m = sum(b[n][0] for n in names) + CONVERTER[0]; c = (sum(b[n][0]*b[n][1] for n in names) + CONVERTER[0]*CONVERTER[1])/m - TIP
        return f"{end-TIP:.1f} mm, {m:.1f} g, balance {c:.0f} mm from the tip ({c/(end-TIP)*100:.0f}%)"
    pen = [n for n in b if n not in CAP]
    return f"barrel {L:g}, {clip}: unposted {state(pen, b['Barrel'][2])} | posted {state(b, max(v[2] for v in b.values()))}"

os.makedirs("scratch", exist_ok=True); jobs = []
for L in [float(a) for a in sys.argv[1:]] or [gen.P['bar_L']]:
    gen.P['bar_L'] = L
    for clip, asm.CLIP in clips.ALL.items(): jobs.append((L, clip, asm.build(True)))
with ThreadPoolExecutor(6) as ex:
    for line in ex.map(measure, jobs): print(line)
