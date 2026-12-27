# nOtring, a drafting-style fountain pen

A hexagonal aluminium fountain pen after the Rotring 600: knurled round grip, push-on snap cap, JoWo #6 nib unit, Schmidt K5
converter. 142.7 mm capped, 13.0 across the flats.

**[See it in 3D](https://pedapudi.github.io/notring/)**: turn it, uncap it, cut it open and try every clip.

- **Machined parts:** section, barrel, cap, knob, and either a clip or the plain collar that replaces it.
- **Clips:** `clip` (the scale truss), `clip_tongue`, `clip_peg`, `clip_fold`. All fit the same cap and knob; none is chosen yet.
  Eight earlier ideas are kept in `clip_ideas.py`; they fit too, but have no shop drawings.
- **Bought:** nib unit, converter, two 9 x 1 mm O-rings, an M7.5 x 0.5 plug tap.
- **State:** quoted by JLCCNC at $164 without a clip and $197 to $216 with one, before shipping. Nothing has been made or tested.

Reasons, sources and open questions are in [DESIGN_NOTES.md](DESIGN_NOTES.md).

    python3 gen.py && python3 clips.py && python3 asm.py   # scripts in build/, and a table of walls and clearances
    SC=~/git/solidcraft/target/release/solidcraft-cli
    for p in section barrel cap knob collar clip clip_tongue clip_peg clip_fold nib; do $SC run build/$p.json --save build/$p.sc --out build/$p.step --quiet & done; wait
    $SC run build/asm_posted.json --save build/asm_posted.sc --out build/pen_posted.step --quiet
    uv run drawing.py                         # build/*.pdf, the drawings for the shop, and clip_laser.dxf
    uv run clip_fea.py                        # stiffness and stress of the tongue, peg and fold clips
    python3 clash.py                          # checks that no parts overlap, and that the clips can be cut; or name clips: clash.py peg fold
    python3 render.py silver                  # or black; then a clip (tongue peg fold collar) and views (capped open posted detail clip threads)
    python3 explorer.py                       # docs/models.json, the 3D models for the web page
    uv run --with playwright explorer_test.py # tries the page in Chrome
    python3 sweep.py 58 61 64                 # mass and balance at several barrel lengths

`docs/` is the web page, served by GitHub Pages from `master`. Run `explorer.py` again after changing a part. The clips' grip and opening and the lengths on the page are typed
into `docs/index.html`, so change them there too.

Every dimension is a parameter in `gen.py` (`P`, `THREADS`). The assemblies have real threads. The part files for the shop have plain
cylinders there, as JLCCNC asks, and the drawings specify the threads. The exception is the nib unit's thread: the shop leaves a plain 7.0 +0.1/0 hole
in the section and you tap it (depths in the design notes). Knurls are plain diameters, also specified in the drawings. The nib unit's sizes and their sources are in the design notes.

## Licence

[Apache 2.0](LICENSE), for everything here: code, drawings, CAD files, pictures and the web page. It gives no rights in the names or marks of others. Rotring is a trademark of its owner,
which has no part in this project.
