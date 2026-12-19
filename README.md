# Fountain pen (drafting-tool style)

JoWo #6 nib (housing thread M7.4x0.5), international converter. Hexagonal (Rhodia scRipt / Kaweco Special style; `N` in gen.py) turned+milled aluminium for JLCCNC.

    python3 gen.py && python3 asm.py     # writes build/*.json
    SC=~/git/solidcraft/target/release/solidcraft-cli
    $SC run build/cap.json --save build/cap.sc --out build/cap.step   # likewise section, barrel
    $SC snapshot build/asm_posted.sc --out build/posted.png --view front

All dimensions are parameters in `gen.py` (`P`). Verify the nib-unit thread and flange with calipers before ordering.
