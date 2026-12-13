# PrusaSlicer · 0.4 mm hardened nozzle · PLA

For matching yellow forehead and grille bolts, replace just the two shell projects below with the [two-colour projects](../Bolt/). The standard projects here are for a single filament.

Open each 3MF **as a project** to load the settings. Verify your printer and material before slicing. These were sliced in PrusaSlicer 2.9.4 for an Original Prusa i3 MK3S or MK3S+ with a 250 × 210 mm bed. Use 100% scale.

[![Display and back, both seam down](../../Renders/One-beds.png)](../../Renders/One-beds.png)

| Project | When to print | PLA | Normal mode |
|---|---|---:|---:|
| [Joint](Piggy-Joint.3mf) | Test one M4 × 50 screw and one brass insert | 15.0 g | 1 h 28 min |
| [Amp](Piggy-Amp.3mf) | Both M2 inserts, amplifier and terminal clearance | 5.82 g | 29 min |
| [Seat](Piggy-Seat.3mf) | Test any speaker option and the four M3 insert pockets | 26.15 g | 1 h 46 min |
| [Tray](Piggy-Tray.3mf) | Both halves for Pimoroni CAB0909 | 4.65 g | 27 min |
| [Tray106](Piggy-Tray106.3mf) | Alternative [YINGAYOU-106 pair](../USB106.md) | 4.57 g | 27 min |
| [Strap106](Piggy-Strap106.3mf) | Piglet with the 106 cable and a 40 mm speaker only | 4.32 g | 35 min |
| [Trial](Piggy-Trial.3mf) | [Test the extension](../USB.md) with the two trays | 14.70 g | 1 h 17 min |
| [Eye](Piggy-Eye.3mf) | Optional fit test for the camera channel and key | 20.1 g | 1 h 36 min |
| [Display](Piggy-Display.3mf) | Single colour | 234.44 g | 13 h 11 min |
| [Back](Piggy-Back.3mf) | Standard grille | 283.18 g | 16 h 09 min |
| [LED back kit](../LED/PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf) | Replaces Back and includes the open eye, cap, LED key, both camera cradles and camera key | 299.80 g | 17 h 57 min |
| [Eyes and speaker](Piggy-Eyes-Speaker.3mf) | Two spare pupils, 40 mm adapter and strap | 20.03 g | 1 h 40 min |
| [Adapter](Piggy-Adapter.3mf) | 40 mm speaker only | 15.16 g | 1 h 03 min |
| [Strap](Piggy-Strap.3mf) | 40 mm speaker only | 4.41 g | 34 min |
| [Pupil](Piggy-Pupil.3mf) | One black insert, flat face down. Duplicate for two eyes without a camera. | 0.35 g | 3 min |
| [Cradle](Piggy-Cradle.3mf) | OV REF for the 8.5 mm reference head | 0.8 g | 9 min |
| [CradleWide](Piggy-CradleWide.3mf) | OV ADJ alternative with shims | 0.74 g | 8 min |
| [Key](Piggy-Key.3mf) | Camera only | 3.0 g | 15 min |

Use the revised adapter and strap together with six RX-M3x5.7 inserts. The adapter, strap and seat trial use three walls.

The standard display, back and two trays take about **522 g and 29 h 46 min** including supports. The trays print together, open sides up. Use them to test the socket before printing the shells.

Both shells use build-plate-only snug supports at 35°, 6 mm spacing, two interface layers and 0.2 mm contact distance. The USB and eye samples retain 4 mm spacing. Print one [camera cradle](../../BUILD.md#choose-the-cradle) and the common key without supports. Use the flared opening on the bed for the cradle and the broad flat rear face for the key. Check the camera bay, elbow, speaker shoulder and underside of the grille in preview. Remove material through the open seam and clear the vents. Clear the tray pockets and outlet before trial assembly. The eye sample needs support removal from the seam side, especially at the key channel. The remaining projects slice without supports. The USB and joint trials each use a 4 mm brim. Remove the brim before testing the fit.

Both cases print on the seam, with the foot lettering facing sideways. The projects block supports in the 0.6 mm recesses. Keep the project’s painted supports when slicing.

### Support comparison

The Display project blocks support on the shoulders and tips of the four blind M4 pockets. Blockers on the four [M2.5 ribs](../#display-mounts) and the outer eye lip also prevent five detached patches on the first layer. In Preview, check that all eight screw openings are clear and that the camera and USB supports still reach the shell. Repeat this check if you replace the mesh.

[![First-layer paths from the sliced display and seven-part LED back projects, with support in green](../../Renders/One-display-slice.png)](../../Renders/One-display-slice.png)

The back projects block supports on the GF0668 SM66 lettering and on the blind ends of the four Ø4.1 mm speaker pockets and two Ø3.2 mm amplifier bores. Keep support on the flat rings around the bores. The bare STL has no support settings. If slicing it yourself, block the engraving and all six bore roofs. The strap and back use open stencil digits so the centres stay attached on the first layer.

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
