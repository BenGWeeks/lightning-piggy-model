# Piglet • 24-pin PCB camera trial

Use this **display half and 8° cradle** to try either Sourcing Map coupler or the slim [ADA4524](../). The outside, screen seat, back, slide key, speaker mounts and USB trays stay the same. A stock display half can still take the slim extender with the 8° cradle alone. The larger PCBs require the extra pocket here. This option is for the P1 S3 2-C only. Daddy has a 15-contact socket.

![Section and plan view of the two camera boards, their 100 mm ribbons and the USB loop](Fit.png)

## Print one sample first

| MK3S+ PLA project | Contents | Normal mode | PLA |
|---|---|---:|---:|
| [Eye test](Eye-test.3mf) | Cropped cheek and recess. Add the [cradle](../Piglet-Cradle8.3mf) and [key](../../PrusaSlicer/Piglet-Key.3mf) separately. | 1 h 58 min | 23.57 g |
| [Display only](Display-PCB.3mf) | Reuse the stock back. Print the 8° cradle separately. | 8 h 53 min | 132.95 g |
| [Full plate with YINGAYOU-106](Piglet-PLA-106-PCB.3mf) | Both halves, two 106 trays, two pupils, key and 8° cradle | 19 h 52 min | 281.72 g |
| [Full plate with Pimoroni CAB0909](Piglet-PLA-PCB.3mf) | Same with the CAB0909 trays | 19 h 41 min | 280.84 g |

PrusaSlicer 2.9.4, 0.4 mm nozzle, 0.20 mm layers, 100% scale. Leave the split faces down. Clear the support from behind the eye before fitting parts. Use the 66 mm speaker option for these plates. For a sound build disconnect the camera at J1 first. For video disconnect the amplifier harness and disable I²S. [Why the two builds are separate](../).

## Choose one coupler

| Amazon UK | Modelled size | Minimum nominal shell gap |
|---|---|---:|
| [B09VPHYT84](https://www.amazon.co.uk/dp/B09VPHYT84) · preferred | [21 across × 20 along the ribbon × 3 mm](https://m.media-amazon.com/images/I/31fP-bXbZEL.jpg) | 1.73 mm |
| [B0BCG2N25J](https://www.amazon.co.uk/dp/B0BCG2N25J) | 20 × 24 × 3.5 mm. Both possible socket directions checked. | 1.04 mm |

These are closed rectangular envelopes based on seller dimensions. Socket offsets and tracks need checking on real boards. Use the [BOM](../../../BOM.md#optional-eyes) for ribbon and insulation options. The kit’s 150 mm ribbons have 50 mm extra to store. Only the 100 mm length was modelled.

## Fit and route

1. Test the OV5640 directly in J1 and record the flex orientation. Disconnect all power. Check each socket accepts a 24-way, 0.5 mm pitch, 12.5 mm wide tongue with a 0.30 mm reinforced tip. Measure the latch depth, offset and reinforced length. The route assumes the J1 end can start bending after 3.9 mm. A longer stiffener can hit components.
2. Use spare ribbons and a continuity meter with the coupler isolated. Verify every contact reaches the same J1 position as the direct connection, with no shorts. Check exposed faces on both latches. The inline 4524 uses Type A. Neither PCB track layout is verified. Stop if the pin order differs.
3. Dry-fit the camera in the 8° cradle. Close both PCB latches outside the shell. Bring the assembly in from the seam about 9 mm behind the final position, then slide it towards the nose and fit the key. Leave the J1 end free. Check for a clear lens and no tension. The image will tilt 8°.
4. Insulate exposed pads. Support the blank side on a removable nonconductive shim sized to the actual gap. Tape the board body to the inside wall without covering latches or loading the flex. Verify retention with a gentle tug on the board. Remove the camera if the assembly can move.
5. Turn the loose ribbon under the board and back towards J1. Try the path with a paper strip first. Keep slack clear of USB, the seam and the key. Avoid creases, twisting against a stiffener or forcing the two halves together. Seat J1, fit USB last, then test the video with the shell loosely closed.

## What was checked

The stock display intersects the tilted PCB gauges by 3.07, 193.61 and 51.33 mm³ in the order shown above, including both larger orientations. The revised model clears an enlarged envelope with 0.5 mm extra width and length, 2.5–4 mm engagement and 2.8 mm either side of the tongue plane. The tightest static gap is **0.43 mm**. The entry and slide sweeps also clear the shell with the latches closed. The first turn has a separate 7 mm relief gauge.

The ribbon study assumes 3.2 mm engagement at both coupler sockets, R4 turns and a 100 mm centreline. Sampled gaps are about **0.39 mm** to nearby PCB parts and the 106 jacket, **1.23 mm** or more to the CAB0909 routes and **1.02 mm** or more to the display half. The study excludes the inside of J1. The two modelled edges can run up to 2.63 mm longer than the centre. A real flat strip must find its own path. These checks do not establish bend limits, latch operation, retention, fit or streaming.

[Editable SolidCraft assembly](Piglet-PCB.sc) · [Display STEP](Display-PCB.step) · [Display STL](Display-PCB.stl) · [Test STL](Eye-test.stl)

Use the [standard setup](../../#rebuild) and keep the [8° cradle files](../) alongside this folder. Run from the project root.

    python Source/piglet_pcb.py --cli solidcraft-cli
    python Source/check_piglet_pcb.py
    python Source/check_prints.py

To check supplier geometry and the saved project, export all eight bodies from Piglet-PCB.sc in assembly coordinates and run the following with the local Waveshare assets installed.

    python Source/check_piglet_pcb.py --hardware --assembly /path/to/export.step
