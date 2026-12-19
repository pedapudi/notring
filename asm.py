import json, gen
from gen import P
def xf(steps_segs_fn, sign, off, name):
    pass
# re-use gen functions but transform: monkeypatch profile
orig = gen.profile
def make(partfn, sign, off, name):
    def prof(segs, n):
        t = lambda p: (off + sign*p[0], p[1])
        s2 = []
        for s in segs:
            if s[0]=='L': s2.append(('L',[t(p) for p in s[1]]))
            else: s2.append(('A',t(s[1]),t(s[2]),t(s[3])))
        return orig(s2, name)
    gen.profile = prof
    r = partfn(); gen.profile = orig
    return r[0] if isinstance(r, tuple) else r
def build(posted):
    p=P; steps=[]
    steps += make(gen.section, 1, 0, "Section")
    steps += gen.nib_unit()
    bar_off = p['stub_L']+p['collar_L']
    steps += make(gen.barrel, 1, bar_off, "Barrel")
    if posted: steps += make(gen.cap, 1, bar_off+p['bar_L'], "Cap")
    else: steps += make(gen.cap, -1, p['stub_L'], "Cap")
    return steps
for posted in (0,1):
    json.dump({"commands":build(posted)}, open(f"build/asm_{'posted' if posted else 'capped'}.json","w"))
