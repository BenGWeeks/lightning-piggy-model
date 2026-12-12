# Classic 66 · PLA projects

**Open the [USB trial](Classic-66-Trial.3mf) as a project in PrusaSlicer first.** Importing just the geometry loses the settings. Each project uses an Original Prusa i3 MK3S or MK3S+ with a 250 × 210 mm bed and a 0.4 mm hardened nozzle. Check the printer and material on screen before slicing. These files have been sliced digitally. A physical test is still needed.

[![The display and back on their seams, with the grille face down on a third bed](../../Renders/B-plates66.png)](../../Renders/B-plates66.png)

| Project | Bed face | PLA | Normal mode estimate |
|---|---|---:|---:|
| [USB trial](Classic-66-Trial.3mf) | Two small seam sections | 21.12 g | 1 h 37 min |
| [01 Display](Classic-66-Display.3mf) | Flat centre seam | 235.14 g | 12 h 08 min |
| [02 Back](Classic-66-Back.3mf) | Flat centre seam | 266.34 g | 12 h 03 min |
| [03 Grille](Classic-66-Grille.3mf) | Lightning bolt facing the bed | 18.53 g | 1 h 34 min |

PrusaSlicer 2.9.4 estimated **520 g and 25 h 44 min** for the three finished pieces, excluding the trial. Times are rounded independently. Allow extra filament for tests. All files use 100% scale.

## Settings and first checks

The original Piggy Generic PLA profile supplies the temperatures and extrusion settings. The new projects have support generation switched off. The hardened nozzle is recorded in the project notes. The printer checks the diameter. Check flow with your specific nozzle and PLA before committing to a shell.

| Setting | Value |
|---|---|
| Filament | Generic PLA, 1.75 mm |
| Nozzle temperature | 215 °C on the first layer, then 210 °C |
| Bed | 60 °C |
| Layers and walls | 0.20 mm throughout, two perimeters |
| Infill | 10% grid |
| Supports and brim | Off |

1. Print the trial. The taller piece contains the elbow pocket. Inspect its 9 mm bridge for droop and check that the plug can slide into place. Lay the unplugged cable in the groove, align the outer curves and hold the seam faces together. Check for pinching and strain at the moulding. The sample omits the board. It tests the route and clearance, and provides no cable clamp.
2. Try the [speaker seat sample](../../Rear-66/Well-test.stl) with the grille, screws, pads and actual speaker. Check pilot grip, terminal clearance and compression on the fixed rim. Check the [display mount gauge](../../Fit-tests/Display-mounts.stl) against the four standoffs.
3. Review the preview around the USB roof, eye and nostril recesses, mounting shoulders and grille screw recesses. If a bridge sags, adjust the bridge settings or paint local supports where you can remove them. Keep mating faces clean. Recheck the sample before printing the shells.
4. Follow the [66 mm assembly sequence](../../Rear-66/#print-and-assemble). Route the lead and check screwdriver access before closing the seam. The board screws go into its threaded standoffs. The shell and grille use thread-forming screws. The pilots are sized for the screws and would need redesign for heat-set inserts.

## Updating the projects

Export the three [native bodies](../) on their marked print faces. For the trial, export the assembly to Classic-66.step at its original origin. The [trial generator](../../Source/usb_trial.py) crops the stock cable region. Check its clipping box after moving the port. Run the following from the project root in the CAD environment.

    python Source/usb_trial.py
    mkdir -p /tmp/piggy-slices
    python Source/prusa.py --slice-dir /tmp/piggy-slices

The [project generator](../../Source/prusa.py) reuses the distributed display project's profile and preserves the thumbnails unless given a new thumbnail directory. It opens each new 3MF directly in PrusaSlicer for the optional test slice. G-code stays local.
