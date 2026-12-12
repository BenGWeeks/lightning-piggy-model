# Detachable USB-C tail

[SolidCraft](Piggy.sc) · [SolidWorks STEP](Piggy.step) · [Single tray STEP](Tray.step) · [STLs](Print/) · [PrusaSlicer](PrusaSlicer/)

The original tail opening becomes a USB-C socket centred on the same seam. Choose the length and colour of the external lead. Two identical printed trays capture the flat ends of the socket flange. The four existing M4 case screws hold the shells around the trays. No extra screws, adhesive or separate faceplate are needed.

**Prototype. Print the trays and the split sample first.** Pimoroni lists the [25 cm USB-C extension, CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595). The [product photo](https://cdn.shopify.com/s/files/1/0174/1800/files/cab0909-new.jpg?v=1764340206) shows a wide flange and a nearly flush socket. We could not verify dimensions from a drawing, manufacturer CAD or a physical cable. The black moulding in these renders is an estimate. The screw pitch and head profile do not affect this mount.

| Unplugged | With a removable pink lead |
|---|---|
| [![USB-C socket at the centre of the rump](../../Renders/One-panel.png)](../../Renders/One-panel.png) | [![Pink lead connected](../../Renders/One-connected.png)](../../Renders/One-connected.png) |
| [![Recess and plug access](../../Renders/One-socket.png)](../../Renders/One-socket.png) | [![Upper and lower trays separated around the flange](../../Renders/One-trays.png)](../../Renders/One-trays.png) |

## Print order

For [yellow forehead and grille bolts](../Bolt/), use the [two-colour panel shells](../Bolt/Panel/) with the trays and trial below. For single colour, use the two shell files here as a matched pair. Keep the standard [display, speaker, camera and case hardware](../../BOM.md). Skip the silicone sleeve and fixed lead. The standard halves cannot accept this socket.

| Project | Contents | PLA | Normal time |
|---|---|---:|---:|
| [Tray](PrusaSlicer/Piggy-Tray.3mf) | Two identical pieces, open side up, supports off | 4.65 g | 27 min |
| [Trial](PrusaSlicer/Piggy-Trial.3mf) | Both sides of the rear pocket, seam down | 14.70 g | 1 h 17 min |
| [Display](PrusaSlicer/Piggy-Display.3mf) | Screen half | 242.83 g | 14 h 11 min |
| [Back](PrusaSlicer/Piggy-Back.3mf) | Grille half | 282.24 g | 15 h 58 min |

These are PrusaSlicer 2.9.4 estimates for MK3S+ with a 0.4 mm nozzle, 0.20 mm layers, three walls and 10% infill. Open each as a project at 100%. The sample and shells use snug supports from the bed. Remove supports from the seam and clear the corners. Reuse the trays in the finished pig if they fit.

## Test before printing the pig

1. Disconnect power. Remove the two supplied M3 bolts and retain them separately. Plug the chosen lead into the loose socket. Mark the insertion depth on the plug housing and repeat with the plug reversed.
2. Lay the flange in the wide groove of one tray. Face the socket towards the short, wide opening and the cable towards the narrow channel. Turn the second tray over around the cable axis. The flat lands should meet without squeezing the lead. Both ends of the flange should catch behind the lips.
3. Slide this block sideways into one sample half. Close the other half across the seam and hold them together with a padded clamp. The two tray joints run across the shell joint. Neither plug has to pass through a closed hole.
4. Compare insertion depth with the loose connection in both orientations. Check for a housing that bottoms on the pink rim. Plug and unplug gently with the board disconnected. Reject a lifting seam, moving socket, pinched neck, flexing lips or a lead that pulls on the inner elbow.
5. Try the board elbow in the tall half of the [original USB sample](../PrusaSlicer/Piggy-Trial.3mf). Only its elbow recess is relevant. The new rear sample omits the board and internal loop. Check elbow direction and clearance on the actual board before printing the shells.

## Adjust the fit

Measure with callipers in millimetres. Width runs across the seam, height runs vertically and depth follows the plug axis. Change the tray parameters in a copy of Piggy.sc or edit [one tray](Tray.step) in SolidWorks and print it twice. Keep its **34 × 8.5 × 14.1 mm** outside dimensions. Both trays together sit in a **34.5 × 17.5 × 14.5 mm** pocket.

| What to measure | Starting geometry | How to adjust |
|---|---|---|
| Flange including rounded ends | Trial part 24.6 × 8.6 × 6.0. Seat 25.6 × 9.4 × 6.6 | Edit WingSpan, WingHeight and WingDepth. To take up small gaps, try thin captive shims at both ends or behind both wings. Keep the front face clear. |
| Transition behind flange | 19.4 wide over 2.5 depth | RootWidth and RootDepth clear the moulded flare. Leave solid shoulders on both sides. |
| Stem behind flare | 15.6 × 10.8 | Edit NeckWidth and NeckHeight. Check that the strain relief continues through the 18 × 13 shell passage. |
| External plug | 18 × 11 opening, 4 mm corner radius in shell | The entire moulded end must fit through the opening to reach the socket about 6.4 mm inside. Start with a rounded 14 × 8 mm housing like the one shown in pink. PlugWidth and PlugHeight also change both shells. |

A centred trial flange overlaps the 18 mm opening by 3.3 mm per side at its widest point. Keep positive overlap on both sides even when the socket shifts. Reprint the small parts if the socket rocks. A flange too narrow to catch, a larger housing, an incompatible elbow or a stiff lead can require a different cable or a shell change. Do not scale the pig to tune the fit.

## Install

[![Display half with the back removed, showing the socket block and suggested loop](../../Renders/One-capture.png)](../../Renders/One-capture.png)

Fit the board and internal accessories using the [build guide](../../BUILD.md). With power disconnected, connect the angled end to USB TO UART, pointing towards the seam. Leave BAT empty. Form a relaxed loop in the screen cavity, away from screw bosses, camera flex and speaker wiring. Fit the trays over the socket, slide the block into the display half and offer up the back. Reopen if the seam springs apart. Tighten the four M4 screws diagonally. Check the plug again after closing.

Pimoroni reports connected CC pins on its current batch. That alone does not establish compatibility with a particular supply and lead. Compare startup and playback under load against the direct connection, reversing each USB-C connection in turn. Check for resets or heating. No physical retention, power, data or print test has been performed.

## Digital checks and rebuild

The STEP contains eight printed solids. The [checks](../../Source/check_panel.py) compare the two trays after rotation and test the nominal flange against both stops. Two additional flange gauges (23.6 × 8.2 × 5 and 25.2 × 9 × 6.4 mm) also caught on both shoulders in isolation. These test cases do not establish supplier tolerances.

[AVOLT Cable 1, New Pink](https://avolt.com/en-ie/products/new-cable-1-usb-c-usb-c-new-pink) is a candidate for the removable lead. AVOLT lists a 3.8 mm silicone cable and an 11.2 × 17.3 × 6.5 mm housing. From the product photo we took 17.3 mm along the lead. An 11.2 × 6.5 mm box with square corners cleared the opening at offsets of ±1 mm horizontally and ±0.7 mm vertically, to 2 mm beyond the trial face. This checks the housing against the plastic only. The pink render shows a generic plug.

The two larger plug tests use 2 mm corner radii on the housing. A 14 × 8 mm housing cleared the opening to 2 mm beyond the trial face at offsets of ±1 mm horizontally and ±0.7 mm vertically. A 16 × 9 mm housing cleared at ±0.35 mm on both axes but hit the curved corners at the larger offsets. These CAD checks cover access to the socket. Verify full engagement with the actual cable.

The [route](../../Source/panel_route.py) tests 195 and 250 mm of flexible jacket at Ø5 mm with 15 mm minimum centreline radius. These bracket two interpretations of the catalogue length. The usable length and bend radius are unknown. The checks sample the two paths against both shells, the camera routes and, with local hardware meshes, the GF0668 and 3968 options and the board. The right-angle end uses the [existing elbow gauge](../../Source/lead.py) with 7 mm insertion travel. The sample does not establish a rated pull force.

From the repository root use the [same build environment](../README.md#rebuild) and a fresh scratch directory. Leave out `--hardware` without the [local hardware meshes](../README.md#hardware-and-renders). The gauges in check_panel.py describe this prototype. Update them when you have measurements.

    work=$(mktemp -d)
    python Source/solidcraft_build.py --panel --save "$work/Piggy.sc" --cache > "$work/build.json"
    solidcraft-cli run "$work/build.json" --out "$work/Piggy.step"
    cp "$work/Piggy.sc" "$work/Piggy.step" One/Panel/
    python Source/export_one.py --panel > "$work/export.json"
    solidcraft-cli run "$work/export.json" --in One/Panel/Piggy.sc --results
    python Source/panel_trial.py
    python Source/check_panel.py --hardware
    python Source/prusa.py --panel --slice-dir "$work"

For Blender use the same local assets as the main renders. To embed refreshed previews, pass the resulting thumbnail folder to the PrusaSlicer command with `--images`.

    for view in fixed panel connected socket capture trays
    do
        python Source/studio.py "$view" 1230 6
    done
    mkdir -p "$work/thumbs"
    PIGGY_PANEL=1 PIGGY_THUMBNAILS="$work/thumbs" python Source/studio.py beds 600 3
