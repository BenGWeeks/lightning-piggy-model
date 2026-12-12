# PrusaSlicer · 0.4 mm hardened nozzle · PLA

For matching yellow forehead and grille bolts, replace just the two shell projects below with the [two-colour projects](../Bolt/). The standard projects here are for a single filament.

Open each 3MF **as a project** to load the settings. Verify your printer and material before slicing. These were sliced in PrusaSlicer 2.9.4 for an Original Prusa i3 MK3S or MK3S+ with a 250 × 210 mm bed. Use 100% scale.

[![Display and back, both seam down](../../Renders/One-beds.png)](../../Renders/One-beds.png)

| Project | When to print | PLA | Normal mode |
|---|---|---:|---:|
| [Joint](Piggy-Joint.3mf) | Test one M4 × 50 screw and one brass insert | 15.0 g | 1 h 28 min |
| [Seat](Piggy-Seat.3mf) | Test any speaker option and the four pilot holes | 20.2 g | 1 h 24 min |
| [Trial](Piggy-Trial.3mf) | Test the USB elbow and split silicone grip | 26.0 g | 2 h 00 min |
| [Eye](Piggy-Eye.3mf) | Optional fit test for the camera channel and key | 20.1 g | 1 h 36 min |
| [Display](Piggy-Display.3mf) | Single colour | 233.8 g | 13 h 03 min |
| [Back](Piggy-Back.3mf) | Single colour, includes the grille | 280.3 g | 15 h 40 min |
| [Adapter](Piggy-Adapter.3mf) | 40 mm speaker only | 14.1 g | 55 min |
| [Strap](Piggy-Strap.3mf) | 40 mm speaker only | 4.2 g | 37 min |
| [Pupil](Piggy-Pupil.3mf) | One black insert, flat face down. Duplicate for two eyes without a camera. | 0.35 g | 3 min |
| [Cradle](Piggy-Cradle.3mf) | OV REF for the 8.5 mm reference head | 0.8 g | 9 min |
| [CradleWide](Piggy-CradleWide.3mf) | OV ADJ alternative with shims | 0.74 g | 8 min |
| [Key](Piggy-Key.3mf) | Camera only | 3.0 g | 15 min |

The two main shells take about **514 g and 28 h 43 min** including supports. Slicer estimates can vary by a few minutes. Each row is rounded independently. Allow extra for trials. The projects retain the original Generic PLA temperatures of 215 °C on layer one, then 210 °C, on a 60 °C bed. Use 1.75 mm PLA, 0.20 mm layers, and 10% grid infill. Display, Back, Joint, Trial and Eye use three perimeters for reinforcement around the fasteners and cable pockets. The other projects use two. The nozzle material is recorded in the project notes. Check actual flow with your nozzle and filament.

Both shells use build-plate-only snug supports at 35°, 6 mm spacing, two interface layers and 0.2 mm contact distance. The USB and eye samples retain 4 mm spacing. Print one [camera cradle](../../BUILD.md#choose-the-cradle) and the common key without supports. Use the flared opening on the bed for the cradle and the broad flat rear face for the key. Check the camera bay, elbow, speaker shoulder and underside of the grille in preview. Remove material through the open seam and clear the vents. The USB trial uses about 2.1 g of supports to address a floating bridge anchor warning. Clear the sleeve pockets and outlet before trial assembly. The eye sample needs support removal from the seam side, especially at the key channel. The remaining projects slice without supports. The USB and joint trials each use a 4 mm brim. Remove the brim before testing the fit.

### Support comparison

The final marked projects use an estimated **33.6 g of supports** in total, 8.2 g for Display and 25.4 g for Back. The Display project blocks support on the shoulders and tips of the four blind M4 pockets. Blockers on the four [M2.5 ribs](../#display-mounts) and the outer eye lip also prevent five detached patches on the first layer. In Preview, check that all eight screw openings are clear and that the camera and USB supports still reach the shell. Repeat this check if you replace the mesh.

[![Screen half in PrusaSlicer with clear display mounts and a green support beside the USB opening](../../Renders/One-display-slice.png)](../../Renders/One-display-slice.png)

The 3MF for Back includes painted blockers only on the shallow floors of the GF0668 SM66 letters. The bare STL has no support settings. If slicing it yourself, block the engraving to avoid picking support out of the digits. The strap and back use open stencil digits so the centres stay attached on the first layer.

A spacing change from 4 mm to 6 mm kept the same dense contact paths in the comparison slices. The largest contact areas in the back sit below the speaker shoulder and grille. The pocket must pass an 82 mm adapter through an 84 mm opening. Adding an inward slope or ribs there would obstruct the assembly. Inspect the underside of the grille and the flat gasket seat after removing supports. If sparse supports wobble or the interface sags, retry with 4 mm spacing.

| Original shell mesh, seam down | 4 mm support | 6 mm support | Estimated time saved |
|---|---:|---:|---:|
| Display | 12.67 g | 10.24 g | 11 min |
| Back | 33.11 g | 24.71 g | 33 min |

Values come from support and interface extrusion moves with relative E, 1.75 mm filament and a PLA density of 1.24 g/cm³. The historical comparison predates the engraving and the shorter display ribs. The project table above uses the final marked parts. All values are digital estimates. The wider spacing still needs a print test.

### Trial pieces

The [joint test](../../BUILD.md#shell-inserts) reproduces both halves of a complete screw path. Print with the same PLA and settings as the shells. Use the short piece for the heat-set insert and feed the screw through the tall piece.

The [black insert](../../BUILD.md#black-eye-inserts) project contains a single part. Load black PLA and use 100% scale. Print another copy for a build without the camera. No multi-material unit is required.

The seat sample prints on its flat cut face. The resulting ring is a fit gauge and stays out of the finished build. Test grip again on the final part. Layer direction, support cleanup and actual hardware can affect the fit.

[Assembly and screw lengths](../../BUILD.md) · [Bill of materials](../../BOM.md) · [Rebuild the projects](../#meshes-and-print-projects)
