"""Rebuild at several barrel lengths and report balance. Usage: python3 sweep.py 66 70 74"""
import sys, json, subprocess, os, gen, asm
SC = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
dens = {'Section':2.70,'Barrel':2.70,'Cap':2.70,'Housing':1.3,'Feed':1.3,'NibTube':7.85,'Pin':7.85}
os.makedirs("scratch", exist_ok=True)
for L in map(float, sys.argv[1:]):
    gen.P['bar_L'] = L
    steps = asm.build(1)
    json.dump({"commands": steps}, open("scratch/s.json","w"))
    subprocess.run([SC,"run","scratch/s.json","--save","scratch/s.sc"], capture_output=True)
    d = json.loads(subprocess.check_output([SC,"eval","scratch/s.sc"]))
    b = {x['name']:(x['volume_mm3']/1000*dens[x['name']], x['center_of_mass'][0], x['bbox']['min'][0], x['bbox']['max'][0]) for x in d['bodies']}
    conv_end = 13+75
    b['Conv'] = (3.1, 13+37.5, 0, 0)
    tip = -19.5
    def st(ex):
        bb = {k:v for k,v in b.items() if k not in ex}
        m = sum(v[0] for v in bb.values()); return m, sum(v[0]*v[1] for v in bb.values())/m - tip
    hi = max(v[3] for v in b.values()); bar_end = b['Barrel'][3]
    mp, cp = st(()); mu, cu = st(('Cap','Pin'))
    print(f"bar_L={L:.0f}  conv clearance={27+L-4-conv_end:.0f}  unposted: len {bar_end-tip:.1f} mass {mu:.1f} COM {cu:.1f} ({cu/(bar_end-tip)*100:.0f}%) | posted: len {hi-tip:.1f} mass {mp:.1f} COM {cp:.1f} ({cp/(hi-tip)*100:.0f}%)")
