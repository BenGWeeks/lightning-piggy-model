> Earlier design. Use [the shared shell](../One/) for the integral grille and camera-ready eye.

# Optional camera eye for B · Classic

**Bench prototype.** Start with the [eye sample](Eye-test.stl), [cradle](Cradle.stl) and [sliding key](Key.stl). The standard two-piece shells have blind pupils. This optional replacement [display half](Display.stl) opens the eye on the touchscreen side. It uses the [standard Classic back](../P4/B-Classic/Back.stl). Open [Eye.step](Eye.step) in SolidWorks for the display half, cradle and key at their assembled positions.

## What to try

The [Waveshare 4.3-inch camera kit](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) is **33875**. The [OV5647 supplied with the kit](https://www.waveshare.com/img/devkit/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-C-10.jpg) has a short integral flex. [Waveshare shows it mounted flat against the PCB](https://www.waveshare.com/img/devkit/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-details-11.jpg). It cannot span the distance to the eye directly.

| Part | Trial specification |
|---|---|
| Camera | OV5647 from the kit. Verify the sensor head, lens projection and flex against the sample before committing to a full print. |
| Extension | One **100 mm, 15-conductor, 0.5 mm pitch** FFC. [Example dimensions](https://www.elecbee.com/en/product-detail/elecbee-ffc-cable-0-5mm-pitch-15-pin-100mm-total-length-same-side-4mm-gold-finger-8mm-stiffener_94246). Contact side and stiffener are still to be confirmed. |
| Coupler | One compact two-socket **15-pin, 0.5 mm pitch** FPC coupler. [Example connector type](https://hubtronics.in/15p-0.5mm-ffc-fpc-extension-board). Obtain the actual drawing, height, contact arrangement and continuity map before ordering. |
| Retention | Small soft pad behind the rigid camera housing and a separate insulating adhesive pad to anchor the coupler. |

The [board specification](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) gives the pitch and lane count. The example extension parts have no confirmed compatibility with this camera. The [Adafruit #3671](https://www.adafruit.com/product/3671) uses 1.0 mm pitch and will not fit.

## How long is the ribbon?

![Dimensioned plan of camera ribbon routes](Extension.svg)

The outside of the pupil is **83.7 mm** from the estimated mouth of J1 in Waveshare’s [mechanical model](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3.zip). The camera’s own flex runs down to the coupler. Only the run between the coupler and J1 needs extending.

- The [short path](Route.csv) is 77.1 mm. Add 3 mm seating at each end and 10 mm for slack to get about 93 mm. A 75 mm cable is too short.
- The [looped path](Loop.csv) uses 94.0 mm plus the assumed 6 mm inside the sockets. The last turn has a 10 mm centreline radius. The paths are in assembly coordinates, in millimetres.
- [Digital checks](../Checks/Camera.txt) found at least 4.6 mm between the sampled centrelines and printed shell. Check the actual ribbon width, twist, minimum bend radius, exposed contacts, latch clearance and other wiring with the case open. The model omits the stiff ends and cannot establish video signal quality.

## Print and test in stages

1. Confirm the camera streams directly on the board using compatible firmware. Unplug power before moving any flex. Check end-to-end continuity of the loose extension and coupler against the [J1 pinout](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf). Preserve pin 1 through 15 in the same order as direct insertion. Verify power and ground before connecting. Bench-test streaming at the intended resolution with the extension installed.
2. Measure the hardware. The trial sensor envelope is **8 × 8 × 5.2 mm**, coupler **15 × 13 × 4.4 mm** and flex width **8 mm**. These are assumptions. Waveshare’s board STEP omits the detachable camera and coupler. Edit [camera.py](../Source/camera.py) for actual parts. Rebuild with `python Source/camera.py` and `python Source/camera_diagram.py` from the repository root.
3. Print the three small samples at 100%. A black cradle gives a dark pupil. The 8.6 mm U-shaped seat locates the sensor behind a 6.8 mm aperture. Check the lens clears the lip, the full image is visible and the camera is level. Adjust rotation in firmware if needed.
4. Fit the camera facing the snout with the short flex pointing down. With the seam open, slide the loaded cradle in sideways, then move it about 9 mm towards the nose into the eye recess. Slide the key in behind it with the pad recess facing the camera. Choose a soft pad to take up the measured gap against the rigid backing. Keep pressure off the optics, components and flex. The back shell traps the key. Use a flat plate to simulate closure on the sample.
5. Once the sample works, inspect the camera bay in the slicer. The additional bridge over the cable bay can need local support. Secure the coupler independently against the bay wall and keep the ribbon away from the speaker wire, screw paths and seam. Check streaming again with the case closed. Make camera operation visible to users and provide a cover when unused.

[Standard build](../Previous-BUILD.md) · [Bill of materials](../Previous-BOM.md)
