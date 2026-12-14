# Lightning Piggy P3 ROBOTECHY — Daddy

Both halves have [engraved soles](../Renders/One-soles.png). The front foot reads `P3 ROBOTECHY` and the rear foot reads `DADDY V1.0`. The lettering is recessed 0.6 mm so the feet sit flat.

[SolidCraft 0.61](Piggy.sc) · [STEP for SolidWorks](Piggy.step) · [Print STLs](Print/) · [PLA projects](PrusaSlicer/) · [Build guide](../BUILD.md)

The [optional two-colour shells](Bolt/) use the same mounting points. The SolidCraft build spaces the speaker vents around the full forehead outline. Each bolt prints flush in yellow PLA.

The native document and STEP assembly contain eight solids at a common origin. Print **Display**, **Back** and the paired [Tray](PrusaSlicer/Piggy-Tray.3mf) once each. Hide **Adapter** and **Strap** for the 66 mm speaker. Hide **Cradle** and **Key** without the camera. For the [adjustable camera mount](../BUILD.md#choose-the-cradle), hide only the original Cradle and insert [CradleWide.step](CradleWide.step) at the shared assembly origin. Its [standalone SolidCraft file](CradleWide.sc) keeps the alternate part out of the default assembly. The plastic parts contain no supplier models. The STEP file imports as solids with no SolidWorks feature history.

[![Two speaker installations seen from the centre seam](../Renders/One-speakers.png)](../BUILD.md#speaker-installation)

### Pupil insert

For a light-up grille-side eye, see [LED variants, CAD and wiring](LED/). The standard back has a blind recess and needs replacing to use this option.

[Pupil.sc](Pupil.sc) and [Pupil.step](Pupil.step) contain one optional part in print orientation. For SolidWorks, rotate it −90° about Y and place the flat rear centre at (−95.112, ±31.395, 28.397) mm. Use positive Y on the grille side. Fit the negative Y copy only without a camera. The rounded front sits at the pink lip. The [STEP check](../Source/check_pupil.py) tests insertion and 0.20 mm radial clearance in both shells. Retention depends on [adhesive](../BUILD.md#black-eye-inserts) and needs a physical test.

Adjust PupilDiameter, PupilDepth or PupilRound in the separate file. A deeper part could enter the camera bay. Keep the current shells and reprint just the small part for fit adjustments.

## Change a dimension

Open a copy of Piggy.sc. Use Parameters for dimensions and the Display side and Back views for orientation. Distances are millimetres.

| Change | Parameters and dependencies |
|---|---|
| Body | LengthRadius 99, HeightRadius 68, Depth 64. The eye location is fixed to the camera holder. The original sole curves use FootScale 26. |
| Screen | GlassWidth 114.4, GlassHeight 66.8, GlassGap 0.5 and Recess 7. The bezel follows the glass. The PCB opening and plug shape are board-specific. |
| Display mounting | MountPitchX 92 and MountPitchZ 50 locate the four board standoffs. RibStart 17 sets the start of each 60° slope from the seam. WindowHeight 63.4 sets the root position. MountHead 4.7 and MountWeb 3 locate the nominal screw head relative to the board seat. |
| USB-C socket | PlugWidth 18 and PlugHeight 11 with 4 mm corner radii. SocketSetback 4, WingSpan 25.6, WingHeight 9.4 and WingDepth 6.6. See the [tray dimensions and test](USB.md). |
| Case | BoltSpan 70, BoltDrop 37. Four screws are spread above and below the speaker. |
| Display side of joint | InsertBore 5.8, InsertDepth 6, TipBore 4.5 and TipDepth 20. Both depths start at the seam. |
| Back side of joint | ShellClearance 4.75, HeadDiameter 8, HeadPlane 40 and ToolDiameter 10. The 90° countersink follows the two diameters. |
| Camera | SensorWidth 9.1 sets the pocket width and top clearance. HeadDepth 2.07 sets the shoulder from the taped back. LensRadius 4 sets the narrow bore. Keep a bearing surface under each head corner. |
| Speaker | WellRadius 42 plus a rounded square cut with EarSpan 65 and EarRound 5. FixingPitch 52.2 and GrilleWeb 4.5. SpeakerBore 4.1 sets the diameter of the four 9 mm deep M3 pockets and the two through holes in the adapter. Its outside diameter, the pocket for the small driver and the strap are specific to this hardware. |
| Vents | SlotWidth 2.45 and SlotPitch 4.05. The Lightning grille sketch leaves the bolt in the wall. Check the webs after changing either value. |

Recheck all purchased parts and cable paths after edits. The camera holder, coupler bay, amplifier, USB relief and trial cuts use the stock hardware coordinates.

## Display mounts

The four ribs rise from the window wall at 60° to the print bed. The standoffs still seat 43.85 mm from the seam. Each Ø7 driver passage narrows continuously to the Ø3.1 clearance hole through a 90° cone, from depth 39.70 to 41.65 mm. This lets each new perimeter overlap the previous layer. No stepped bridge or removable support column is needed inside the screw seat.

With a 6 mm overall screw, the ideal Ø4.4–4.7 head gives 3.15–3.00 mm of nominal projection into the standoff. The [assembly checks](../Source/fit_one.py) model the screw envelope and a slim driver. The retail screw dimensions come from the [listing](https://www.amazon.co.uk/dp/B0FBMG9GWD). No supplier STEP for this screw was available. Check thread depth, head seating and rib strength on a print.

## Shell joint geometry

[![Screw passages on the raised-bolt LED back and installed brass inserts on the display half](../Renders/One-inside.png)](../BUILD.md#shell-inserts)

[![M4 shell joint section](../Renders/One-joint.svg)](../BUILD.md#shell-inserts)

Both fastener axes on the original Robotechy left and right STLs were measured at X ≈ −50 and +49.95 mm, Z = 0. The new four axes are at X = ±35 and Z = ±37 mm. All depths below are measured from the centre seam into the respective half. The [kit listing](https://robotechy.com/products/lightning-piggy) identifies the hardware.

| Original feature | Profile reproduced at all four locations |
|---|---|
| Insert pocket | Ø5.8 to 6 mm deep with a square shoulder. The nominal Ø6 knurls displace plastic during installation. |
| Tip clearance | Ø4.5 from 6 to 20 mm deep, then a 118° drill point ending at 21.35 mm. |
| Screw clearance | Ø4.75 to 38.375 mm deep. |
| Screw seat | 90° countersink to Ø8 at 40 mm, then a flat 1 mm radial ledge. |
| Driver access | Ø10 from 40 mm to the curved exterior. The deeper body changes the length of this opening. |

The original meshes show no separate fillet or chamfer at the pocket mouth, shoulder or access rim. The countersink is conical. Very small edge breaks below mesh resolution cannot be ruled out. The [joint sample](Print/Joint.stl) is a cut through the upper front joint of the current STEP.

## USB-C tail

Use the [standard CAB0909 pair](USB.md) or the [YINGAYOU-106 alternative](USB106.md) in the same shell pocket. Print the pair once, then reuse them after testing the split socket sample. The supplier moulding is modelled from estimates.

## Verification

- SolidCraft evaluated all eight bodies without timeline warnings or imported base features. Each shell STL is watertight, on the bed and within 0.2% of the CAD volume. The STEP contains the two shells, two trays, adapter, strap, cradle and camera key.
- [check_one.py](../Source/check_one.py) reports the combined minimum and maximum extents of the two assembled shell meshes. The result is 207.000 × 125.839 × 143.741 mm. The screen recess trims the display side to 61.839 mm from the seam. The back extends 64 mm, or 64.6 mm with the raised bolt. The same calculation on the original Robotechy left and right STLs gives 145.000 × 100.976 × 99.998 mm. The desk comparison multiplies length by width.
- Both sides use the same smooth cross-sections with an even radius function across the seam. The previous forehead dipped about 3.2 mm at X = −60 near the joint. In the new mesh the height falls only about 0.05 mm over the first 5 mm there. There is no decorative coin recess. A printed joint line can still show.
- The bezel is cut into the shell. At the four samples just outside the glass corners the body sits 2.3–3.7 mm beyond the Y = −55 glass reference. The sampled USB elbow roof and end walls were at least 2.0 and 3.1 mm. The 7 mm insertion envelope cleared the plastic.
- The display glass and four standoffs from the [20260411 Waveshare model](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip) cleared the display half. These checks cover five selected solids. Other board components, moulded connectors, wire bends and battery hardware were outside this check.
- All four M4 shaft and countersunk head envelopes cleared the shell. The checks probe both sides of the steps and the 90° seat. The installed insert grip, heat displacement and tightening force need a physical test.
- The [shared seat check](../Source/check_speakers.py) sweeps a Ø67 mm disc combined with a 64 mm square with 5 mm corner radii from the seam to the gasket plane in both STEPs. The 65 mm relief leaves at least 0.5 mm around the trial corners and about 2.1 mm of plastic to the Ø10 case access. With a 1.5 mm gasket and 33 mm speaker depth, 16.5 mm remains to the seam. The trial outline is an allowance for the squarer ears seen in the Amazon photo. The actual corner radii, terminal shape, holes, setback and suspension need checking on a sample. No supplier STEP was available for SM66.
- The GF0668 and Adafruit installations passed the [hardware checks](../Source/fit_one.py) with less than 0.001 mm³ intersection per test. The maximum sampled radius for the GF0668 was 40.69 mm in the 42 mm well. The adapter radius is 41 mm. The tool checks use straight cylinders. Verify actual heads, driver shafts, solder joints and leads. The amplifier STEP omits the connector block and header.
- The [camera guide](../Renders/One-eye.svg) uses sections of the assembly meshes. The cradle and key passed the STEP travel checks. The compliant pad and actual optical path still need physical checks.
- The [camera loop](Loop.csv) has a minimum sampled centreline distance of 4.85 mm to the printed shell. This leaves about 0.85 mm beyond a nominal 4 mm half-width. The coupler and extension are trial envelopes. Check connector orientation, streaming and twist physically.
- For the [102 mm extension alternative](Camera.md#extension-for-the-kit-camera), run `python Source/check_camera_leads.py` after exporting the assembly meshes. This checks the coupler against the shell STEP, samples three lead lengths against the printed parts and writes [Loop102.csv](Loop102.csv) in assembly coordinates.
- The footprint spans about 114.5 mm in both axes at the bed. A uniform-density calculation for the two shell solids puts their combined centre projection about 53 mm inside the nearest footprint edge. This excludes actual infill distribution, hardware and cable loads. Test the assembled unit for rocking and tipping.

## Camera comparison

The [Waveshare 4.3-inch mechanical files](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3/Resources-And-Documents) omit the camera. A part named `CAMERA` is present in the [3.5-inch kit STEP](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-3.5/Resources-And-Documents). Both boards support an OV5647 and use 15 contacts at 0.5 mm pitch. The exact module supplied with 4.3-inch SKU 33875 remains unconfirmed.

The [wide cradle STL](Print/CradleWide.stl) keeps the 13 × 12.9 × 8 mm outer dimensions, tape lands, shoulder plane and key. Its 10.4 mm pocket and Ø8.4 mm bore provide extra clearance. The 45° flare opens to Ø10 mm. Use the [shim diagram](../Renders/One-shims.svg) to centre the camera. The head is retained by tape and the padded key. The shim calculations assume rigid, flat-sided packages. The assembly tests check the original camera STEP and three nominal square heads, including shim positions. The assembly STEP of the pig continues to contain only the reference cradle.

To reproduce the check, download the [3.5-inch mechanical ZIP](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-3.5/ESP32-P4-WIFI6-Touch-LCD-3.5.zip) and run these commands from the repository root with the [rebuild dependencies](#rebuild).

    python Source/check_eye.py
    python Source/camera_reference.py ESP32-P4-WIFI6-Touch-LCD-3.5.zip

The [comparison script](../Source/camera_reference.py) checks the source revision and writes the isolated camera STEP and render mesh, a four-solid eye assembly for SolidWorks and a seam-down eye sample STL to `.vendor/Camera/`. Keep these files local. Use the [Eye settings](PrusaSlicer/) at 100% for the sample. Print the cradle and key separately. Check the cradle fit before seating the camera and sliding the key.

The [printable sample](Print/Eye.stl) is also available [as a PLA project](PrusaSlicer/Piggy-Eye.3mf) without downloading any supplier data.

The reference part measures 8.50 × 25.50 × 4.52 mm including the flex. With the back at X = −87.75 mm, the lens aligned with the pupil and the flex pointing towards the feet, the camera clears the display, cradle and key in CAD. The flex clears the shell during insertion and the 9 mm slide. These checks distinguish the measured geometry from items still awaiting confirmation.

- The 8.50 mm square head seats at X = −89.82 mm. The 9.10 mm slot provides **0.30 mm per side and above** when centred. The Ø7.2 mm barrel has 0.40 mm radial clearance in the Ø8 mm bore, which flares to Ø9.6 mm at the front. A 45° transition prints with the flared end down. A 6 mm wide recess across both rails makes room for 5 mm tape. The key has a 1.6 mm lead-in radius and flat pressure face. Check centring, image corners and foam compression on the printed assembly.
- [check_eye.py](../Source/check_eye.py) sweeps the carrier, uncompressed pad up to 2.5 mm plus up to 0.1 mm tape, populated flex, 15 × 13 × 4.4 mm coupler and the start of the extension through both movements. It checks the key channel and the nominal compressed pad space. It cannot predict foam force, latch access or ribbon bending.
- The flex tip reaches Z = 7.147 mm, 3.853 mm into the nominal coupler envelope from its upper edge. The coupler represents the outside of a proposed part. Its socket and latch have no verified geometry. Check insertion depth, contact side and streaming with the real extension. The CAD comparison excludes the coupler, pad and extension.

## Rebuild

Run from the repository root with Python 3.12, the packages in [requirements.txt](../requirements.txt) and SolidCraft CLI 0.61. To reproduce the CAD, the generator reads [design.json](design.json). Work in a fresh directory so SolidCraft can create both files.

    work=$(mktemp -d)
    python Source/solidcraft_build.py --save "$work/Piggy.sc" --cache > "$work/build.json"
    solidcraft-cli run "$work/build.json" --out "$work/Piggy.step"
    python Source/solidcraft_build.py --pupil --save "$work/Pupil.sc" --cache > "$work/pupil.json"
    solidcraft-cli run "$work/pupil.json" --out "$work/Pupil.step"
    python Source/solidcraft_build.py --wide-cradle --save "$work/CradleWide.sc" --cache > "$work/wide.json"
    solidcraft-cli run "$work/wide.json" --out "$work/CradleWide.step"

Review each native document and its matching STEP together. To adopt a change, copy the corresponding pair into `One/` and update the generating code or parameters in the same commit. To verify the checked-in model, skip generation and start here.

### Meshes and print projects

Run the following from the repository root. The export reads [Piggy.sc](Piggy.sc) and writes the six individual print meshes under `One/Print/` and eight assembly meshes under `.vendor/One/`. The panel trial script exports the two trays together. The four trial cutters use [Piggy.step](Piggy.step). PrusaSlicer 2.9.4 uses [PLA.ini](../Source/PLA.ini) as the base profile. [prusa.py](../Source/prusa.py) applies the per-part settings listed in the [print guide](PrusaSlicer/).

    work=$(mktemp -d)
    python Source/export_one.py > "$work/export.json"
    solidcraft-cli run "$work/export.json" --in One/Piggy.sc --results
    python Source/export_one.py --wide-cradle > "$work/export-wide.json"
    solidcraft-cli run "$work/export-wide.json" --in One/CradleWide.sc --results
    python Source/export_one.py --pupil > "$work/export-pupil.json"
    solidcraft-cli run "$work/export-pupil.json" --in One/Pupil.sc --results
    python Source/check_pupil.py
    python Source/check_one.py
    python Source/check_speakers.py
    python Source/check_camera_leads.py
    python Source/check_eye.py
    python Source/eye_guide.py
    python Source/eye_trial.py
    python Source/panel_trial.py
    python Source/check_panel.py
    python Source/amp_trial.py
    python Source/seat_trial.py
    python Source/joint_trial.py
    mkdir -p /tmp/piggy-slices
    python Source/prusa.py --slice-dir /tmp/piggy-slices
    python Source/support_report.py /tmp/piggy-slices/{Back,Display}.gcode

For the [support comparison](PrusaSlicer/#support-comparison), slice each main project again with `--support-material-spacing 4` and run [support_report.py](../Source/support_report.py) on both sets. The comparison predates the internal speaker engraving. Do not use the PLA calculation for other materials without updating filament density.

### Hardware and renders

For hardware tests, obtain the [66 mm driver](https://www.sameskydevices.com/product/resource/3dmodel/gf0668), [40 mm driver](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm), [amplifier](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) and [Waveshare 20260411 board](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip) STEP files locally. Substitute their actual paths below. Keep supplier geometry outside the public repository.

    python Source/board.py Waveshare.stp
    python Source/check_camera_leads.py --board
    python Source/fit_one.py GF0668.step 3968.step 3006.step Waveshare.stp

For the [amplifier pocket](../BUILD.md#amplifier-mount), download the [Ruthex insert STEP](https://cdn.shopify.com/s/files/1/0567/7019/9760/files/ruthex_RX-M2x4.step?v=1621264078). Run the following before rendering either model. It also exports the two local hardware meshes for the interior views.

    python Source/check_amplifier.py --board 3006.step --insert ruthex_RX-M2x4.step

Download the standard [Ruthex M3 × 5.7 STEP](https://cdn.shopify.com/s/files/1/0567/7019/9760/files/ruthex_RX-M3x5_7.stp?v=1621261355) for the speaker. This check verifies its envelope and exports the local M3 mesh used by the exploded and inside views.

    python Source/check_speakers.py --insert ruthex_RX-M3x5_7.stp

The two amplifier mounting holes are 12.7 mm apart. Each Ø6.4 mm post rises 3.2 mm above the pocket floor. The Ø3.2 mm bore extends 5.6 mm from the seat. With a 1.57 mm PCB, a 6 mm screw reaches 4.43 mm into the bore, leaving 1.17 mm to the bottom. The [check](../Source/check_amplifier.py) uses the supplier PCB, an 8 × 8 × 12 mm terminal gauge, a 12 mm pin-row envelope and a 9 mm straight speaker lead exit. The board model omits the terminal. Test the [sample](PrusaSlicer/Piggy-Amp.3mf) before fitting hardware.

The board script prepares the Waveshare materials. The fit check exports both drivers and the amplifier in assembly coordinates. Run both commands and the mesh export above before rendering. The exploded and optic views also require the [reference extraction](#camera-comparison) for the local camera mesh. For the social preview and exploded diagram, generate the local [bolt meshes](Bolt/#rebuild) first. The feature view also needs the LED back mesh and extracted reference camera. Use a separate Python environment with `bpy==4.5.3` and Space Grotesk Medium and Bold in `/usr/share/fonts/truetype/space-grotesk/`. Adjust the font path in [studio.py](../Source/studio.py) on other platforms.

    python Source/studio.py amp 1250 4
    python Source/studio.py adapter 2000 5
    python Source/studio.py front 1770 8
    python Source/studio.py pupils 1000 5
    python Source/studio.py optic 1000 5
    python Source/studio.py family 2000 8
    python Source/studio.py social 1280 6
    python Source/studio.py feature 1840 10
    python Source/studio.py back 1770 10
    python Source/studio.py assembly 2400 8
    python Source/studio.py inside 2048 6
    python Source/studio.py speakers 2048 8
    python Source/studio.py beds 1420 6
    python Source/studio.py led-beds 1640 7
    python Source/studio.py led 1380 8
    python Source/studio.py connected 1230 7
    python Source/studio.py bolt 1600 9
    python Source/studio.py plain 1600 7

The [raised-bolt print preview](../Renders/One-led-beds.png) reads the meshes and placements from the display and seven-part LED 3MF projects. The LED and inside views use [BackBolt.stl](LED/Print/BackBolt.stl) in assembly orientation. The banner and display icon use the [same outline](../Source/flash.py) as the two-colour inlays.

The [social preview](../Renders/One-social.png) and README image need the [Piglet render assets](../Piglet/#rebuild) as well. Both use the same camera-facing lettering from [social.py](../Source/social.py). When the design changes, render the 1280 × 640 PNG and upload it under **Settings → Social preview** on GitHub. Keep it under 1 MB.

To refresh the embedded 3MF previews with the current STLs, render the thumbnails in the Blender Python environment. Pass the same folder to the PrusaSlicer export using the build environment. Omitting `--images` keeps the existing previews.

    mkdir -p /tmp/piggy-previews
    PIGGY_THUMBNAILS=/tmp/piggy-previews python Source/studio.py beds 600 3
    python Source/prusa.py --images /tmp/piggy-previews --slice-dir /tmp/piggy-slices
