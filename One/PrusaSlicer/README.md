# PrusaSlicer · 0.4 mm hardened nozzle · PLA

Open each 3MF **as a project** to load the settings. Verify your printer and material before slicing. These were sliced in PrusaSlicer 2.9.4 for an Original Prusa i3 MK3S or MK3S+ with a 250 × 210 mm bed. Use 100% scale.

[![Display and back, both seam down](../../Renders/One-beds.png)](../../Renders/One-beds.png)

| Project | When to print | PLA | Normal mode |
|---|---|---:|---:|
| [Joint](Piggy-Joint.3mf) | Test one M4 × 50 screw and one brass insert | 15.2 g | 1 h 30 min |
| [Seat](Piggy-Seat.3mf) | Test either speaker and the four pilot holes | 19.1 g | 1 h 22 min |
| [Trial](Piggy-Trial.3mf) | Test the USB elbow and split cable exit | 19.5 g | 1 h 35 min |
| [Display](Piggy-Display.3mf) | All builds | 244.7 g | 14 h 16 min |
| [Back](Piggy-Back.3mf) | All builds, includes the grille | 287.8 g | 16 h 00 min |
| [Adapter](Piggy-Adapter.3mf) | 40 mm speaker only | 14.0 g | 53 min |
| [Strap](Piggy-Strap.3mf) | 40 mm speaker only | 4.2 g | 36 min |
| [Cradle](Piggy-Cradle.3mf) | Camera only | 0.9 g | 9 min |
| [Key](Piggy-Key.3mf) | Camera only | 3.0 g | 16 min |

The two main shells take about **532 g and 30 h 16 min** including supports. Estimates are rounded independently. Allow extra for trials. The projects retain the original Generic PLA temperatures of 215 °C on layer one, then 210 °C, on a 60 °C bed. Use 1.75 mm PLA, 0.20 mm layers, and 10% grid infill. Display, Back and Joint use three perimeters for reinforcement around the fasteners. The other projects use two. The nozzle material is recorded in the project notes. Check actual flow with your nozzle and filament.

Both shells use build-plate-only snug supports, 35° threshold, 4 mm spacing and 0.2 mm contact distance. The slicer toolpaths suggest roughly 12.5 g of supports under the display half and 33 g under the back. Check the camera bay, elbow, speaker shoulder and underside of the grille in preview. Remove material through the open seam and clear the vents. The small projects slice without supports. The USB and joint trials each use a 4 mm brim. Remove the brim before testing the fit.

The [joint test](../../BUILD.md#shell-inserts) reproduces both halves of a complete screw path. Print with the same PLA and settings as the shells. Use the short piece for the heat-set insert and feed the screw through the tall piece.

The seat sample prints on its flat cut face. The resulting ring is a fit gauge and stays out of the finished build. Test grip again on the final part. Layer direction, support cleanup and actual hardware can affect the fit.

[Assembly and screw lengths](../../BUILD.md) · [Bill of materials](../../BOM.md) · [CAD and checks](../)
