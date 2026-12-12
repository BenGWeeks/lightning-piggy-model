> Earlier design. Use [the shared shell](../One/) for the integral grille and camera-ready eye.

# Lightning Piggy in SolidCraft

**Open [Classic-66.sc](Classic-66.sc)** in SolidCraft 0.61. This is the 66 mm rear speaker design with the 4.3-inch display opening. The three printed parts share one coordinate system in millimetres. The file includes a model cache for quicker opening. The other five files store the feature history and rebuild on opening, so they are much smaller.

| Display side | Back |
|:--:|:--:|
| [![Display opening and integral mounting ribs](Display.png)](Display.png) | [![Rear grille and screw holes](Back.png)](Back.png) |

Both pictures are SolidCraft snapshots of the printable parts. The electronics, cables, pads and screws are shown separately in the [assembly guide](../Rear-66/). The manufacturer files stay local.

## Choose a design

| File | Speaker arrangement | Printed bodies |
|---|---|---|
| [Classic-66.sc](Classic-66.sc) | [Same Sky GF0668](../Rear-66/) on the board amplifier | Display, Back, Grille |
| [Classic-66-Camera.sc](Classic-66-Camera.sc) | Same rear speaker with the [experimental camera eye](../Camera/) | Display, Back, Grille, Cradle, Key |
| [Classic-40.sc](Classic-40.sc) | [Adafruit 3968 with separate amplifier mounts](../Rear-40/) | Display, Back, Grille |
| [Pocket.sc](Pocket.sc) | 28 mm nose | Display, Back |
| [Classic.sc](Classic.sc) | 28 mm nose | Display, Back |
| [Plump.sc](Plump.sc) | 28 mm nose | Display, Back |

All designs have a native SolidCraft timeline with editable section sketches, lofts, fillets, booleans and cuts. The half with the screen is called **Display**. **Back** starts as its mirror before either side gets its own openings. The rear-speaker files omit the nose chamber and wiring channel. Both nostrils are blind recesses. A single sketch cuts the matching cable grooves across both halves. Use the [bill of materials](../Previous-BOM.md) for the matching hardware.

## Edit the model

Save a working copy, then use **Parameters** to change a dimension. Use the saved **Display side** and **Back** views. Turn on the sketches folder to inspect a section. Hide the grille to work on the speaker pocket. The named **Lightning mark** sketch controls the bolt outline.

| Parameter | Classic 66 default | Effect |
|---|---:|---|
| GlassWidth / GlassHeight | 114.4 / 66.8 mm | Glass seat and both edges of the flared bezel |
| MountPitchX / MountPitchZ | 92 / 50 mm | Standoff spacing, shared by the four ribs, bosses and tool bores |
| Depth / Plate | 69 / 4.4 mm | Half-depth and grille thickness. The driver seat and grille features follow the underside of the plate |
| GlassGap | 0.5 mm | Clearance on each side of the glass |
| Recess | 7.5 mm | Screen inset, also locates the mounts and plug recess |
| MountHole | 3.1 mm | Diameter of each screen screw passage |
| DriverBore | 7 mm | Diameter of the tool access holes |
| MountWeb | 3 mm | Thickness under the display screw heads |
| TailRadius | 2.65 mm | Clear radius within the exit. Round sides meet 45° roofs |
| USBTravel | 7 mm | Additional plug insertion space |
| CoverGap | 0.35 mm | Radial clearance around the grille |
| FixingPitch | 52.2 mm | Grille and speaker hole spacing on each axis |
| SlotWidth / SlotPitch | 2.2 / 3.8 mm | Grille vent width and spacing |
| LengthRadius / HeightRadius | 104 / 73 mm | Half-dimensions of the body before the nose, feet and ears |

Use the separate files for a different size or speaker. The camera seat, PCB opening, connector position, cable bend and driver dimensions are hardware-specific. A change to the glass or screw pitch alone cannot adapt the whole model to a new board. The terminal relief and bolt artwork have free sketch coordinates. Recheck clearances and slice a test piece after changes.

## Print the 66 mm Classic

Start with the [PrusaSlicer projects and USB trial](PrusaSlicer/). The [aligned STEP for SolidWorks](Classic-66.step) and the three main STLs come from the same SolidCraft design. The [trial STL](Print/Trial.stl) contains two cropped sections for fit testing.

[![Print orientations on 250 × 210 mm beds](../Renders/B-plates66.png)](PrusaSlicer/)

Use one each of [Display.stl](Print/Display.stl), [Back.stl](Print/Back.stl) and [Grille.stl](Print/Grille.stl). These were exported from the native document at its default dimensions. Print the halves seam down and the grille outside face down. The [speaker well sample](../Rear-66/Well-test.stl) and [display gauge](../Fit-tests/Display-mounts.stl) are useful for the stock hardware dimensions. The standard [assembly instructions](../Previous-BUILD.md) and [speaker instructions](../Rear-66/) cover the build.

For a new export, choose the individual body and use its marked print face. Each STL is centred independently. Use the native file or a STEP assembly for part alignment. Inspect narrow triangles and short bridges in your slicer. Physical testing is still needed.

## Regenerate and check

Opening the supplied designs only requires SolidCraft. To regenerate one from the repository, use the [CAD Python environment](../Previous-BUILD.md#files-and-checks) and SolidCraft CLI 0.61. Run these commands in the project root with unused output paths.

    python Source/solidcraft_build.py B 66 --save my-classic.sc --cache > my-classic.json
    solidcraft-cli run my-classic.json --out my-classic.step
    python Source/solidcraft_check.py --all

The size argument is A, B or C. Use the variant `standard` for the nose speaker, or `40`, `66` or `camera66` with B. Omit `--cache` for a smaller native file. The last command verifies the distributed files. The optional `--cli` argument specifies the path to the SolidCraft executable.

The [generator](../Source/solidcraft_build.py) samples the untrimmed outer surface in each original Display.step to place the native section sketches. The saved designs have no external geometry dependency. Their loft is a close reconstruction. The original [STEP and STL files](../P4/) remain available for the earlier shape. See [validation results](../Checks/SolidCraft.md) for tolerances and limits.


## Update the images

In SolidCraft export Display, Back and Grille separately to `.vendor/Classic-66/` as STLs **in assembly coordinates**, with print-face alignment off. Keep the print-face exports in `SolidCraft/Print/`. Prepare the [Waveshare meshes](../Previous-BUILD.md#studio-renders) and [GF0668 mesh](../Rear-66/#fit-evidence-and-solidworks) locally. Run the studio commands in the Blender Python environment. The preview colours, painted eyes and screen graphics are illustrative.

    python Source/studio.py B sunrise66 1680 10
    python Source/studio.py B coral66 1680 10
    python Source/studio.py B parts66 2160 8
    python Source/studio.py B plates66 2070 7
    mkdir -p /tmp/piggy-thumbs
    PIGGY_THUMBNAILS=/tmp/piggy-thumbs python Source/studio.py B plates66 600 4

Pass `--images /tmp/piggy-thumbs` to [the project generator](PrusaSlicer/#updating-the-projects) when refreshing the thumbnails.
