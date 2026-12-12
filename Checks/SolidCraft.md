# Native SolidCraft checks

These checks cover the [six SolidCraft designs](../SolidCraft/) built with SolidCraft CLI 0.61.0. Each file stores editable operations, with no imported base feature. The original STEP imports reported spline modelling warnings in this version. Rebuilding the sections as sketches and lofting them cleared those warnings.

| Design | Timeline entries including sketches | Sketches | User parameters | Closed solids |
|---|---:|---:|---:|---:|
| Classic-66 | 99 | 26 | 33 | 3 |
| Classic-66-Camera | 109 | 26 | 35 | 5 |
| Classic-40 | 88 | 25 | 33 | 3 |
| Pocket | 75 | 23 | 25 | 2 |
| Classic | 75 | 23 | 25 | 2 |
| Plump | 80 | 28 | 25 | 2 |

SolidCraft evaluated the timelines without errors or warnings. All bodies have a marked print face. The [verification script](../Source/solidcraft_check.py) checks the body names, closed shells, timeline, seam, envelope and the three native print meshes. It also checks three independent edits to Classic-66 without changing the saved design.

- Enlarging GlassGap to 0.60 mm, TailRadius to 2.85 mm, MountHole to 3.3 mm and SlotWidth to 2.35 mm reduced the volume of all three affected solids.
- Setting LengthRadius to 105 mm and HeightRadius to 74 mm moved the nose to X = −114 mm and the soles to Z = −77 mm. Both halves still meet at Y = 0.
- Setting Depth to 70 mm, GlassWidth to 114.6 mm and MountPitchX to 92.5 mm moved both grille faces out by 1 mm while keeping the grille 8.5 mm deep overall.

These are regeneration checks. The hardware clearances below apply to the default values.

## Exterior comparison

The outer loft has not changed since this comparison. The native loft interpolates cross-sections of the original outer surface. The comparison sampled a 41 × 9 grid over each large B-spline surface domain in the exported STEP with at least ten poles in each direction. Rear points were reflected across the seam. Distances were measured to the original untrimmed display shell surface in Open Cascade. A grid may include points beyond a trimmed edge. These sampled values do not bound every point on the shell.

| Size | Sections | Samples | Median distance | Largest sampled distance |
|---|---:|---:|---:|---:|
| Pocket | 13 | 5,166 | 0.004 mm | 0.048 mm |
| Classic, 66 mm | 13 | 2,952 | 0.006 mm | 0.078 mm |
| Plump | 18 | 5,166 | 0.003 mm | 0.056 mm |

## Fit and print checks

The native models were exported to STEP and reimported into Open Cascade. Each returned the expected number of valid solids. The following default geometry checks found less than 0.001 mm³ of intersection per test.

- Both halves cleared the modelled USB cable. The display half cleared the elbow with 7 mm insertion travel, the four screw passages, driver access and the Waveshare glass and four threaded standoffs. The four mount webs retained the annular bearing surfaces. The five Waveshare solids are the ones selected for detailed tests in the [original board clearance check](Interference.txt). These checks do not test all 1,220 solids again.
- The standard shells cleared the Same Sky CMS-28588N-L152 with its supplier wire stubs. Each optional grille and matching rear shell cleared its speaker STEP and each other. The 40 mm build also cleared the Adafruit 3006 amplifier STEP. Its header and terminal block are absent from that file.
- The camera cradle and key cleared each other and the modified shell. Actual camera fit and ribbon routing remain experimental.

The [Classic-66 STLs](../SolidCraft/Print/) were exported individually with lay_on_print_faces enabled. Each was one watertight solid with minimum Z at zero and volume within 0.1% of its native body. The exporter warned about narrow triangles on 13 display faces and 14 back faces. The grille had no mesh warnings. Inspect the slicer preview and try the fit samples first.

No physical build, live microphone, speaker, USB power or acoustic test has been performed for this conversion.

## Support reduction

The rear builds dropped six unnecessary cuts before the mirror operation. One sketch now cuts the same 45° cable roof into both halves. The outside contour, fastening scheme and three-piece assembly stay the same. Both nose recesses are now blind on these builds. Filling the cavities increases the volume of the CAD solids. The slicer uses 10% infill inside them.

| Steep faces above the first layer | Before (d6660f6) | Current |
|---|---:|---:|
| Display | 1,303.42 mm² | 476.48 mm² |
| Back | 1,140.84 mm² | 84.78 mm² |
| Both shells | 2,444.26 mm² | 561.26 mm² |

Run `python Source/overhangs.py SolidCraft/Print/Display.stl SolidCraft/Print/Back.stl`. The test sums areas of triangles whose centroid is above 0.25 mm and whose unit normal has a Z component below −0.75. The 77% reduction measures steep surface area. Actual support material depends on slicer settings and bridging. The largest remaining flat patch is the 21 × 9 mm USB roof.

The [PLA projects](../SolidCraft/PrusaSlicer/) were reopened for slicing with their embedded settings in PrusaSlicer 2.9.4. All four projects were centred at X = 125 mm and Y = 105 mm, with their lowest points on Z = 0. Each shell leaves 16.5 mm on either end of the bed. The sliced output kept the MK3S and 0.4 mm nozzle checks and had no support extrusion. The short trial uses [two crops of the exported STEP](../Source/usb_trial.py) with the same bridge orientation. Physical bridge quality, nozzle flow, strain relief and screw retention still need a trial print.
