# Bill of materials

For one [Classic v2 Daddy](README.md) with the 4.3-inch P4, get the common parts, **one speaker option** and **a choice for each eye**. The [exploded view](Renders/One-assembly.png) shows the 66 mm build with the optional camera parts below it.

## Classic v2 Piglet

For the **2-inch ESP32-S3**, start with the [Piglet print list](Piglet/#print-list) and [exploded view](Renders/One-piglet-assembly.png). The Classic v2 Daddy tables below describe the 4.3-inch P4. Only carry over the following items.

| Qty | Piglet part | Selection and fit |
|---:|---|---|
| 1 | [Waveshare ESP32-S3-Touch-LCD-2-C, SKU 29668](https://www.waveshare.com/esp32-s3-touch-lcd-2.htm?sku=29668) | The mechanical reference includes the OV5640. Check the [board revision](https://docs.waveshare.com/ESP32-S3-Touch-LCD-2) and the four rear posts. |
| 4 | [M2 × 4 mm countersunk machine screws](https://www.amazon.co.uk/s?k=M2+x+4mm+DIN+965+countersunk+machine+screws) | Amazon UK search only. Prototype assumes 90°, Ø4 mm head and 4 mm overall. Verify thread, usable depth and head size on one post before fitting the display. |
| 1 set | [Shell hardware and power](#shared-hardware) | Use the four M4 × 50 screws, four brass inserts, Pimoroni CAB0909, USB-C lead, supply and optional clip. Skip the P4 display and its M2.5 screws. |
| 1 | [66 mm driver](#66-mm-direct-mount) or [40 mm driver](#40-mm-adapter-mount) | Include [M3 inserts](#speaker-fasteners), gaskets, washers and the matching machine screws. Skip the P4 GH harness. Connect the driver pair to the amplifier output. |
| 1 set | [Adafruit 3006](https://www.adafruit.com/product/3006) for **either** speaker size | Include one set of [amplifier fasteners](#amplifier-fasteners), five insulated power and I²S leads, paired speaker wire and heat shrink. See [UK sources](#where-to-buy-in-the-uk). Check S3 pins and power before wiring. |
| 1 set | Pink and black PLA, optional yellow PLA, adhesive and [tools](#tools-and-consumables) | Print two black pupils for the first build. |
| Optional | OV5640 from the 2-C kit, thin insulating tape, compliant pad and compatible 24-way extension and coupler | [Check the flex first](Piglet/#optional-camera). A working extension pair has yet to be confirmed. Omit the P4 camera accessories and LED parts. |

## Where to buy in the UK

On the **Classic v2 Daddy**, the **66 mm Same Sky** has a manufacturer model and plugs into the board via a two-wire harness. Amazon UK sells a **66 mm Sourcing Map** alternative. Test its frame in the [seat sample](One/PrusaSlicer/Piggy-Seat.3mf) first. The **40 mm Adafruit** option uses an extra amplifier and requires I²S setup. Decide on the camera before ordering the screen.

### Preferred suppliers

| Supplier | Shopping list | Check before ordering |
|---|---|---|
| [Amazon UK](https://www.amazon.co.uk/) | [Sourcing Map B07LGHBLXX](https://www.amazon.co.uk/dp/B07LGHBLXX), [Screws City M2.5 × 6 countersunk](https://www.amazon.co.uk/dp/B0FBMG9GWD), [M4 × 50 screws](https://www.amazon.co.uk/gp/product/B071JGL964), [M4 inserts](https://www.amazon.co.uk/gp/product/B09MCVW4GQ) and the optional [AVOLT New Pink 2 m lead](https://www.amazon.co.uk/dp/B0DMPC34WZ) | Check the [hardware dimensions](#shared-hardware). Use a straight USB-C plug at the pig. |
| [Pimoroni](https://shop.pimoroni.com/) | [CAB0909 USB-C extension](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595), [Adafruit 3006](https://shop.pimoroni.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) and [paired silicone wire](https://shop.pimoroni.com/products/dual-silicone-wire-per-metre) | Every build uses this [extension](One/USB.md). Choose the USB-C variant and test the fit. Use an amplifier for Daddy’s 40 mm speaker or either Piglet speaker. |
| [The Pi Hut](https://thepihut.com/) | [3DQF Daisy’s Pink PLA, 1 kg](https://thepihut.com/products/daisys-pink-pla-filament-1-75mm-1kg), [15 mm polyimide tape](https://thepihut.com/products/polyimide-tape), [wire and heat shrink](https://thepihut.com/collections/prototyping-wire-heat-shrink), [Adafruit 3006](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) and [Ansmann UK USB supply](https://thepihut.com/products/ansmann-65w-usb-pd-travel-charger-uk-eu-us) | Trim camera tape to 5 mm. Match the supply to the lead and check the build under load. |
| [Adafruit](https://www.adafruit.com/) | [3968 speaker](https://www.adafruit.com/product/3968), [3006 amplifier](https://www.adafruit.com/product/3006) and [flexible hookup wire](https://www.adafruit.com/product/1877) | For the [40 mm option](#40-mm-adapter-mount). Buy only one amplifier. Measure the speaker before cutting the pad and verify pin assignments. |

### Other suppliers and alternatives

| Supplier | Item | When to use |
|---|---|---|
| [Waveshare](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | ESP32-P4-WIFI6-Touch-LCD-4.3 | Choose 33874 without camera or 33875 with the OV5647. |
| [OpenELAB](https://openelab.io/products/waveshare-esp32-p4-wifi6-4) | Waveshare 33875 camera bundle | Alternative to ordering the same kit from Waveshare. Check UK delivery. |
| [DigiKey UK](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/GF0668/304440) | Same Sky GF0668 and [AGHGH28K305 pre-crimped leads](https://www.digikey.co.uk/en/products/detail/jst-sales-america-inc/AGHGH28K305/6009450) | [66 mm option](#66-mm-direct-mount). Buy the leads only if making the harness. See the [Molex ribbon options](One/Camera.md#extension-for-the-kit-camera) separately for camera builds. |
| [TME](https://www.tme.eu/gb/details/ghr-02v-s/raster-signal-connectors-1-25mm/jst/) | JST GHR-02V-S two-pin housing | Only if making the 66 mm speaker harness from individual leads. |

AVOLT and Same Sky provide the cable and speaker specifications. [Robotechy’s original kit](https://robotechy.com/products/lightning-piggy) is the reference for the case fasteners. No separate orders from those three are needed.

**Amazon UK search terms** for remaining workshop items are [foam gasket sheet](https://www.amazon.co.uk/s?k=soft+foam+gasket+sheet), [USB cable clips](https://www.amazon.co.uk/s?k=4mm+cable+clips), [M3 speaker hardware](#speaker-fasteners) and [amplifier hardware](#amplifier-fasteners). Use the sizes and quantities for your chosen speaker below. Cut pads and washers to the required **compressed** thickness. These searches do not establish fit or stock.

**Still to source separately or check in hand** · The exact Waveshare kit, the [66 mm driver and GH harness](#66-mm-direct-mount), the CAB0909 and external lead, and the optional [camera and extension](One/Camera.md). No complete basket from the four preferred suppliers has been verified. A product listing alone cannot confirm a mechanical fit.

## Printed parts

| When | Qty | Parts | PLA estimate |
|---|---:|---|---:|
| Every build | 1 set | [Display](One/Print/Display.stl), [back](One/Print/Back.stl) and [two trays](One/PrusaSlicer/Piggy-Tray.3mf) | 521.99 g |
| Raised LED version | 1 set | Replace Back with the [seven-part plate](One/LED/PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf). Includes the open pupil, cap, forked key and camera parts. | 538.52 g including display and trays |
| 40 mm speaker only | 1 each | [Adapter](One/Print/Adapter.stl) and [Strap](One/Print/Strap.stl) | 19.57 g |
| Black eyes | 0–2 | [Pupil](One/Print/Pupil.stl) in black PLA. One per unoccupied eye. | 0.35 g each |
| Camera only | 1 + 1 | [Reference](One/Print/Cradle.stl) or [adjustable](One/Print/CradleWide.stl) cradle, plus the same [key](One/Print/Key.stl) | 3.8 g or 3.7 g |
| Camera fit check | 1 | [Eye cutaway](One/PrusaSlicer/Piggy-Eye.3mf) | 20.1 g |
| Recommended fit checks | 1 each | [Joint](One/PrusaSlicer/Piggy-Joint.3mf), [Seat](One/PrusaSlicer/Piggy-Seat.3mf) and [USB trial](One/PrusaSlicer/Piggy-Trial.3mf) | 55.85 g |

For the [matching yellow forehead and grille bolts](One/Bolt/), replace the two shell projects with their MMU versions. Allow about **535.9 g pink and 22.1 g yellow PLA** for the detachable shells, including purge towers. Add the socket trays. Allow extra for loading and tuning. There is no separate badge or glue.

One 1 kg spool of 1.75 mm PLA covers any of the single-colour builds and all four tests at the [published settings](One/PrusaSlicer/), before reprints. Use pink for the pig. Dark PLA is optional for the internal parts.

## Shared hardware

| Qty | Shared component | Fit notes |
|---:|---|---|
| 1 | [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | Choose **33874** without camera or **33875** with OV5647. Check the four rear standoffs. Both microphones and the 8 Ω speaker amplifier are onboard. |
| 4 | [Screws City G07B 2.5x6_20](https://www.amazon.co.uk/dp/B0FBMG9GWD), DIN 965 Phillips countersunk machine screws | Display ribs only. M2.5 × 0.45, **6 mm overall including head**, 90° seat, Ø4.4–4.7 mm head. One pack of 20. [Check the fit before tightening](BUILD.md#display-and-tail). |
| 4 | [M4 × 50 mm black countersunk hex socket screws](https://www.amazon.co.uk/gp/product/B071JGL964) | Shell joint. Length includes the head. Check Ø8 mm, 90° head geometry. |
| 4 | [M4 brass heat-set inserts](https://www.amazon.co.uk/gp/product/B09MCVW4GQ) | Ø6 mm outside × 6 mm long, threaded through. Fit flush in the display half. Allow one spare for the [joint test](One/PrusaSlicer/Piggy-Joint.3mf). |
| 1 | [Pimoroni CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) | 25 cm USB-C right-angle male to panel-mount female. The trays capture the flange. |
| 1 | External USB power cable | Straight USB-C plug at the pig. Check the moulded housing in the trial. |
| 1 | Compatible USB power source | Check startup and playback under load with the chosen lead. Leave BAT empty. |
| 1 recommended | External cable clip sized for the lead | Anchor the lead at the desk with slack while testing socket retention. |

**Detachable tail prototype** · Buy one [Pimoroni CAB0909, USB-C, 25 cm](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) and one external lead with a straight USB-C plug at the pig. Choose your own length and colour. The 18 × 11 mm opening has 4 mm corner radii. Aim for a rounded 14 × 8 mm plug housing. Check the [split trial and trays](One/USB.md) before the full print. Set the supplied M3 bolts aside. Thin nonconductive shims are optional. Check the actual fit and elbow before printing both halves. The extension is outside the standard [USB Type-C cable assemblies](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=37). Check the chosen combination in both orientations under load.

**Smooth pink lead, optional** · [AVOLT Cable 1, New Pink, 2 m on Amazon UK](https://www.amazon.co.uk/dp/B0DMPC34WZ). Choose USB-C to USB-C. Check for SKU `C1CCI1002OP` or EAN `7350103843985` if the listing offers multiple variants. The [manufacturer’s dimensions](https://avolt.com/en-ie/products/new-cable-1-usb-c-usb-c-new-pink) informed the [CAD clearance check](One/USB.md#digital-checks-and-rebuild). Amazon UK stock and physical fit are unconfirmed. Any compatible lead that passes the trial can be used.

The [Waveshare packing list](https://www.waveshare.com/product/iot-communication/short-range-wireless/esp32-p4-wifi6-touch-lcd-4.3.htm) includes a small 8 Ω speaker with a short lead. Keep it for bench testing. The replacement drivers below are separate purchases. The two socket trays fit inside the case. No separate clamp screws, battery or external microphones are required.

[Robotechy’s original kit](https://robotechy.com/products/lightning-piggy) lists two screws, two pre-installed inserts and the key. The links above are the shop’s original hardware references. Check the selected variants before ordering. You can reuse the two original screws and add two matching ones. Use four fresh inserts for a new print. The [section drawing](Renders/One-joint.svg) shows why the Ø6 mm insert uses a Ø5.8 mm printed hole.

## Speaker fasteners

Use the same **Ruthex RX-M3x5.7** insert in both pigs. Buy **four for a 66 mm driver** or **six for a 40 mm driver** including its two strap mounts. Allow four more for the [seat trial](One/PrusaSlicer/Piggy-Seat.3mf). The amplifier and shell have separate M2 and M4 hardware.

| Part | Sources | Fit |
|---|---|---|
| Ruthex RX-M3x5.7 brass heat-set inserts | [Amazon UK search](https://www.amazon.co.uk/s?k=ruthex+RX-M3x5.7) · [Ruthex STEP](https://www.ruthex.de/en/pages/cad-daten) | M3 × 0.5 thread, Ø4.6 × 5.7 mm knurl envelope. Choose the standard version. [Install flush](BUILD.md#speaker-inserts). |

Use M3 × 0.5 pan-head machine screws measured under the head. The links below are Amazon UK searches. Verify the screw length, Ø6.2 mm maximum head and actual ear thickness. Older Ø2.6 mm pilot backs take their original plastic screws.

## Speaker gaskets

Choose **one flat foam ring** for either pig. Print the [A4 cutting guide](One/Gaskets.pdf) at actual size and measure the 100 mm scale bar. The [SVG](One/Gaskets.svg) uses millimetres. Both rings are 1.5 mm wide. Cut the inside first and centre the ring on the fixed speaker rim.

Start with 2 mm soft closed-cell foam including any adhesive. Aim for about 1.5 mm installed. Test a scrap under light pressure before cutting. [Black A4 EVA](https://www.amazon.co.uk/dp/B0074GOFRW) and [self-adhesive EVA](https://www.amazon.co.uk/dp/B0C24888Y6) are Amazon UK trial options. Stock, softness and compression are unverified. Stop if the frame bows, the seal lifts or the foam touches the moving surround.

The GF0668 CAD rim spans Ø60–64 mm and the shell opening is Ø60.2 mm. The Adafruit 3968 CAD rim spans Ø36–40 mm and its adapter opening is Ø35 mm. The patterns allow for these edges when centred. Check the actual driver before cutting, especially the SM66. Neither seat has a retaining groove for a round O-ring.

## 66 mm direct mount

Choose **one** 8 Ω driver. Both use the onboard amplifier and the same wiring on Classic v2 Daddy. On Piglet, connect either driver to the external amplifier. The power rating describes what the driver can handle. Loudness at a given volume setting depends on sensitivity and the enclosure. No comparable sensitivity measurement was available for the Amazon driver.

| Qty | Item | Fit and wiring |
|---:|---|---|
| 4 | [M3 heat-set inserts](#speaker-fasteners) | Four in the back for either 66 mm driver. |
| 1 | [Same Sky GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/GF0668/304440) | 8 Ω, 3 W nominal, 5 W maximum. Marked GF0668 on the back. |
| 1 alternative | [Sourcing Map B07LGHBLXX](https://www.amazon.co.uk/dp/B07LGHBLXX) · Amazon UK, pack of two | 8 Ω, 5 W rated, 33 mm high, Ø37.5 mm magnet. Marked SM66 on the back. [Check the ears and washers](BUILD.md#66-mm-direct-mount) before printing either shell. |
| 4 | [M3 × 10 mm pan-head machine screws](https://www.amazon.co.uk/s?k=M3+x+10mm+pan+head+machine+screw+DIN+7985) | Heads up to Ø6.2 mm. Check length and head coverage on the actual frame. |
| 4 | Compliant ear washers | Ø3.6 mm clearance, about Ø7.5 mm outside. For GF0668 allow **2.5 mm compressed** with the 1.5 mm rim gasket. For SM66 add the measured ear setback to the compressed rim thickness. |
| 1 | [Soft rim gasket](#speaker-gaskets) | GF0668 Ø63.6 mm outside × Ø60.6 mm inside, about 1.5 mm compressed. Measure the SM66 separately. |
| 1 | **Two-wire speaker harness** with a 2-pin locking GH 1.25 mm plug | Board SPK / H4 to the speaker tabs. Allow about 220 mm including slack, then check against the assembled route. |
| 2 | Short heat-shrink sleeves | Insulate the two speaker terminations separately. Mark the positive wire. |

Buy a complete pigtail **or** make one using one [JST GHR-02V-S housing](https://www.tme.eu/gb/details/ghr-02v-s/raster-signal-connectors-1-25mm/jst/) and two [AGHGH28K305 pre-crimped leads](https://www.digikey.co.uk/en/products/detail/jst-sales-america-inc/AGHGH28K305/6009450). Each lead is one black conductor with contacts at both ends. Keep one contact per wire and trim the speaker ends to suit. Identify polarity against the supplied plug and [schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf). Verify latch fit and pin order on the actual board.

## 40 mm adapter mount

| Qty | Item | Fit and wiring |
|---:|---|---|
| 6 | [M3 heat-set inserts](#speaker-fasteners) | Four in the back and two in the adapter. |
| 1 | [Adafruit 3968](https://www.adafruit.com/product/3968) | 4 Ω, 5 W. Use the attached pair of approximately 90 mm wires to the amplifier. Allow two insulated extensions and heat shrink if needed. |
| 1 | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) | Current version includes the speaker terminal block and optional header. Direct-solder the signal leads or check the connector and wire height. On Daddy leave SPK empty. |
| 1 set | Five insulated leads with terminations to suit the selected board connections | Power, ground, BCLK, LRC and DIN. [Confirm the I²S pins and power budget](BUILD.md#40-mm-amplifier-wiring) before buying a finished loom. |
| 4 | [M3 × 12 mm pan-head machine screws](https://www.amazon.co.uk/s?k=M3+x+12mm+pan+head+machine+screw+DIN+7985) | Adapter to shell. Heads up to Ø6.2 mm. Check length and head coverage on the actual frame. |
| 2 | [M3 × 35 mm pan-head machine screws](https://www.amazon.co.uk/s?k=M3+x+35mm+pan+head+machine+screw+DIN+7985) | Strap to adapter. Heads up to Ø6.2 mm. Check length and head coverage on the actual frame. |
| 1 set | [Amplifier fasteners](#amplifier-fasteners) | Count once per amplifier. |
| 1 | [Soft rim gasket](#speaker-gaskets) | Ø39.6 mm outside × Ø36.6 mm inside, about 1.5 mm compressed. |
| 1 | Compliant magnet pad | Adafruit lists 20 mm height. The reference STEP is 25 mm deep. Measure the driver and strap gap first. Keep any vent clear. |
| 2 if needed | Matching strap spacer washers | For a 25 mm deep driver, provide room for the pad and check screw engagement. |

## Amplifier fasteners

Use one set for **Piglet with either speaker** or **Daddy with the 40 mm speaker**. The [two printed posts](BUILD.md#amplifier-mount) replace the loose spacers. The links below are Amazon UK searches. Confirm the listed dimensions before ordering.

| Qty | Item | Fit |
|---:|---|---|
| 2 | [Ruthex RX-M2x4 brass heat-set inserts](https://www.amazon.co.uk/s?k=ruthex+RX-M2x4) | M2 × 0.4 thread, Ø3.6 × 4 mm body. Check the [manufacturer’s dimensions and STEP](https://www.ruthex.de/en/products/ruthex-gewindeeinsatz-m2-70-stuck-rx-m2x4-messing-gewindebuchsen). Allow two spare inserts for the [test print](One/PrusaSlicer/Piggy-Amp.3mf). |
| 2 | [M2 × 6 mm Phillips pan-head machine screws](https://www.amazon.co.uk/s?k=M2+x+6mm+DIN+7985+pan+head+machine+screws) | M2 × 0.4, 6 mm under the head, head up to Ø4 × 1.7 mm. Check with the amplifier PCB before tightening. |

## Optional red LED eye

Use the [LED back with open holder or diffuser](One/LED/) instead of the standard back and grille-side pupil. For yellow bolts, select the [combined LED and MMU3 shell projects](One/Bolt/#add-the-red-eye) instead. Keep one black pupil for the display side or omit both pupils with a camera. The red LED in the mixed pack has a [dimensioned drawing](https://cdn-shop.adafruit.com/product-files/4202/C176-001_Fedy____FD-3AR40-1.pdf). Test the actual LED in the printed sample before making the shell.

| Qty used | Item | Purpose |
|---:|---|---|
| 1 | [Adafruit 4202](https://www.adafruit.com/product/4202), red FD-3AR40-1 from the diffused 3 mm pack | Red indicator behind the closed face |
| 1 | [Adafruit 4294](https://www.adafruit.com/product/4294), 1 kΩ ¼ W | In series between GPIO48 and the anode |
| 1 pair | [Adafruit 392](https://www.adafruit.com/product/392), cut two straight male pins together | Removable 2.54 mm plug for J3 |
| 220 mm each | [Yellow 2004](https://www.adafruit.com/product/2004) and [black 2003](https://www.adafruit.com/product/2003) silicone stranded wire, 30 AWG, Ø0.8 mm | Signal and ground, trim to fit |
| Short lengths | [Adafruit 4559](https://www.adafruit.com/product/4559) heat-shrink assortment | Insulate joints individually. Check finished joint sizes. |
| About 1.1 g | [Translucent red PLA, 1.75 mm](https://www.amazon.co.uk/s?k=translucent+red+pla+filament+1.75mm) | Search link. Test light transmission through 1.2 mm of the chosen filament. |
| Small amounts | Electronics solder, flexible nonconductive adhesive suitable for PLA, insulating tape | Reuse assembly supplies to secure the LED, flange and cable |

## Optional camera

The [Pi Hut Mini 104802 experiment](One/PiMini/) needs a custom PCB, two FPC sockets, a shorter lead and a modified display half. It is excluded from the standard shopping list.

**For the [black inserts](BUILD.md#black-eye-inserts)** allow a short length of black PLA, a strip of low-tack tape and a small amount of flexible adhesive suitable for PLA. Check adhesion on scrap first. Use a peelable adhesive on the display side for later camera installation.

**Without a camera**, fit two black inserts or one black insert opposite the LED. Omit all camera parts below.

**With a camera**, fit a black insert or the LED on the grille side and use the printed cradle and key above, plus the following parts. The [camera guide](BUILD.md#optional-camera) shows the fit. The sensor, pad and interconnect dimensions are provisional. The [related Waveshare camera STEP](One/#camera-comparison) leaves 0.30 mm per side when centred. The [adjustable option](BUILD.md#choose-the-cradle) uses a wider pocket and three shims. Both mounts are provisional for the 4.3-inch kit. Confirm the supplied module and print a fit sample before committing to the shells.

For a new build, the [Waveshare 33875 bundle at OpenELAB](https://openelab.io/products/waveshare-esp32-p4-wifi6-4) includes the 4.3-inch display and camera. Check shipping to your address and test the supplied camera in the eye sample. If you already have the board, a compatible standalone replacement remains unconfirmed.

See [camera sourcing and cable checks](One/Camera.md) for the two Molex contact orientations, coupler limits and backup cameras from The Pi Hut and Adafruit. **Hold the extension order until you know the socket orientation and pin mapping.**

| Qty | Item | Fit notes |
|---:|---|---|
| 1 | OV5647 camera with integral flex | Included with the 33875 option. Compare with the 8.5 mm head, Ø7.2 mm barrel and 9.1 mm slot. The reference cradle is marked OV REF / 5647. |
| 3 for OV ADJ only | Nonconductive adhesive-backed shims | Cut to 5 × 2 mm. Match thickness to the measured pocket and head using the [shim guide](Renders/One-shims.svg). |
| 1 strip | 5 mm wide thin insulating tape | Up to 0.1 mm thick, spanning both cradle rails and the head. |
| 1 | Soft backing pad | Start with 5 × 5 × 2 mm. Trim to suit the measured gap. Verify that the key can slide past it without forcing the optics. |
| 1 | One 15-way, 0.5 mm FFC | [102 mm Molex candidates](One/Camera.md#extension-for-the-kit-camera) or the 100 mm trial length. Verify contact side, stiffeners and insertion depths. |
| 1 | Two-socket 15-pin, 0.5 mm pitch flex coupler | Trial envelope 15 × 13 × 4.4 mm. Verify latch access and pin mapping. |
| 1 | Insulating adhesive pad | Retain the coupler below the eye, clear of the ribbon. |
| 1 optional | External privacy cover | Cover the lens when unused. Always remove the printed insert before fitting a camera. |

## Tools and consumables

- 2.5 mm hex key, slim PH1 screwdriver for the display, drivers to match the selected screws, and an insert-setting iron with M4 and M3 tips. Add an M2 tip for the amplifier. Allow **five M4 inserts** including the joint test.
- Blunt tweezers, calipers, cutters, wire stripper, soldering equipment and solder for the chosen connections. Use a continuity tester to check the leads and any camera extension.
- Padded clamp for the two USB trial pieces. Allow spare shims and foam for fit checks.

[Assembly guide](BUILD.md) · [Print projects](One/PrusaSlicer/) · [Exploded assembly](Renders/One-assembly.png)
