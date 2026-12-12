# Building Lightning Piggy

Use the two halves from [One](One/) for either speaker. The [bill of materials](BOM.md) lists the screws separately for the case, display and speaker. The case screw holes are visible on the grille side. The speaker screws are hidden inside.

## Print and test

1. Print the [shell joint test](One/PrusaSlicer/Piggy-Joint.3mf). The short block is the display side. The tall block is the back. Remove the brim and check that both bed faces meet flat. Test the insert and screw as described below.
2. Open the [seat](One/PrusaSlicer/Piggy-Seat.3mf) and [USB trial](One/PrusaSlicer/Piggy-Trial.3mf) separately as projects. The seat reproduces the shoulder, 84 mm bay entrance at the shoulder and four pilots. Try the speaker, gasket and screws before printing a shell. The seat has no grille and only the last 6 mm of the bay wall.
3. Try the unplugged USB elbow in the taller trial piece. Look for droop at the 9 mm bridge. Bring the mating faces together around the cable. Check the moulding can slide into place and the jacket can bend without pinching. The trial omits the board.
4. Print the [display](One/PrusaSlicer/Piggy-Display.3mf) and [back](One/PrusaSlicer/Piggy-Back.3mf) at 100%, flat centre seams down. Remove supports from the open side. Check the camera bay, pilots, amplifier recess, slots and mounting surfaces for debris. See the [plate settings](One/PrusaSlicer/).

## Shell inserts

[![Section showing the screw, brass insert, tip clearance and countersink](Renders/One-joint.svg)](Renders/One-joint.svg)

