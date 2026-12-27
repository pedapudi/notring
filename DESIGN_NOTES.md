# Design notes: a JoWo #6 pen after the Rotring 600

## The Rotring 600 fountain pen

Production began in 1989 and the fountain pen has not been reissued. Lengths come from a dealer listing and an owner's
review. The other sizes are scaled from the dealer's side photo (139.7 mm capped), so treat them as good to about 0.5 mm.

| | Rotring 600 | This pen |
|---|---|---|
| Capped | 139.7 mm (5 1/2 in) | 142.7 mm |
| Unposted | about 127 mm (5 in) | 132.7 mm |
| Posted | about 171 mm (6 3/4 in) | 178.4 mm |
| Across flats | about 11 mm (owner: just under 7/16 in) | 13.0 mm |
| Barrel hexagon | 61 mm | 61 mm |
| Cap, of which hexagon | 60 mm, 38 mm | 63.7 mm, 38 mm |
| Round tail | 18.5 mm | 18 mm |
| Tail diameter / across flats | 0.84 | 0.83 |
| Body | brass, satin chrome or matte black | aluminium, bead blasted and anodised |

What makes it recognisable, and how each feature is used here:

- **Only the barrel and the cap are hexagonal.** Grip, tail and cap top are round and stepped in. Copied. It also solves
  the alignment problem: the grip has no flats, so where its thread stops does not matter.
- **Push-on snap cap.** An owner describes two snaps on the body, and a cap that goes on only with its sides aligned.
  Copied in function (next section). Worn brass retention is a known fault of the original; here an O-ring wears instead,
  and it can be replaced.
- **Diamond knurl on grip, tail and cap knob**, each between smooth rings. Copied. The second generation had shallower knurling.
- **Black O-ring on the tail** that holds the posted cap. Copied, and the same ring now also holds the cap when closed.
- **Flat, straight clip** wrapped round the cap neck. Not copied: the first clip is a ruler (see Scale truss clip).
  The band is kept as a turned ring, for looks only.
- **Ring under the end cap.** Copied as an enamel-filled groove, but in blue. "Rotring" means "red ring" and a red one is that company's mark.
- **Hexagonal end.** Not on the 600. The knob's last 0.8 is a hexagon, 9 across flats, with a second blue ring let into its end: the pen's cross-section, and the O of the wordmark.
  It is turned round, then six flats are milled. The knob screws on, so the hexagon stops at any angle to the pen's flats. One flat is a sixth of a turn, 0.125 of thread:
  taking up to that much off the knob's seat brings it into line, for one clip at a time.
- **Left out:** the logo, and the nib-size window with its rotating sleeve, which needs two more parts.

Why this pen is 2 mm thicker: the section-to-barrel joint sets the size, not the nib, so a slimmer nib unit alone changes nothing.
Outwards from the axis:

| Layer | Least diameter with 0.8 walls | Used |
|---|---|---|
| Converter bore | 7.7 | 7.7 |
| Section tenon, 0.31 of thread each side | 9.91 | M10 x 0.5 |
| Barrel spigot, wall outside the thread | 11.6 | 11.44 (0.72 wall) |
| Cap socket, 0.12 of play | 11.72 | 11.56 |
| Cap | 13.32 | 13.0 (0.72 wall) |

13.0 is a choice between looks and wall. Much of the 600's elegance is slenderness, capped length over width: 12.7 for the 600, 11.0 here, 10.6 at 13.5
and 11.2 at 12.7, where these two walls would be 0.65. The first version was 12.7 with M10 x 0.75 and had 0.5 in the spigot. JLCCNC suggests 0.8
and gives 0.5 as the least. They give no reason; the likely one is walls bending under the cutter, and these two are short rings, 2.5 and 4 long, backed by thick metal. The cap's rim is the part
most likely to dent in a fall. Without the hexagonal key about 12.6 is possible with 0.8 walls, but then nothing holds the cap's flats in line with the barrel's.

Grip, tail, cap neck and clip follow the body, so their widths keep the same ratio to it (tail 0.83, grip 0.80, neck 0.84). Grip and tail share the
cap bore and the O-ring size, so they grow together. The ring in its groove, 11.3 across, must still pass the 11.56 socket.

## Weight and balance

Calculated from the model's volumes by `sweep.py`, with an assumed 3.1 g converter and no ink. Balance is measured from the nib's tip. A full converter adds about 0.9 g and moves the balance less than 1 mm forward.

