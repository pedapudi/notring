# /// script
# dependencies = ["gmsh", "scikit-fem", "scipy", "numpy", "meshio", "pypardiso"]
# ///
"""Grip, opening and stress of the clips in clips.py: uv run clip_fea.py [mesh size, default 0.7] names... (about 40 s each)
Linear, 10-node tetrahedra, on build/clip_<name>.step. Held where the knob clamps the washer. Two loads: cloth lifting the foot, and a thumb on the tail.
The tapered flexure this grew from gave 2.20 N/mm here against 2.17 from the beam formula."""
import sys, tempfile, numpy as np, gmsh, meshio, clips
from skfem import *; from skfem.helpers import *; from pypardiso import factorized
E, NU, SY = 71.7e3, 0.33, 420.0              # 7075-T6; 420 leaves margin under its usual 500
def mesh(n, h):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.occ.importShapes(f"build/clip_{n}.step"); gmsh.model.occ.synchronize(); assert len(gmsh.model.getEntities(3)) == 1
    for k, v in (("Mesh.MeshSizeMax", h), ("Mesh.MeshSizeMin", h/3), ("Mesh.MeshSizeFromCurvature", 12), ("Mesh.Algorithm3D", 10), ("Mesh.MshFileVersion", 2.2)): gmsh.option.setNumber(k, v)
    gmsh.model.mesh.generate(3); f = tempfile.mktemp(".msh"); gmsh.write(f); gmsh.finalize(); q = meshio.read(f); t = q.cells_dict["tetra"]; use, inv = np.unique(t, return_inverse=True)
    return MeshTet(q.points[use].T, inv.reshape(t.shape).T)
def run(n, h):
    q = clips.spec(n); pre = clips.PRE[n]; m = mesh(n, h); el = ElementVector(ElementTetP2()); V = Basis(m, el); lam, mu = E*NU/(1+NU)/(1-2*NU), E/2/(1+NU)
    A = BilinearForm(lambda u, v, w: lam*div(u)*div(v) + 2*mu*ddot(sym_grad(u), sym_grad(v))).assemble(V).tocsr()
    side = lambda f: m.facets_satisfying(f, boundaries_only=True); near = lambda a, b: abs(a-b) < 1e-3
    held = V.get_dofs(side(lambda x: (near(x[0], clips.Z0) | near(x[0], clips.Z1)) & (np.hypot(x[1], x[2]) < 5.45))).all(); I = np.setdiff1d(np.arange(V.N), held); solve_ = factorized(A[I][:, I])
    def push(f):                              # displacement and stress for 1 N up, spread over the facets
        B = FacetBasis(m, el, facets=side(f)); a = Functional(lambda w: 1+0*w.x[0]).assemble(B); b = LinearForm(lambda v, w: v[2]/a).assemble(B); u = np.zeros(V.N); u[I] = solve_(b[I])
        S = Basis(m, el, intorder=2); g = S.interpolate(u).grad; e = 0.5*(g+g.transpose(1, 0, 2, 3)); d = np.eye(3)[:, :, None, None]; dv = 2*mu*(e-np.trace(e)/3*d); return b, u, np.sqrt(1.5*(dv*dv).sum((0, 1))).max(1)
    c = m.p[:, m.t].mean(1); ok = ~((c[0] > 50.8) & (c[0] < 53.2) & (c[2] < 5.9))                  # the clamped ring itself is left out
    peak = lambda s: (lambda i: (s[i], "z {:.1f} y {:.1f} h {:.1f}".format(*c[:, i])))(np.where(ok)[0][s[ok].argmax()])
    b, u, s = push(lambda x: near(x[2], clips.F-pre) & (x[0] < 9)); k = 1/(b@u); sp, at = peak(s); full = SY/sp/k
    out = f"{n}: {m.t.shape[1]} tets, k {k:.2f} N/mm. Grip at rest {k*pre:.1f}, 0.5 mm {k*(pre+.5):.1f}, 1 mm {k*(pre+1):.1f} N. Yields at a lift of {full-pre:.1f} mm, at {at}"
    if q['stop']:
        T = q['T']; bt, ut, st = push(lambda x: near(x[2], T-clips.GD) | (near(x[2], T) & (x[0] > 55.5))); P1 = V.with_element(el)
        up = lambda p, ut=ut: ut[V.nodal_dofs[2, np.argmin(((m.p.T-np.array(p))**2).sum(1))]]
        hi, lo = q['stop']; N = -(hi[2]-lo[2])/(up(hi)-up(lo)); tip = N*(b@ut); sp, at = peak(st)          # N < 0: down
        out += f"\n   thumb: {abs(N):.1f} N closes the stop's {hi[2]-lo[2]:.1f} mm gap; the foot is then {tip-pre:.1f} mm off the cap, stress {abs(N)*sp:.0f} MPa at {at}; it leaves the cap at {abs(N)*pre/tip:.1f} N"
        out += f"\n   cloth: lifting the foot closes the stop at {(hi[2]-lo[2])/abs(up(hi, u)-up(lo, u))/k-pre:.1f} mm"
    print(out, flush=True)
a = sys.argv[1:]; h = float(a.pop(0)) if a and a[0][0].isdigit() else 0.7
for n in a or clips.CLIPS: run(n, h)
