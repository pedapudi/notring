"""Product-style renders. Usage: python3 render.py [capped|posted] yaw pitch name"""
import json, sys, subprocess, os, gen, asm
SC = os.path.expanduser("~/git/solidcraft/target/release/solidcraft-cli")
def shot(posted, yaw, pitch, name, dist=240, fov=0.35, w=1800, h=700):
    steps = asm.build(posted)
    xc = (-19.5 + (144 if posted else 111-0)) / 2 if posted else (-23 + 106) / 2
    steps.append({"command": "render.camera.set", "params": {"camera": {"target": [xc, 0, 0], "yaw": yaw, "pitch": pitch, "distance": dist, "fov": fov}}})
    os.makedirs("scratch", exist_ok=True)
    json.dump({"commands": steps}, open("scratch/r.json", "w"))
    r = subprocess.run([SC, "render", "scratch/r.json", "--out", f"build/{name}.png", "--width", str(w), "--height", str(h), "--overwrite"], capture_output=True, text=True)
    print(name, r.returncode, r.stderr.strip()[-200:])
if __name__ == "__main__":
    shot(int(sys.argv[1] == "posted"), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
