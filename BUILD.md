# Building Lightning Piggy P3 ROBOTECHY — Daddy

This guide covers the **4.3-inch ESP32-P4**. Use the [P1 ROBOTECHY — Piglet guide](Piglet/) for the 2-inch S3, its mounting screws and audio wiring.

Choose one extension and its matching trays, either [CAB0909](One/USB.md) or [YINGAYOU-106](One/USB106.md). Piglet with a 40 mm driver and the 106 cable also needs [Strap106](One/PrusaSlicer/Piggy-Strap106.3mf). Choose the [single-colour shells](One/PrusaSlicer/) or [MMU pair](One/Bolt/) with pink in slot 1 and yellow in slot 2. Keep both yellow regions in the back project. Clear all 22 vents on the raised and two-colour grilles, or 24 on the standard grille.

Each shell pair accepts all speaker options. The [bill of materials](BOM.md) lists the screws separately for the case, display and speaker. The case screw holes are visible on the grille side. The speaker screws are hidden inside.

## Print and test

**Light-up eye** · Start with the [LED trial and board connection](One/LED/). Choose the open pupil with its sliding lock or the printed diffuser. Install the eye before the speaker. Reserve GPIO48 for the indicator and keep J3 accessible until the LED test passes.

1. Print the [shell joint test](One/PrusaSlicer/Piggy-Joint.3mf). The short block is the display side. The tall block is the back. Remove the brim and check that both bed faces meet flat. Test the insert and screw as described below.
2. Open the [seat](One/PrusaSlicer/Piggy-Seat.3mf) and [USB trial](One/PrusaSlicer/Piggy-Trial.3mf) separately as projects. The seat reproduces the shoulder, Ø84 mm opening with rounded corner reliefs and four M3 pockets. Install four spare speaker inserts before testing the screws. Try the speaker, gasket and screws before printing a shell. The seat has no grille and only the last 6 mm of the bay wall.
3. [Test the socket trays](One/USB.md) on the actual extension. Check that the external plug seats to the same depth as it does in the loose socket, in both orientations. Test the right-angle male end on the board.
4. For a camera build, [test the eye](#test-at-the-bench) before printing either shell.
5. Print your chosen pair. For the standard single-colour build, print the [display](One/PrusaSlicer/Piggy-Display.3mf) and [back](One/PrusaSlicer/Piggy-Back.3mf) at 100%, flat centre seams down. Remove supports from the open side. Check the camera bay, insert pockets, amplifier recess, slots and mounting surfaces for debris. See the [plate settings](One/PrusaSlicer/). Fit any [black eye inserts](#black-eye-inserts) before installing the electronics.

## Shell inserts

[![Back on the left with through holes and display half on the right with brass inserts installed](Renders/One-inside.png)](Renders/One-inside.png)

The two **mating faces** are shown with their tails towards each other. The four outer holes on the left pass the screws. Install the brass only in the four highlighted pockets on the right.

[![Section showing the screw, brass insert, tip clearance and countersink](Renders/One-joint.svg)](Renders/One-joint.svg)

The [original Robotechy hardware](https://robotechy.com/products/lightning-piggy) fits the nominal geometry. This case uses four fastening points around the speaker. Each **M4 × 50 mm** screw crosses 40 mm of the back, spans the 6 mm brass insert and projects 4 mm into the relief. The 3 × 16 mm plastic screws from the earlier revision cannot reach the seam. Use the updated back and display half together.

1. With the electronics out, check the insert turns freely on the screw. The **Ø6 × 6 mm** knurled insert has a **Ø5.8 × 6 mm** pocket in the flat mating face of the short test block. Follow the insert supplier’s heat-setting instructions for PLA. Seat it square and flush, keeping the thread clear. Let it cool before loading it.
2. Put the flat faces together. Feed the screw from the curved side of the tall block and use the long arm of a **2.5 mm hex key**. Check that the countersunk head seats, the seam closes and the insert stays put when the screw is removed. Stop if the screw binds or the plastic bulges. Check the insert specification and printed hole before adjusting the CAD.
3. Repeat on the **four outer pockets of the display half** before fitting the screen. Use the smaller M3 inserts inside the speaker well. The [speaker comparison](Renders/One-speakers.png) shows two installations in the same back half.

## Speaker installation

[![Inside of the shared back, with the larger and smaller driver assemblies](Renders/One-speakers.png)](Renders/One-speakers.png)

The **GF0668 SM66** marking identifies the shared 66 mm seat. SM66 is our short label for the Sourcing Map seat. The smaller speaker needs the two separate parts engraved **3968**. Work with the back half open, grille towards the bench. The cone faces the grille. All speaker fasteners enter from the open seam. The four M3 pockets form a **52.2 mm square** inside the well.

### Speaker inserts

Use [Ruthex RX-M3x5.7](BOM.md#speaker-fasteners) for every speaker fixing on both pigs. Use four in the back for either speaker. The 40 mm build adds two in the removable adapter.

1. **Check the print revision.** The new grille half has Ø4.1 × 9 mm pockets. Older backs with Ø2.6 mm pilots use their original thread-forming screws. Keep an existing display half of the matching size and tail version. The new adapter and strap are a matched pair.
2. **Test the [seat sample](One/PrusaSlicer/Piggy-Seat.3mf).** Each Ø4.1 mm CAD bore includes 0.1 mm of printing allowance over a 4 mm target. Check for debris, a snug starting fit and a rim that stays flat after setting. With an M3 tip, press each insert straight into the seat from the open side, stopping flush. Let the plastic cool. Check the four lands with a straightedge. Test all screws by hand through the selected driver or adapter. Stop if an insert turns or a screw bottoms out.
3. **Install before the electronics.** Support the grille half face down without loading the grille or bolt. Repeat on the four recessed lands from the seam. The 9 mm pockets allow 2 mm beyond the nominal 7 mm screw penetration. Keep displaced plastic out of the thread. For the 40 mm build also set two inserts flush into the raised bosses on the loose adapter from the strap side. Its 8 mm through holes let the screw tips pass beyond the brass. Check the flat face sits flush.
4. Fit the M2 amplifier inserts where needed, then the optional eye hardware, the amplifier and finally the driver. The M4 inserts remain in the display half.

The [exploded assembly](Renders/One-assembly.png) shows the two-wire lead for the **66 mm** driver. The wire spans the gaps between exploded parts. Measure the route inside the assembled case and leave a service loop. The supplied model represents the H4 housing, and the mating plug and cable are illustrative.

### Amplifier mount

**Use this mount for either Piglet speaker and for Daddy with the 40 mm driver.** Daddy with a 66 mm driver uses its onboard amplifier. Leave the two small posts empty in that build. The four M4 shell inserts are separate.

[![Two heat-set inserts, M2 screws through the Adafruit PCB and the speaker wire exit](Renders/One-amp.png)](Renders/One-amp.png)

1. **Try the [pocket sample](One/PrusaSlicer/Piggy-Amp.3mf) first.** Print at 100%. Its open face points up. The full shell prints seam down, so check the two post faces again after removing supports. Older backs with two small pilot holes and no posts need the revised back for this mount. Keep your existing display half of the same size and USB version.
2. **Set the inserts before installing electronics.** With the grille down, fit two [Ruthex RX-M2x4 inserts](BOM.md#amplifier-fasteners) into the Ø3.2 mm bores on the raised posts. Use a narrow insertion tip, keep the inserts square and stop flush with the post faces. Let the plastic cool. Check that both posts support the board evenly.
3. **Prepare the leads off the mount.** Direct-solder flexible power and I²S leads to the pin row. Keep solder tails below the 3.2 mm gap underneath the board. Attach the speaker pair to the green terminal with the board free, observing polarity. Leave enough slack to lower the driver into place.
4. **Mount the board.** Point the green terminal towards the speaker opening and the components towards the display. Run the pair through the open side of the pocket. Fit two M2 × 6 mm pan-head machine screws directly through the PCB into the brass. Turn each in by hand. Stop if a screw bottoms out or the board flexes. The posts provide the spacing.
5. **Check closure.** Keep wires clear of the cone, gasket, USB trays and screw paths. Lay a straightedge across the seam to check terminal and wire height. Close the halves by hand before tightening. Verify the actual header and lead bends if you use plug-in connectors.

Adafruit’s [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) predates the [pre-soldered terminal block](https://www.adafruit.com/product/3006). The green block in the render is illustrative. The pocket provides 13.63 mm from the PCB face to the seam. A 12 mm high test block leaves 1.63 mm. Physical fit and wire bends still need testing.

### 66 mm direct mount

**Amazon trial fit** — [B07YYWKNY3](https://www.amazon.co.uk/dp/B07YYWKNY3) lists a 52 × 52 mm hole pattern and a 32 mm depth. [B07LGHBLXX](https://www.amazon.co.uk/dp/B07LGHBLXX) lists 52 mm spacing and a 33 mm depth. Check both axes on your driver. The M3 centres are 0.14 mm off each nominal hole centre on a centred 52 mm square. Test all four screws together in the [seat sample](One/PrusaSlicer/Piggy-Seat.3mf). Check that the heads bear on metal, the corners drop freely into the reliefs and the terminals and insulated wires clear the wall. The sample omits the grille. Check the moving surround against the Ø60.2 mm throat and the full cone travel in the final shell.

Measure from the fixed front rim to each ear. Add that setback to the compressed gasket thickness for the ear washer. The GF0668 measurements below are specific to that driver. Trial-fit the [3 mm rubber washers](BOM.md#66-mm-direct-mount) under all four ears. If they hold the rim off the seal or foul the screws, switch to foam cut to the measured gap. Avoid forcing the frame down with the screws. Subtract the ear, compressed washer and any head washer thicknesses from the screw length. Keep penetration below the 9 mm pocket depth with room for the tip. Test grip on the sample, using shorter screws if necessary. Stop if the rim cannot seal without touching the suspension or the frame needs forcing.

1. Dry-fit the [GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf) or your chosen [Sourcing Map driver](BOM.md#66-mm-direct-mount) through the relieved opening, with its terminals towards the tail. The internal shoulder is 51 mm from the seam on Daddy and 36 mm on Piglet. The driver has four mounting ears. Check hole alignment on the actual driver before applying force.
2. Place a soft gasket on the stationary rim. On the GF0668 STEP, the ears sit **1 mm behind the rim**. On Daddy the rim and ear faces sit 49.5 and 48.5 mm from the seam. On Piglet they sit 34.5 and 33.5 mm from the seam. Use **1.5 mm compressed at the rim and 2.5 mm compressed under each ear**. Measure the actual setback and add it to the compressed gasket thickness. All four ears should be supported before tightening. Keep the cone and surround clear. Connect and insulate the two-wire harness with the driver out, then lower it into the well.
3. Install four **M3 × 10 mm** pan-head machine screws through the ears into the brass inserts, tightening evenly across opposite corners. Stop if the frame bows. Check that the leads cannot rattle against the basket. On Piglet, connect the pair to the [external amplifier](Piglet/#amplifier-connection). On Daddy, connect the two speaker terminals to the Waveshare **SPK / H4** socket using a [locking 2-pin GH 1.25 mm harness](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3). The battery socket uses a different MX1.25 connector. Check the pinout before connecting. Pin 1 is positive and pin 2 negative. Keep both wires separate from ground. See the [board schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf).

### 40 mm adapter mount

[![Adafruit 3968 assembly for both pigs with four brass inserts in the grille seat and two in the adapter](Renders/One-adapter.png)](Renders/One-adapter.png)

1. Install the [amplifier](#amplifier-mount) and route the speaker pair first. Fit the [adapter](One/Print/Adapter.stl) against the same seat using four **M3 × 12 mm** pan-head machine screws into the same four inserts. The raised locating ring faces you. The two raised M3 bosses must lie horizontally so the screw heads clear the display half. Check that the flat face seals against the shoulder.
2. Place a thin gasket on the fixed rim and insert the [3968](https://www.adafruit.com/product/3968) into the 41.3 mm pocket. If the speaker has bare tabs, solder on a pair of flexible wires and insulate the joints before seating it. Route the pair clear of the two strap posts.
3. Lay a compliant pad against the magnet, clear of any vent. The strap leaves **25 mm** from the nominal driver front to its inner surface. Measure the actual assembly before fitting the pad. The 25 mm STEP leaves no nominal gap. A 21 mm driver leaves 4 mm and the [listed 20 mm version](https://www.adafruit.com/product/3968) leaves 5 mm before tolerances. For the deeper part use equal spacers under both posts to allow a compressible pad and check screw engagement. Avoid clamping the magnet hard.
4. Fasten the [strap](One/Print/Strap.stl) with two **M3 × 35 mm** pan-head machine screws through the 27.5 mm posts. Each reaches 7.5 mm into an 8 mm boss. Subtract the spacer thickness from 7.5 mm to find the reach. Up to 1.8 mm of spacers preserves full nominal coverage of the 5.7 mm insert. Verify the tips stay below the rear face and that the strap clears the USB neck during closure. Check the driver stays centred without rocking or stressing the frame.
5. Check the leads run freely beside the adapter. Use the P4 wiring below for Daddy or the [S3 wiring guide](Piglet/#amplifier-connection) for Piglet.

### 40 mm amplifier wiring

Leave the Waveshare **SPK / H4** socket empty. It carries amplified audio. The [MAX98357A breakout](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts) needs digital I²S signals. Use a five-wire harness to the board and a separate pair to the speaker.

| Source | Destination |
|---|---|
| Verified 5 V supply and common ground | VIN and GND |
| ESP32-P4 I²S bit clock, word select and data out | BCLK, LRC and DIN respectively |
| Amplifier + and − speaker terminals | 3968 + and − respectively. Keep both isolated from ground. |

Use **male** 2.54 mm contacts at Daddy’s female J3. Keep the male ends of three [pre-wired jumpers](BOM.md#electronics-and-power) for the signals. For power, the [Waveshare pinout](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3#pinout-definition) shows **3 (5 V) and 5 (GND)** next to each other along the odd row. Pin 4 is SDA. Use a separate 1×2 male pair with insulated power wires only after checking the current rating and available supply. Mark ground on the unkeyed plug and confirm polarity before connecting. Reserve pins 39 and 40 for the [optional LED](One/LED/).

Trim the five leads to leave a service loop and solder directly to the amplifier pads. Leave the loose header off. Clamp the two stripped speaker wires in the fitted screw terminal. No inline plug or crimp tool is needed.

This is a proposed connection. Check available GPIOs against the [board schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf) and your firmware before making the harness. Verify that USB power can handle the amplifier, display and radio together. The project includes no tested GPIO assignment or audio firmware.

## Display and tail

The four short ribs have **90° countersinks** for [M2.5 × 6 mm Phillips machine screws](BOM.md#shared-hardware). Measure the full length including the head. Earlier prints with full-height posts and flat seats take the original flat-bearing screws. Check which shape you printed before choosing hardware.

1. Clear the holes and dry-fit a screw in each rib. Expect about 3 mm of thread to project past the board seat. Check this against the actual standoff depth before assembly.
2. Insert the display from outside and support its frame. Keep pressure off the glass. With the seam open, start all four screws by hand from inside using a slim PH1 driver.
3. Tighten evenly in diagonal pairs, just enough to seat the board. Stop if a screw binds, the PLA spreads or the glass lifts. A tapered head can wedge the rib apart if overtightened.

Plug the elbow into USB TO UART with power disconnected. [Seat the socket between its two trays](One/USB.md#install), route the loop and check that the shells meet without force. Keep the cable clear of the speaker cone, camera flex and screw passages. Test plug insertion and withdrawal before tightening the case.

## Black eye inserts

Skip the grille-side black insert for the [LED version](One/LED/). The counts below assume standard shells.

Use the same [Pupil STL](One/Print/Pupil.stl) in either Ø10 mm recess. Each insert is Ø9.6 × 4 mm with a 0.9 mm round on the visible edge. The grille-side recess has a floor. The display-side recess opens into the camera bay. Install inserts before fitting any electronics.

1. **Without a camera**, print two [black pupils](One/PrusaSlicer/Piggy-Pupil.3mf). **With a camera**, print one for the grille side. Leave the display-side opening completely clear. A black cradle helps the lens blend in.
2. Print flat back down. Remove any first-layer flare. Dry-fit the insert in the [eye sample](One/PrusaSlicer/Piggy-Eye.3mf) first. Aim for a sliding fit. Use a strip of low-tack tape across the rounded front as a handle and temporary depth stop. The rear goes in first. Hold the front level with the pink lip. Pushing it to the bottom would leave one side deeply recessed and could drop the other insert into the camera bay.
3. Secure the **side wall** with two small dots of flexible adhesive tested on scrap PLA. Choose a peelable adhesive on the camera side if you plan to upgrade. Keep the adhesive out of the camera channel. Tape across the lip while it cures. Remove the tape and check each insert for movement from both directions where accessible. These are small parts. Leave them out if they can come loose during use.
4. To add a camera later, unplug and open the pig. Remove the display-side insert from behind with a blunt plastic tool before fitting the cradle. Clean away all adhesive, then check the sight line. Never push against an installed lens.

The [camera comparison](Renders/One-optic.png) shows the 3.5-inch kit reference. The real lens may sit at a different depth. Check the image for clipped corners before closing the case.

## Optional camera

For the [Pi Hut Mini 104802 prototype](One/PiMini/) use the dedicated cutaway and adapter checks before printing. The instructions below refer to the stock Waveshare camera path.

**Choose one of two interchangeable cradles.** Both use the same display half and key. The [4.3-inch kit](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-4.3) specifies an OV5647 option. Its mechanical archive omits the module. The **OV REF / 5647** marking identifies a fit based on [Waveshare’s 3.5-inch camera STEP](One/#camera-comparison). The same sensor can come on different flex assemblies. Check the actual 33875 part before printing the shells.

**Without a camera**, fit [a black pupil](#black-eye-inserts) in each unused eye and omit the cradle, key and wiring.

[![Section views showing the two movements into the eye and the retaining key](Renders/One-eye.svg)](Renders/One-eye.svg)

### Choose the cradle

| Engraving | Pocket and lens bore | When to use it |
|---|---|---|
| [OV REF / 5647](One/PrusaSlicer/Piggy-Cradle.3mf) | 9.1 mm and Ø8.0 mm | First choice for the 8.5 mm reference head. No side shims required. |
| [OV ADJ / 5647](One/PrusaSlicer/Piggy-CradleWide.3mf) | 10.4 mm and Ø8.4 mm | For a wider compact head or a tight print. Centre the head with three shims. |

The adjustable cradle assumes a square head with a centred lens, a 2.07 mm rigid shoulder depth, a barrel up to Ø7.6 mm and the same lens projection and flex path as the reference. Only the original 8.5 mm head has supplier CAD. The 9.2 and 9.8 mm examples are clearance checks. Check the actual connector and optical path separately.

[![Rear view showing the three shim positions and thickness examples](Renders/One-shims.svg)](Renders/One-shims.svg)

**OV ADJ only.** With the flared opening on the bench, measure the printed pocket and rigid camera head. Start with a shim thickness of `(pocket width − head width) / 2 − 0.15 mm`, including adhesive. For example, a 9.2 mm head in a 10.4 mm pocket takes three 0.45 mm shims. Cut three identical 5 × 2 mm strips of nonconductive shim stock. Stick the long edges parallel to the camera sides and top. Keep the adhesive on the carrier walls, off the seating shoulder and out of the flex exit. Centre the camera before applying the rear tape. If the fit binds, the lens touches or the corners lack support, stop and check dimensions.

### Test at the bench

1. Print the [eye sample](One/PrusaSlicer/Piggy-Eye.3mf), [chosen cradle](#choose-the-cradle) and [key](One/PrusaSlicer/Piggy-Key.3mf) at 100%. Clear supports from the eye sample. Use the new cradle and key together. Check both slides empty first. The cutaway omits the bottom of the coupler bay and the closing half. Hold the key in place during the trial.
2. Compare the rigid head, barrel and flex to the [dimensions](One/#camera-comparison). Check connector pitch, pin mapping, contact sides, insertion depth and latch clearance. First verify the kit camera streams directly on the bench. Disconnect power. [Check the extension pin by pin](One/Camera.md#bench-test) before connecting the short flex to the coupler and the extension to the board. Test streaming again before fitting anything. Power down and disconnect only the board end. Leave both coupler latches closed.
3. Stand the cradle on its flared face, **lettering towards the ears** when installed. Lower the camera lens first into the selected lens opening. The rigid corners should rest on the shoulder with the barrel free. Run the short flex out of the open bottom towards the feet. Centre the head and apply one 5 mm wide strip of thin insulating tape across the rigid back onto the two recessed side rails. Keep it off the flex and its components.
4. Try the assembly without foam first. Check the gap between the taped back and key. The nominal gap before tape is 1.75 mm and the printed parts can move. Start with a 5 × 5 mm piece of soft foam about 2 mm thick, trimmed to compress lightly. Attach it to the tape over the rigid head. Keep the exposed face smooth and free of adhesive. A pad stuck to the key catches in the entry slot.

### Install and remove

1. Leave the halves apart. Find **Camera entry** on the [open display half](Renders/One-inside.png). Support the connected coupler separately while sliding the loaded cradle straight in from the flat seam, lens towards the snout. Guide the coupler into the wider bay below at the same time. Keep the free extension loose.
2. Move both pieces **9 mm towards the snout**. Push on the cradle and support the coupler with blunt tweezers. Never pull on the flex. Check the lens stays centred. Slide the key in from the seam with its rounded corner leading against the foam. Stop if the key binds or the head shifts. The key should sit just below the seam. The other shell traps it.
3. Secure the coupler on removable insulating material in the full bay without bending the short flex. The planned centre is (−86.8, −31.395, 4.5) mm. Check the socket positions on the real coupler before sticking it down. The [short route](One/Route.csv) is 73.9 mm. The [loop](One/Loop.csv) allows 94 mm plus two assumed 3 mm insertions. The [102 mm trial route](One/Loop102.csv) allows 96 mm plus the same insertions. Trial the chosen extension with the display mounted and keep the reinforced ends straight. Connect the board end last. Check the image corners, focus, orientation and streaming with the key seated. Power down before closing.
4. To remove, unplug power, open the seam, release the board end and free the coupler. Use a temporary tape tab on the exposed end of the key to pull it straight out. Move the cradle and coupler 9 mm away from the snout before lifting both out. Release the coupler latches on the bench. Keep the camera covered when unused.

## Close and service

Route the harness through the open centre of the case, away from the tail, speaker cone and shell screws. Close the halves around the seated USB sleeve or the captured socket trays. Start all four **M4 × 50 mm** screws through the holes around the grille into the brass inserts. Tighten gradually by hand in a diagonal pattern. Check for a flat seam and four planted feet. The screen interface and music controls are illustrative. Test sound at low volume and confirm the microphones work with the case closed.

To service either driver, unplug the supply, remove the four case screws and open the seam slowly. Disconnect the harness before separating the halves fully. The grille stays with the back.

## Files and checks

See the [CAD checks](One/#verification), [rebuild instructions](One/#rebuild) and [PrusaSlicer settings](One/PrusaSlicer/).
