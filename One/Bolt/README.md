# Yellow forehead bolt

[![Two-colour print shown with the integrated display and curled pink cable](../../Renders/One-bolt.png)](../../Renders/One-bolt.png)

The [mascot’s forehead mark](https://lightningpiggy.com/images/mascot-head.png) wraps around the crown. Each half contains a pink shell and a flush yellow region. The bolt is approximately 30 × 36 mm on the sketch plane, with 1.4 mm colour depth along the projection direction. The tips are slightly blunted for a 0.4 mm nozzle. There are no extra assembly parts.

## Choose one pair

- **MK3S or MK3S+ with MMU3** · Open [Display.3mf](Display.3mf) and [Back.3mf](Back.3mf) separately as projects. Print both seam down, at 100%. Use pink PLA in slot 1 and yellow PLA in slot 2. Leave slots 3–5 unused. Check the printer preset, PLA temperatures, wipe tower and purge amounts before printing. The test used 140 mm³ per switch. Tune to the actual filaments, particularly pink into yellow.
- **Another multi-colour printer** · Import [DisplayPink.stl](DisplayPink.stl) with [DisplayYellow.stl](DisplayYellow.stl) as one object with two parts. Repeat with [BackPink.stl](BackPink.stl) and [BackYellow.stl](BackYellow.stl). Keep the shared origin and assign the colours in your printer profile. Moving the two parts independently will break their alignment.
- **[Single colour](../../Renders/One-plain.png)** · Use the [original unbroken shell projects](../PrusaSlicer/). The pink parts here have spaces for the yellow material.

These files replace the stock Display and Back only. Use the original [small parts](../PrusaSlicer/) and [assembly guide](../../BUILD.md). The experimental [Pi Mini modified display](../PiMini/) has a different internal pocket. This colour split uses the stock eye bay.

## Slicer checks

PrusaSlicer 2.9.4, MK3S+ MMU3, 0.4 mm nozzle, 0.20 mm PLA, three walls, 10% infill. Estimates include supports and purging.

| Half | Pink | Yellow | Tool changes | Normal mode |
|---|---:|---:|---:|---:|
| Display | 248.17 g | 9.62 g | 74 | 16 h 11 min |
| Back | 283.55 g | 11.14 g | 74 | 17 h 48 min |

Both plates sliced with two active tools. The yellow model paths ran from the first layer to 14.8 mm. The 65 mm wipe tower including its brim stayed behind the part on the 250 × 210 mm bed. Together the towers account for about 29 g of PLA. No physical print or colour bleed test has been performed.

## CAD and rebuild

Import [Display.step](Display.step) and [Back.step](Back.step) in SolidWorks at the original assembly origin. Each contains two solids. Assign pink to the large body and yellow to the small one. The editable [SolidCraft master](../Piggy.sc) retains the single-colour bodies. [forehead.py](../../Source/forehead.py) cuts the two regions from its exported STEP and checks that the halves meet. Edit the outline and depth there.

From the repository root, use the [CAD environment](../README.md#rebuild) for the first and last commands. For the optional rendering commands use the [Blender environment and local assets](../README.md#hardware-and-renders). Substitute the path to PrusaSlicer's PrusaResearch.ini for the installed version.

    python Source/forehead.py
    python Source/studio.py plain 1200 16
    python Source/studio.py bolt 1800 28
    PIGGY_THUMBNAILS="$PWD/.vendor/Bolt" python Source/studio.py bolt 256 8
    python Source/bolt_project.py /path/to/PrusaResearch.ini