| | Length | Weight | Balance |
|---|---|---|---|
| Unposted | 132.7 mm | 25.9 g | 79 mm, 60 % of the length |
| Posted, collar | 178.4 mm | 35.5 g | 98 mm, 55 % |
| Posted, a clip | 178.4 mm | 37.0 to 38.6 g | 100 to 103 mm, 56 to 57 % |

Against [204 measured fountain pens](https://www.vintagepens.com/pendata.pdf): the medians are 67.5 mm unposted and 90 mm posted, and the furthest back are 85 and 110. The nearest in weight are the Pelikan M800
(20.25 g, 80 mm; posted 28.5 g, 95 mm) and M1000 (23.25 g, 85 mm; posted 32.25 g, 100 mm). So the balance is that of a large pen either way. Posted it is also long and heavy: the weight behind the grip pulls
about twice as hard (21 N mm against 10, about a point 39 mm from the tip). It is meant to be written with unposted. No length was chosen for balance: 132.7 is 23.7 of nib, 30 of grip, 61 of hexagon and 18 of tail.

## Nib units considered

| Unit | Housing thread | Notes |
|---|---|---|
| JoWo #6 (used) | M7.4 x 0.5 | same unit sold under many brands; Kanwrite nibs and Flexible Nib Factory housings are made to fit it |
| JoWo #5 | M6.5 x 0.5 (6.4 also quoted) | 7.0 body, 7.25 lip; stocked by general pen shops |
| Bock 180, 076, 060 (#5) | 6.4 x 0.6, drill 6.0 | shared housing thread; Kaweco sells the 060. One maker drills 8.33 for the collar, so hardly slimmer than JoWo #6 |
| Bock 250 (#6) | 7.9 x 0.6, drill 7.3 | housing reported oversize for a standard tap |
| Schmidt FH241 (#5) | not found | 41 long, 7.0 across the nib |
| Lamy nibs | none, push fit | the feed needs a keyed channel in the section; no dimensions found |

## Cap: key and snap

- Both ends of the barrel carry the same hexagonal spigot, 11.44 across flats and 2.5 long. The cap mouth has an 11.56 socket.
  The key is on the barrel because the barrel has the visible flats. Rotational play is 1.4 degrees nominal, about 0.17 mm at the corners.
- One 9 x 1 mm O-ring, stretched 3 %, sits 5.7 mm from each cap seat. It is squeezed 20 % as it slides in, then drops into a groove in the
  cap bore, where 9 % remains so that it still seals (4 % at the worst tolerances). Stretching thins the ring, so the real figures are 1 to 2 % lower.
- The fits work with +/-0.05 on both parts, because +/-0.02 costs far more (see Cost). At the limits the hexagon has 0.02 to 0.22 of play
  in its socket and the smooth lands 0.05 to 0.25 in the bore. The ring is squeezed 15 to 25 % while sliding. The bore is Ra 1.6 for the ring.
- The snap force has not been calculated or tested. If it is too weak or too strong, change the cap groove (`det_d`, `det_w`)
  or the ring hardness.
- The cap has no vent, so removing it draws a slight vacuum. If the nib drips on opening, that is the cause.

## Edges

| Where | Size | Purpose |
|---|---|---|
| Hexagon's long edges, barrel and cap | R1.5 | soft in the hand. Takes the same off the corner as the first version's 0.45 flats, so 0.75 of wall is left outside the socket corners |
| Cap mouth, both barrel shoulders, all round | 0.2 | the seam reads as one fine line and hides small misalignment |
| Spigot tips, section seating ring | 0.2 | guides the cap on; no sharp step by the fingers |
| Cap bore, behind the socket | 20 degree ramp, 0.9 long | squeezes the O-ring gradually; at 40 degrees it could be cut |
| Cap's top end; clip: both lower edges, plain top edge, knob end | 0.3 | pocket cloth and touch |
| Clip windows, top | 0.2 | looks only, for $4.21: the first to go |

Left square on purpose: the clip's marked edge and tip face (the scale), the inside of the cap mouth and the back of the section's bore (0.72 and 0.8 of wall),
the O-ring grooves (0.1 at most), and the inner face of the clip's washer (a cutter cannot follow it up under the lip).

## Nib unit and converter

Nobody here has measured a real unit, and [JoWo](https://jowo-schreibfeder.de/) publishes only the 6 mm feed diameter. The sizes come from the [dimensioned drawing FPnibs publishes](https://www.fpnibs.com/products/jowo-6-14k-nib-unit)
(last picture of the gallery) and from bores that pen makers report as working. They agree.

| From the grip face | FPnibs drawing | Bore here | Bores in use |
|---|---|---|---|
| Lip, stays outside | 0.7 thick, about 8.9 dia (scaled) | none | |
| Collar | 8.5 dia x 2 | 8.6 x 2.5 | 8.5 x 2, 8.6 x 3, 8.84 x 2.5 |
| Body | 7.5 dia to 12.5 | 7.65 to 13.0 | 7.6, 7.67 to 12.7, 7.67 to 13.5; 7.5 sticks |
| Thread | M7.4 x 0.5, 12.5 to 16.9 | 7.0 +0.1/0 from 13.4 to 20.5, tapped M7.5 x 0.5 by hand | drills 6.9, 7.0, 7.04; taps M7.4 and M7.5 |
| Plain end | 6.9 dia to 19.9 | passes the thread, 6.96 at least | |
| Nipple | 2.5 dia to 23.9 | | |

- **Why M7.5 for an M7.4 thread:** FPnibs tells makers to tap M7.5 x 0.5, and one maker reports some housings very tight in M7.4. An M7.4-6H hole can
  also be 6.86 inside, less than the 6.9 plain end. Too loose only costs a little thread depth, because the collar and body bores centre the unit;
  too tight scraps the section. 3.5 mm of thread is engaged, 7 turns.
- **Nib, from above:** 9.06 wide at the shoulders on the drawing, 8.7 to 9 measured by owners, 11 mm behind the tip. The drawing shows 23 mm standing out of the
  housing. Three photos, scaled by the housing, show about 21.5 (one from [Goulet](https://www.gouletpens.com/products/jowo-6-steel-nib-unit-rose-gold), two from FPnibs). The model keeps 23, which
  needs the longer cap.
- **Nib, from the side:** no published dimension was found, but photos of two different units agree. FPnibs' gives a top line 3.0 above the axis at the housing
  and 2.3 at the tip. Goulet's is squarer to the camera and shows the whole housing, so its 7.5 body sets both scale and axis: 2.98 and 2.3.
  A nib wrapped on the 6 mm feed can be no higher than 3 plus its sheet at the housing, which also fits. Take the heights as good to about 0.25.
  The CAD pictures on [penturners](https://www.penturners.org/threads/jowo-housing-cad-file.163862/) draw the tip on the axis; both photos show that is wrong.
- **Room over the nib:** the cap ends in a closed stub, 6.4 bore, threaded outside only beyond the tip, and the knob is a blind tapped hole, so the nib never passes a
  thread. The nib clears the stub by 0.56 and the bore over its shoulders by 0.22. It still clears if it sits 0.5 higher than the photos show, or if it is
  0.4 wider than the drawing. That covers the known spread, so the cap can be ordered without measuring a unit.
- **Old and new nibs:** JoWo changed the shape around 2021. [Flexible Nib Factory](https://flexiblenib.com/store/2021/12/25/new-jowo-6-nibs-in-the-wild/) says the new one is wider at the shoulder and
  curves less at the tip, without figures; in their photo the two differ by about 1 % in width. The size mark is on the side of a new nib and in the middle of an old one.
- **Sealed cap:** the stub has no opening, so only the O-ring stands between the nib and the air. The clip and knob can come off without unsealing it.
- **Converter, Schmidt K5:** 73 to 76 mm long, 7.8 to 8.0 at the metal band, by seller. A seller gives 7.3 for the clear tube. The section is long, so the tube
  reaches into it: the bore is 7.7 there. Scaled from a photo, the turning knob is about 6.6, so it fits the 7.4 bore in the tail.
  76 long leaves 1.9 mm at the end.
- **Still unknown:** the tolerance of the moulded housing (makers mention oval ones and moulding ridges). This concerns the grip section, not the cap. Its bores follow
  sizes that several makers report as working, and the thread is tapped by hand with the unit there to try. A plastic print does not test the fit,
  because resin is held to about +/-0.2 and these fits have 0.1 to 0.15 of play.

## Scale truss clip

One part in 7075 aluminium: a truss whose joints are the divisions of a 40 mm ruler. The struts meet the marked rail at 10, 20, 30 and 40 mm
from the tip and the plain rail at the fives. The tip face is zero.

- **Why 7075:** the lift before a flat spring bends for good is set by yield strength over stiffness. Of the metals JLCCNC lists, 7075 is far ahead:
  420 MPa over 71.7 GPa, against 205 over 193 for SUS304. They do not list titanium, 303 or spring steel, and custom parts must be at least 5 x 5 x 1 mm.
- **Numbers (calculated, not tested):** 2.5 N on 0.5 mm cloth, 4.2 N on 1 mm, 3.9 mm of lift before it bends, 1.35 mm of room for cloth.
  Between the windows only the two rails are counted, so the real clip is somewhat stiffer.
- **Seating:** a lip bears on a flat milled on the cap neck, which stops the clip turning. The foot is cut 0.2 low, so it still presses on the cap with +/-0.1 on the clip,
  and being flat it lines the clip up with the hexagon.
- **Scale:** the 5 mm divisions are milled, so they do not depend on laser marking; fill them with yellow enamel. The millimetres are optional laser lines.
  JLCCNC suggests a 3 mm margin around laser marks, which a ruler edge cannot give, so expect a question or an incomplete line.

| JLCCNC limit | Clip |
|---|---|
| Part at least 5 x 5 x 1 | 48 x 12.2 x 15.5 |
| Metal wall 0.8 recommended | 1.2 struts, 1.4 rail, 1.5 arm |
| Inside radius at least depth/10 + 0.5, never under 0.5 | windows R0.8 (needs 0.65), underside R1.5 (needs 1.3), divisions R0.5, 0.2 deep |
| Every face reachable by a cutter | yes, from above, below and the knob end |

SolidCraft's `inspect.machinability` finds nothing with these limits and those three directions. The square inside corner behind the lip can only be cut from
below, and the drawing says so. The washer end is 12.2 across because a wider one would leave sharp pockets beside the arm.

To fit it: slide the washer end on to the cap neck with the lip on the flat, then screw the knob on to the stub that stands through it.

An earlier version copied the Rotring 700 clip (plate, rod and ball; 1993 Design Plus award). Owners of the 700 report the rod bending for good.
Its ferrule and ball were too small for JLCCNC.

## Rectangular clips: Tongue, Peg, Fold

Three alternatives to the truss, defined in `clips.py`. Each is one piece of 7075 on the same washer end, so all fit the same cap and knob. All stay open as options, and so does the pen without a clip.

| | Tongue | Peg | Fold |
|---|---|---|---|
| What bends | a 1.35 tongue cut from the plate's middle | the 0.9 floor of a square eye | the whole 1.5 strip |
| To put it on cloth | press the tail | press the tail | slide it on |
| Stiffness at the foot, N/mm | 2.0 | 2.7 | 1.9 |
| Grip on 0.5 / 1 mm cloth, N | 1.8 / 2.8 | 2.5 / 3.8 | 1.9 / 2.8 |
| Lift before it bends for good, mm | 4.3 | 4.4 | 5.1 |
| Thumb force to the stop, N | 11 | 19 | - |
| Foot opening at the stop, mm | 1.9 | 2.2 | - |
| Stress at the stop, MPa (limit used 420) | 377 | 325 | - |
| JLCCNC automatic quote, 26 Dec 2026, 6 days | $66.00 | $49.27 | $47.77 |

Calculated with `clip_fea.py` (linear, 0.7 mm mesh), not tested.

- **Where the spring sits:** a thumb at z 59 only has leverage on a spring well forward of the knob, and only if the part carrying the thumb's load is much stiffer
  than the spring. That is why the Tongue is milled thinner than its frame and why the Peg's eye starts at z 37.
- **Stops:** the Tongue's rails meet the lip block, the Peg's tail meets the jaw below it. The gaps are 1.6 mm, set so that pressing cannot bend the spring for good.
  Lifting the tip by hand is different: the Peg's stop still closes in time (3.6 mm), the Tongue's does not (5.0 mm, after the 4.3 mm limit).
- **Preload:** the foot is cut low (0.4, 0.4, 0.5) so it still presses on the cap with +/-0.1 on the clip. The STEP files have this; the assemblies draw it touching.
- **Edges:** 0.5 chamfer round the top, 0.3 along the lower edges, corners R1.5, and a sloped lead-in under the tip so cloth slides in.
- **Quote basis:** 7075, bead blast, black anodise, +/-0.05 for the spring thickness. At +/-0.10 the Tongue is $57.96.
- **Likely shop questions:** the corners behind the key face must be finished from below. Two radii on the Tongue are slightly under JLCCNC's depth/10 + 0.5:
  the slots (0.69 against 0.70) and the lower corner under the tail (0.74 against about 0.8).

## Earlier clip ideas

Kept in `clip_ideas.py` on the same washer end, so all fit the same cap and knob. None has a shop drawing or a price. Grip is on 1 mm of cloth; lift is how far the tip opens
before the clip bends for good. Both are calculated by hand, not tested. Facet, Ruler, Truss and Ruling pen were worked out for the 12.7 mm body.

| Idea | Grip, N | Lift, mm | What it is |
|---|---|---|---|
| Lever | 4.4 | 3.7 | Milled bracket and lever, with a stock pin and two stock springs fitted by hand |
| Flexure | 3.9 | 3.0 | The lever in one piece: a 0.8 mm leaf is both hinge and spring. Led to Tongue, Peg and Fold |
| Roller | 4.3 | 4.1 | Two spring rails carrying a pair of small ball bearings |
| Coil | 3.8 | 12 | One length of 1.2 mm spring wire, wound twice each side of a pin |
| Facet | 3.3 | not worked out | The hexagon's side faces carried up into the clip |
| Ruler | 3.6 | 5.8 | A plain 40 mm scale; became the scale truss |
| Truss | at least 2 | 4.9 | An open lattice; became the scale truss |
| Ruling pen | 3.9 | set by a screw | Two blades and a brass thumbscrew. The lower blade still overlaps the cap by 0.15 mm |

## Without a clip: the collar

The pen must also work with no clip. The knob cannot simply be screwed on without one: it clamps the clip's 2 mm washer, and its thread meets the plain part of the
stub after about 0.2 mm, so it would jam nearly 2 mm short of the neck. The stub cannot be threaded further down because its wall over the nib is only 0.75.

A plain turned collar (`gen.collar`) takes the clip's place, with the cap and knob unchanged. Its 2 mm wall replaces the washer and its 1.4 mm skirt covers the flat
that keys the clips. It is 12.7 across, like the cap's band, and inside the hexagon, so the pen still lies on its flats. The skirt is 0.7 thick, now the pen's thinnest wall
(JLCCNC: 0.8 suggested, 0.5 least), and carries no load. Set `asm.CLIP = asm.NO_CLIP` to assemble it. JLCCNC's automatic quote is $14.65 at +/-0.10
(26 December 2026). Copy the toleranced sizes of `collar.pdf` into the remark: that setting has no slot for a drawing.

## Threads and ordering (JLCCNC)

| Joint | Thread | Reason |
|---|---|---|
| Nib unit to section | M7.5 x 0.5, tapped by hand | takes JoWo's M7.4 x 0.5 (see Nib unit) |
| Section to barrel | M10 x 0.5 | shallow thread, so 0.84 of wall is left outside the converter; 6.5 long, 13 turns |
| Knob to cap | M8 x 0.75 | standard fine thread, on a hollow stub that clears the nib tip; 4 turns engage |

- The threads and their pilot sizes are in one table, `THREADS` in `gen.py`. The assemblies cut real helices from it; the shop's STEP files
  keep plain cylinders, because JLCCNC asks for the pilot hole only and cuts threads from the drawing. The assemblies show the nib thread as it is after tapping.
  Pilot holes: 7.0, 9.53, 7.25. Blanks for the outside threads: 9.93 and 7.9. All lie inside the ISO 965 limits for 6H and 6g, which `gen.py` checks.
- In the assemblies the male threads are turned to the angle where they mesh (`MESH` in `asm.py`). The interference check (`clash.py`) then finds no
  overlap at any thread.
- Grooves are 1.0 mm wide or more, so that a 1 mm cutter fits.
- JLCCNC takes threads, tolerances and finish from the 2D drawing only, so upload each STEP with the PDF of the same name and
  tick "Threads: yes". Holes are modelled at tap-drill size, as they ask. The section is ordered first, to try the nib unit and converter in it.
  Alone it was quoted at $30.57 plus $3.12 for the slow shipping (Global Standard Direct Line, orders up to $59).
- The nib thread is tapped by hand after delivery, because M7.5 x 0.5 is non-standard and JLCCNC asks for a physical sample of such threads.
  The drawing asks for a plain hole, 7.0 +0.1/0: the 6H minor diameter runs from 6.96 to 7.10. Tap from the grip face; the 7.65 bore guides
  the tap. The unit needs full thread to 16.9 from the face, so run the tip to about 20.5 with a plug tap (chamfer 3 to 5 threads, 2.5 at most).
  A taper tap needs more. Stay short of 23: past 20.5 the tap scores the 7.2 bore, and the O-ring groove starts at 23.65 with 0.95 of wall.
- JLCCNC's [thread table](https://jlccnc.com/help/article/threaded-hole-guideline) lists coarse metric sizes only, up to M16. M10 x 0.5 and M8 x 0.75
  are not on it, so ask them to confirm both before paying.
- They suggest 0.8 mm minimum for metal walls and 0.5 at the least. Counted at thread roots and under a full-depth knurl, every wall here is 0.8 or more at nominal
  size except four: 0.70 at the collar's skirt, 0.72 at the barrel's spigots and round the cap's socket, and 0.75 at the cap's stub. `gen.py` prints them all. Edge breaks, 0.3 long, are thinner.
- They [support diamond knurling at 0.8 and 1.0 pitch](https://jlccnc.com/blog/knurling-cnc). They do not say whether they cut or form it, or what it costs.
  Forming can push a thin wall out of round, so the drawings ask for cut. The grip has 1.3 of wall before knurling and 0.9 under it.
- Clip: 7075, "bead blasting + anodising", +/-0.10. The site has no slot for a drawing at that setting when there are no threads, so copy the
  toleranced dimensions of `clip.pdf` into the remark (500 characters at most). For the millimetre lines also select laser marking and attach `clip_laser.dxf`.
- Enamel goes in by hand after anodising: blue in the knob's two rings, orange in the grooves where a clip is pressed, yellow in the milled divisions of a scale. On a silver clip use black for the scale: yellow cannot be read there.

## Cost

JLCCNC's automatic quotes of 26 December 2026: one pen, 6-day build, before shipping ($25.68 by UPS). Their manual review can still change them.

| Part | Price | Tolerance |
|---|---|---|
| Cap | $53.86 | +/-0.05 |
| Barrel | $47.17 | +/-0.05 |
| Section | $30.57 | +/-0.05 |
| Knob | $21.76 | ISO 2768-m |
| Four parts every pen needs | $153.36 | |

| With | Its price | Whole pen |
|---|---|---|
| Collar, no clip | $14.65 | $168.01 |
| Fold | $47.77 | $201.13 |
| Peg | $49.27 | $202.63 |
| Scale truss | $54.56 | $207.92 |
| Tongue | $66.00 | $219.36 |

- **Tolerance** was the cost that could go without changing the look. The first quote, at +/-0.02 (clip +/-0.05), was $276.88; looser tolerances took the same pen to $189.61.
  The section at +/-0.10 would save $3 more, but the O-ring would no longer be sure to seal.
- **Rounding and chamfers** cost more than the growth from 12.7 to 13.0: $3.42 on the cap, $2.05 on the barrel and $4.33 on the truss clip, at the site's default
  settings. The truss's window chamfers are the dearest, $4.21 at the real settings. Its laser marking is $0.94.
- **The knob's hexagonal end** and its ring cost $3.78. The hexagon is for looks, so it keeps the general tolerance.
- **Time:** an 11-day build was about 11 % cheaper on earlier quotes.
- **Copies:** two of everything cost $156.97 each on the 12.7 pen (not quoted again since). Each part line carries about $9 of engineering fee whatever the quantity,
  so fewer different parts and more copies are what lower the price from here.
- **Threads:** the automatic price does not change when threads are selected, so the manual review may add to it.

### The $2 monthly special does not fit this pen

[JLCCNC's special](https://jlccnc.com/events/monthly-cnc-prototyping-subsidy) was tried on 26 December 2026. A part must pass its
[design rules](https://jlccnc.com/help/article/special-deal-design-guidelines) and then an automatic toolpath programmer.

- Section and knob: refused as too complex. Barrel and cap: refused by the design rules (thin walls, and a narrow groove on the cap).
- Clip: refused by the design rules, even redrawn until all 25 listed checks passed. The list does not name the remaining reason.
- Plain brackets of the clip's size (a thin arm with a square end plate and hole) pass the rules, but the toolpath programmer fails on
  all four tried, one with a 3 mm arm. A simple block got its toolpath, so the fault is the shape: a thin arm square to an end plate.

The redrawn clip still has a use. In 6061, with a milled scale bar in place of the laser marks and ISO 2768-m tolerances, its normal price is
$37.31 against $48.50 for the clip of that time. It bends for good at 2.3 mm of lift instead of 3.9. It is not adopted.

## Sources

- Rotring: [generations guide](https://www.fountainpennetwork.com/forum/topic/248966-rotring-600-visual-guide/),
  [owner's review](http://pocketphilosophies.blogspot.com/2012/01/rotring-600-fountain-pen-review.html),
  dealer photos [silver](https://www.peytonstreetpens.com/rotring-600-fountain-pen-2nd-gen-matte-silver-extra-fine-steel-nib-near-mint-in-box-works-well.html)
  and [black](https://www.peytonstreetpens.com/rotring-600-fountain-pen-3rd-gen-matte-black-fine-steel-nib-excellent-works-well.html)
- Rotring 700: [Rotring Museum](https://rotringmuseum.com/rotring_item.php?id=643), [photos of the series](https://unofficialrotring.wordpress.com/2015/04/14/rotring-700/),
  [owners on the clip bending](https://www.fountainpennetwork.com/forum/topic/72241-rotring-700-a-surprise-to-find-its-a-very-nice-pen/)
- JoWo #6 bores: [step drilling](https://www.penturners.org/threads/m7-5x-5-tap-for-jowo-6-nib.186121/),
  [drill sizes](https://www.penturners.org/threads/threads-for-jowo-and-bock-nibs.180571/),
  [section tutorial](https://woodbarter.com/threads/kitless-tutorial-part-1-making-the-nib-grip-section-for-a-jowo-6-nib-unit.38857/),
  [CAD model of the FPnibs drawing](https://www.penturners.org/threads/jowo-housing-cad-file.163862/),
  [#5 dimensions](https://www.penturners.org/threads/jowo-5-nib-unit-dimensions.161776/)
- JLCCNC: [ordering](https://jlccnc.com/help/article/cnc-machining-ordering-guidelines),
  [design guideline](https://jlccnc.com/help/article/CNC-Machining-Design-Guideline), [capabilities](https://jlccnc.com/capabilities/cnc-machining-service), [knurling](https://jlccnc.com/blog/knurling-cnc),
  [laser marking](https://jlccnc.com/help/article/uv-printing-laser-marking-design), [7075](https://jlccnc.com/help/article/Aluminum-7075-CNC-Machining), [SUS304](https://jlccnc.com/help/article/sus304-cnc-machining)

## The web page

`docs/index.html` tells the pen's story in order: what it takes from the Rotring 600, what was changed and why, the bought parts and public files, and the clips.
It borrows from four people, each for one job:

- **Ellsworth Kelly:** one flat colour to a panel. Each clip has its own, and picking a clip turns the whole stage that colour.
- **Frank Stella:** bands with bare lines between them. Here they are true cross-sections of the pen, and the lines are its real gaps.
- **Roy Lichtenstein:** the 3D view is drawn like a comic, with flat colour, a black contour and dots for shade.
- **Edward Tufte:** every clip in one table, drawn to one scale, with each value written beside its mark. Prices are left off the page, because they depend on where the pen is made.

The measurements are drawn as on a drafting board, since the 600 came from a maker of drafting instruments. The pen lies on a squared sheet (5 mm) with its centre line, its length and its
end view, which turn with it. Below, the capped pen carries the outline of the 600 as a red phantom line, set out from the sizes in the table at the top of these notes, with the two joints between
cap and barrel lined up. The round ends of the 600 are drawn at 0.84 of its width, as measured on its tail. Section marks A to D lead to the cross-sections. Figures are drawn in single strokes (`GLYPH`), like template lettering.

The table shows each clip from the side and from above, because a ruler or a truss cannot be seen from the side. Printed marks share their clip's outline: outlined one by one, they vanish.
The panels leave out the millimetres, which are finer than a pixel at that size. The page shows only the silver pen: the black contours are lost on a black one.

The page is always on white paper, because the black contours disappear on a dark one. The buttons are pictures built from a few shared pieces of the pen, with names for screen readers and on hover.
The O of the wordmark is the pen seen from its end.