The [original Robotechy hardware](https://robotechy.com/products/lightning-piggy) fits the nominal geometry. This case uses four fastening points around the speaker. Each **M4 × 50 mm** screw crosses 40 mm of the back, spans the 6 mm brass insert and projects 4 mm into the relief. The 3 × 16 mm plastic screws from the earlier revision cannot reach the seam. Use the updated back and display half together.

1. With the electronics out, check the insert turns freely on the screw. The **Ø6 × 6 mm** knurled insert has a **Ø5.8 × 6 mm** pocket in the flat mating face of the short test block. Follow the insert supplier’s heat-setting instructions for PLA. Seat it square and flush, keeping the thread clear. Let it cool before loading it.
2. Put the flat faces together. Feed the screw from the curved side of the tall block and use the long arm of a **2.5 mm hex key**. Check that the countersunk head seats, the seam closes and the insert stays put when the screw is removed. Stop if the screw binds or the plastic bulges. Check the insert specification and printed hole before adjusting the CAD.
3. Repeat on the **four outer pockets of the display half** before fitting the screen. Leave the four internal speaker pilots in the back clear of brass. The [inside view](Renders/One-inside.png) shows the back half only.

## Speaker installation

[![Inside of the shared back, with the larger and smaller driver assemblies](Renders/One-inside.png)](Renders/One-inside.png)

Work with the back half open, grille towards the bench. Both cones face the grille. All speaker fasteners enter from the open seam. The four internal Ø2.6 mm pilots on a **52.2 mm square** are separate from the four outer shell fasteners. Test thread engagement in the sample first. The pilots take thread-forming screws for plastic.

### 66 mm direct mount

1. Dry-fit the [GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf) through the 84 mm opening, with its terminals towards the tail. The internal shoulder is 51 mm from the seam. The driver has four mounting ears. Check hole alignment on the actual driver before applying force.
2. Place a soft gasket on the stationary rim and equal-height pads under the four ears. The model allows 1.5 mm compressed. Keep the cone and surround clear. Connect and insulate the two-wire harness with the driver out, then lower it into the well.
3. Install four **3 × 10 mm** screws through the ears into the pilots, tightening evenly across opposite corners. Stop if the frame bows. Check that the leads cannot rattle against the basket. Connect to the Waveshare SPK header with the correct polarity. See the [board schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf).

### 40 mm adapter mount

1. Fit the [adapter](One/Print/Adapter.stl) against the same seat using four **3 × 12 mm** screws. The raised locating ring faces you. The two extra pilots lie horizontally. Check that the flat face seals against the shoulder.
2. Place a thin gasket on the fixed rim and insert the [3968](https://www.adafruit.com/product/3968) into the 41.3 mm pocket. Route its leads clear of the two strap posts.
3. Lay a compliant pad against the magnet, clear of any vent. The strap leaves **25 mm** from the nominal driver front to its inner surface. Measure the actual assembly before fitting the pad. The 25 mm STEP leaves no nominal gap and a 21 mm driver leaves 4 mm. For the deeper part use equal spacers under both posts to allow a compressible pad and check screw engagement. Avoid clamping the magnet hard.
4. Fasten the [strap](One/Print/Strap.stl) with two **3 × 35 mm** screws through its posts. Check the driver stays centred without rocking or stressing the frame.
5. Fit the MAX98357A on 3 mm insulating spacers with two M2 × 10 mm screws in the rectangular bay. Its components face the display. Confirm connector height and wiring clearance. Use its speaker terminals, leaving the board SPK header unused. See the [I²S wiring proposal](Rear-40/#how-the-audio-connects). Confirm power budget, pin selection and firmware on the bench.

## Display and tail

Insert the screen from outside. With the seam open, fit four M2.5 × 6 mm screws through the mounting ribs into the threaded board standoffs. Check the screw length against the board and avoid pressure on the glass.

Use the USB TO UART port with the elbow pointing towards the seam. The model allows a 14 × 13.4 × 11.6 mm plug body, 7 mm of insertion travel and a 4.2 mm cable following a 20 mm centreline bend. The split exit has 5.3 mm clear width with 45° roofs. This is a cable guide. Provide slack and external strain relief. A pre-coiled pink section gives the illustrated curl. The power lead connects directly to the board. Leave BAT empty.

## Optional camera

The [exploded view](Renders/One-assembly.png) shows the optional camera parts enlarged below the main assembly. The eye opening, cradle seat, cable bay and key channel are in every display shell. Without a camera, cover the opening from inside with an opaque black patch. With a camera, use the [cradle](One/Print/Cradle.stl) and [key](One/Print/Key.stl).

1. Bench-test the Waveshare OV5647 kit first. Verify sensor size, lens clearance, 15-pin 0.5 mm pitch, contact sides, coupler mapping, latch clearance and extension compatibility. The camera head and coupler were modelled from trial envelopes. The board STEP omits them.
2. Load the sensor facing the snout, flex down. Insert the carrier from the seam and move it towards the nose by about 9 mm. Slide the key behind the carrier with a compliant pad in its recess. Check the closing half traps the key without compressing the lens or flex.
3. Secure the coupler on an insulating pad in the bay. Its proposed centre is (−86.8, −31.395, 4.5) mm. The [short route](One/Route.csv) is 73.9 mm. The [service loop](One/Loop.csv) uses 94 mm plus two assumed 3 mm insertions. A 100 mm extension is a trial length. Check twist, strain and video before closing. Keep the camera covered when unused.

## Close and service

Route the harness through the open centre of the case, away from the tail, speaker cone and shell screws. Close the halves around the USB jacket. Start all four **M4 × 50 mm** screws through the holes around the grille into the brass inserts. Tighten gradually by hand in a diagonal pattern. Check for a flat seam and four planted feet. The screen interface and music controls are illustrative. Test sound at low volume and confirm the microphones work with the case closed.

To service either driver, unplug the supply, remove the four case screws and open the seam slowly. Disconnect the harness before separating the halves fully. The grille stays with the back.

## Files and checks

See the [current CAD, scripts and verification](One/). The [previous assembly guide](Previous-BUILD.md) covers retired nose-speaker and removable-grille designs.
