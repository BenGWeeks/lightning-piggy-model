# One shared enclosure

[SolidCraft 0.61](Piggy.sc) · [STEP for SolidWorks](Piggy.step) · [Print STLs](Print/) · [PLA projects](PrusaSlicer/) · [Build guide](../BUILD.md)

The native document and STEP assembly contain six solids at a common origin. Print **Display** and **Back** once. Hide **Adapter** and **Strap** for the 66 mm speaker. Hide **Cradle** and **Key** without the camera. The plastic parts contain no supplier models. The STEP file imports as solids with no SolidWorks feature history.

[![Two speaker installations seen from the centre seam](../Renders/One-speakers.png)](../BUILD.md#speaker-installation)

## Change a dimension

Open a copy of Piggy.sc. Use Parameters for dimensions and the Display side and Back views for orientation. The timeline has 119 entries and 42 user parameters. Distances are millimetres.

| Change | Parameters and dependencies |
|---|---|
| Body | LengthRadius 99, HeightRadius 68, Depth 64. The eye location is fixed to the camera holder. The original sole curves use FootScale 26. |
| Screen | GlassWidth 114.4, GlassHeight 66.8, GlassGap 0.5 and Recess 7. The bezel follows the glass. The PCB opening and plug shape are board-specific. |
| Display mounting | MountPitchX 92 and MountPitchZ 50 drive all four holes, ribs and driver clearances. |
| USB grip | GripLength 8.6 along the cable, GripWidth 9.5 across it and GripDepth 3.8 per half. TailRadius 2.65 sets half the outlet width. Keep a shoulder between the pocket and the outlet. |
| Case | BoltSpan 70, BoltDrop 37. Four screws are spread above and below the speaker. |
| Display side of joint | InsertBore 5.8, InsertDepth 6, TipBore 4.5 and TipDepth 20. Both depths start at the seam. |
| Back side of joint | ShellClearance 4.75, HeadDiameter 8, HeadPlane 40 and ToolDiameter 10. The 90° countersink follows the two diameters. |
| Speaker | WellRadius 42, FixingPitch 52.2 and GrilleWeb 4.5. Pilot 1.3 sets the radius of the four internal speaker pilots shared with the adapter. Its outside diameter, the pocket for the small driver and the strap are specific to this hardware. |
| Vents | SlotWidth 2.45 and SlotPitch 4.05. The Lightning grille sketch leaves the bolt in the wall. Check the webs after changing either value. |

Recheck all purchased parts and cable paths after edits. The camera holder, coupler bay, amplifier, USB relief and trial cuts use the stock hardware coordinates.

## Shell joint geometry

[![Screw passages on the back and installed brass inserts on the display half](../Renders/One-inside.png)](../BUILD.md#shell-inserts)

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

## Tail grip

The [sleeve](../BUILD.md#usb-c-strain-relief) sits in the straight run from X = 87 to 95.6 mm. A nominal 8 mm cut rests against the outward shoulder with 0.6 mm spare at the bend end. The 7.6 mm closed jaw spacing around a Ø4.2 jacket leaves 1.7 mm per side for a 2 mm silicone wall. That gives **0.3 mm nominal squeeze per side** across most of the sleeve. The bend relief adds about 0.09 mm on the display side at the inner end. The three sampled sections of the retaining shoulder on each half were at least 2.89 mm thick. Reduce GripDepth to increase squeeze or increase it to reduce squeeze. If the cable diameter changes, check the entire path and confirm that the outlet still retains the sleeve.

The [STEP check](../Source/fit_one.py) approximates the sleeve by an ellipse with the same cross-sectional area as the tube plus the cable. It checks that the envelope fits and hits the retaining shoulder when translated 1 mm outwards. This geometric check cannot determine grip, compression set or a rated pull force. Recheck with the [actual lead and test pieces](PrusaSlicer/Piggy-Trial.3mf).

## Verification

- SolidCraft evaluated the native timeline without warnings or imported base features. All six bodies stayed closed. Open Cascade read back six valid solids. Each main STL is watertight, on the bed and within 0.2% of the CAD volume.
- Both sides use the same smooth cross-sections with an even radius function across the seam. The previous forehead dipped about 3.2 mm at X = −60 near the joint. In the new mesh the height falls only about 0.05 mm over the first 5 mm there. There is no decorative coin recess. A printed joint line can still show.
- The bezel is cut into the shell. At the four samples just outside the glass corners the body sits 2.3–3.7 mm beyond the Y = −55 glass reference. The sampled USB elbow roof and end walls were at least 2.0 and 3.1 mm. The 7 mm insertion envelope and 4.2 mm lead cleared the plastic.
- The display glass and four standoffs from the [20260411 Waveshare model](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip) cleared the display half. These checks cover five selected solids. Other board components, moulded connectors, wire bends and battery hardware were outside this check.
- All four M4 shaft and countersunk head envelopes cleared the shell. The checks probe both sides of the steps and the 90° seat. The installed insert grip, heat displacement and tightening force need a physical test.
- Both speaker installations passed the [hardware checks](../Source/fit_one.py) with less than 0.001 mm³ intersection per test. The maximum sampled radius for the GF0668 was 40.69 mm in the 42 mm well. The adapter radius is 41 mm. The tool checks use straight cylinders. Verify actual heads, driver shafts, solder joints and leads. The amplifier STEP omits the connector block and header.
- The [camera guide](../Renders/One-eye.svg) uses sections of the assembly meshes. The cradle and key passed the STEP travel checks. The compliant pad and actual optical path still need physical checks.
- The [camera loop](Loop.csv) has a minimum sampled centreline distance of 4.85 mm to the printed shell. This leaves about 0.85 mm beyond a nominal 4 mm half-width. The camera and coupler are trial envelopes. Check connector orientation, streaming and twist physically.
- The footprint spans about 114.5 mm in both axes at the bed. A uniform-density calculation for the two shell solids puts their combined centre projection about 53 mm inside the nearest footprint edge. This excludes actual infill distribution, hardware and cable loads. Test the assembled unit for rocking and tipping.

## Rebuild

Run from the repository root with Python 3.12, the packages in [requirements.txt](../requirements.txt) and SolidCraft CLI 0.61. Use new output paths when changing the CAD. The generator's B argument selects the shared feature code. The one variant reads [design.json](design.json) and constructs its own contours directly.

    python Source/solidcraft_build.py B one --save test.sc --cache > test.json
    solidcraft-cli run test.json --out test.step

The following updates the distributed print meshes and local meshes in assembly coordinates from the saved design. Keep Piggy.step in sync when changing the native file.

    python Source/export_one.py > export.json
    solidcraft-cli run export.json --in One/Piggy.sc --results
    python Source/check_one.py
    python Source/check_eye.py
    python Source/eye_guide.py
    python Source/usb_trial.py --one
    python Source/seat_trial.py
    python Source/joint_trial.py
    mkdir -p /tmp/piggy-slices
    python Source/prusa.py --one --slice-dir /tmp/piggy-slices

For hardware tests, obtain the [66 mm driver](https://www.sameskydevices.com/product/resource/3dmodel/gf0668), [40 mm driver](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm), [amplifier](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) and board STEP files locally. Keep supplier geometry outside the public repository.

    python Source/fit_one.py GF0668.step 3968.step 3006.step Waveshare.stp

The studio uses the local [vendor meshes](../Previous-BUILD.md#studio-renders) and the two speaker meshes generated by [grille.py](../Source/grille.py) with the corresponding supplier files. The fit check prepares the local amplifier. With Blender Python 4.5.3 and Space Grotesk installed, run the following commands.

    python Source/studio.py B front 1770 10
    python Source/studio.py B back 1770 10
    python Source/studio.py B assembly 2400 7
    python Source/studio.py B inside 2400 8
    python Source/studio.py B speakers 2048 8
    python Source/studio.py B beds 1420 6

To refresh the embedded 3MF previews with the current STLs, render the thumbnails in the Blender Python environment. Pass the same folder to the PrusaSlicer export using the build environment. Omitting `--images` keeps the existing previews.

    mkdir -p /tmp/piggy-previews
    PIGGY_THUMBNAILS=/tmp/piggy-previews python Source/studio.py B beds 600 3
    python Source/prusa.py --one --images /tmp/piggy-previews --slice-dir /tmp/piggy-slices
