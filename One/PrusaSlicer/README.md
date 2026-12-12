# PrusaSlicer · 0.4 mm hardened nozzle · PLA

Open each 3MF **as a project** to load the settings. Verify your printer and material before slicing. These were sliced in PrusaSlicer 2.9.4 for an Original Prusa i3 MK3S or MK3S+ with a 250 × 210 mm bed. Use 100% scale.

[![Display and back, both seam down](../../Renders/One-beds.png)](../../Renders/One-beds.png)

| Project | When to print | PLA | Normal mode |
|---|---|---:|---:|
| [Joint](Piggy-Joint.3mf) | Test one M4 × 50 screw and one brass insert | 15.2 g | 1 h 30 min |
| [Seat](Piggy-Seat.3mf) | Test either speaker and the four pilot holes | 19.1 g | 1 h 22 min |
| [Trial](Piggy-Trial.3mf) | Test the USB elbow and split silicone grip | 26.0 g | 2 h 00 min |
| [Display](Piggy-Display.3mf) | All builds | 244.9 g | 14 h 18 min |
| [Back](Piggy-Back.3mf) | All builds, includes the grille | 288.1 g | 16 h 04 min |
| [Adapter](Piggy-Adapter.3mf) | 40 mm speaker only | 14.0 g | 53 min |
| [Strap](Piggy-Strap.3mf) | 40 mm speaker only | 4.2 g | 36 min |
| [Cradle](Piggy-Cradle.3mf) | Camera only | 0.9 g | 9 min |
| [Key](Piggy-Key.3mf) | Camera only | 3.0 g | 16 min |

The two main shells take about **533 g and 30 h 22 min** including supports. Slicer estimates can vary by a few minutes. Each row is rounded independently. Allow extra for trials. The projects retain the original Generic PLA temperatures of 215 °C on layer one, then 210 °C, on a 60 °C bed. Use 1.75 mm PLA, 0.20 mm layers, and 10% grid infill. Display, Back, Joint and Trial use three perimeters for reinforcement around the fasteners and cable pockets. The other projects use two. The nozzle material is recorded in the project notes. Check actual flow with your nozzle and filament.

Both shells and the USB trial use build-plate-only snug supports, 35° threshold, 4 mm spacing and 0.2 mm contact distance. The slicer toolpaths suggest roughly 12.5 g of supports under the display half and 33 g under the back. Check the camera bay, elbow, speaker shoulder and underside of the grille in preview. Remove material through the open seam and clear the vents. The USB trial uses about 2.1 g of supports to address a floating bridge anchor warning. Clear the sleeve pockets and outlet before trial assembly. The other small projects slice without supports. The USB and joint trials each use a 4 mm brim. Remove the brim before testing the fit.

The [joint test](../../BUILD.md#shell-inserts) reproduces both halves of a complete screw path. Print with the same PLA and settings as the shells. Use the short piece for the heat-set insert and feed the screw through the tall piece.

The seat sample prints on its flat cut face. The resulting ring is a fit gauge and stays out of the finished build. Test grip again on the final part. Layer direction, support cleanup and actual hardware can affect the fit.

[Assembly and screw lengths](../../BUILD.md) · [Bill of materials](../../BOM.md) · [Rebuild the projects](../#meshes-and-print-projects)
