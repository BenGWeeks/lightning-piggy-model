# Bill of materials

For one [Lightning Piggy](README.md), print the same [Display](One/Print/Display.stl) and [Back](One/Print/Back.stl) for either driver. Choose one speaker kit. Add the camera independently.

| Qty | Shared component | Fit notes |
|---:|---|---|
| 1 | [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | 33874 or 33875 with camera. Check the glass, standoffs and USB port orientation. The rectangular speaker supplied in some kits is spare. |
| 4 | M2.5 × 6 mm machine screws | Display standoffs. Head up to Ø5 × 2.4 mm. Check thread engagement. |
| 4 | [M4 × 50 mm black countersunk hex socket screws](https://www.amazon.co.uk/gp/product/B071JGL964) | Shell joint. Length includes the head. Check Ø8 mm, 90° head geometry. |
| 4 | [M4 brass heat-set inserts](https://www.amazon.co.uk/gp/product/B09MCVW4GQ) | Ø6 mm outside × 6 mm long, threaded through. Fit flush in the display half. Allow one spare for the [joint test](One/PrusaSlicer/Piggy-Joint.3mf). |
| 1 | 2.5 mm hex key | Use the long arm through the four recessed access holes on the back. |
| 1 | Pink right-angle USB-C lead | Slim moulding and 4.2 mm jacket in the [trial](One/Print/Trial.stl). A pre-coiled section makes the curl. |
| 1 | 8 mm length of silicone tubing, Ø4 mm inside × Ø8 mm outside | [RS PRO 273-2528](https://uk.rs-online.com/web/p/hose-pipe-flexible-tubes/2732528) is a dimensional example. Slit lengthwise off the cable. [Test the grip](BUILD.md#usb-c-strain-relief) with the actual jacket. |
| 1 | Compatible USB power source | One permanent USB connection. No battery or panel adapter. |
| As needed | Soft foam, insulated wire and heat shrink | Keep foam on rigid surfaces only. Insulate exposed terminals. |

[Robotechy’s original kit](https://robotechy.com/products/lightning-piggy) lists two screws, two pre-installed inserts and the key. The links above are the shop’s original hardware references. Check the selected variants before ordering. You can reuse the two original screws and add two matching ones. Use four fresh inserts for a new print. The [section drawing](Renders/One-joint.svg) shows why the Ø6 mm insert uses a Ø5.8 mm printed hole.

## 66 mm direct mount

- One [Same Sky GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf), 8 Ω, 3 W. [DigiKey UK](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/GF0668/304440).
- Four 3 × 10 mm thread-forming screws, head up to Ø6.2 mm.
- Four compliant ear washers with a 3.6 mm clearance hole, about 7.5 mm outside diameter. Use a foam gasket on the fixed rim only, nominal Ø60.4 mm inside and Ø64.8 mm outside. Aim for about 1.5 mm compressed thickness at both the ears and rim. Confirm with the actual speaker.
- One two-wire locking GH 1.25 mm harness for the SPK header. Allow about 220 mm and check polarity. No external amplifier.

## 40 mm adapter mount

- One [Adafruit 3968](https://www.adafruit.com/product/3968), 4 Ω, 5 W. One [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) with appropriate power and I²S wiring.
- One each of [Adapter.stl](One/Print/Adapter.stl) and [Strap.stl](One/Print/Strap.stl).
- Four 3 × 12 mm thread-forming screws to attach the adapter and two 3 × 35 mm screws for the strap. Head up to Ø6.2 mm.
- Two M2 × 10 mm thread-forming screws with 3 mm insulating spacers for the amplifier.
- Soft rim gasket, nominal Ø35.2 mm inside and Ø39.6 mm outside, about 1.5 mm compressed. Fit a separate magnet pad after measuring the driver depth. For a 25 mm deep driver, allow for two matching spacer washers under the strap feet to provide pad clearance. See the [assembly guide](BUILD.md#speaker-installation).

## Optional camera

Use the 33875 kit, [Cradle](One/Print/Cradle.stl), [Key](One/Print/Key.stl), soft backing pad and insulating coupler pad. The provisional interconnect uses a 100 mm, 15-conductor, 0.5 mm pitch FFC and matching coupler. [Verify the camera and extension](BUILD.md#optional-camera) before ordering. Without a camera, use an opaque black patch on the inside of the open pupil.

[Print projects](One/PrusaSlicer/) · [Older parts and supplier notes](Previous-BOM.md)
