"""Product-style renders. Usage: python3 render.py [capped|posted] yaw pitch name"""
import json, sys, subprocess, os, gen, asm
SC = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
def shot(posted, yaw, pitch, name, dist=240, fov=0.35, w=1800, h=700):
    steps = asm.build(posted)
    p = gen.P; bo = p['stub_L']+p['collar_L']
    lo = -21.0
    hi = bo+p['bar_L']+p['cap_L'] if posted else bo+p['bar_L']+p['tail_L']
    if not posted: lo = min(lo, p['stub_L']-p['cap_L'])
    xc = (lo+hi)/2
    steps.append({"command": "render.camera.set", "params": {"camera": {"target": [xc, 0, 0], "yaw": yaw, "pitch": pitch, "distance": dist, "fov": fov}}})
    os.makedirs("scratch", exist_ok=True)
    json.dump({"commands": steps}, open("scratch/r.json", "w"))
    r = subprocess.run([SC, "render", "scratch/r.json", "--out", f"build/{name}.png", "--width", str(w), "--height", str(h), "--overwrite"], capture_output=True, text=True)
    print(name, r.returncode, r.stderr.strip()[-200:])
if __name__ == "__main__":
    shot(int(sys.argv[1] == "posted"), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
