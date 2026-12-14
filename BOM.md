# Bill of materials

For one [P3 ROBOTECHY — Daddy](README.md) with the 4.3-inch P4, get the common parts, **one speaker option** and **a choice for each eye**. The [exploded view](Renders/One-assembly.png) shows the 66 mm build with the optional camera parts below it.

[UK shopping tables](#where-to-buy-in-the-uk) · [Fasteners and inserts](#fasteners-and-inserts) · [Build guide](BUILD.md)

## P1 ROBOTECHY — Piglet

For the **2-inch ESP32-S3**, start with the [Piglet print list](Piglet/#print-list) and [exploded view](Renders/One-piglet-assembly.png). The P3 ROBOTECHY — Daddy tables below describe the 4.3-inch P4. Only carry over the following items.

| Qty | Piglet part | Selection and fit |
|---:|---|---|
| 1 | [Waveshare ESP32-S3-Touch-LCD-2-C, SKU 29668](https://www.waveshare.com/esp32-s3-touch-lcd-2.htm?sku=29668) | The mechanical reference includes the OV5640. Check the [board revision](https://docs.waveshare.com/ESP32-S3-Touch-LCD-2) and the four rear posts. |
| 4 | [M2 × 4 mm countersunk machine screws](https://www.amazon.co.uk/dp/B0CJFPVYBP) | Accu DIN 965Z, Pozi drive. Prototype assumes 90°, Ø4 mm head and 4 mm overall. Verify thread, usable depth and head size on one post before fitting the display. |
| 1 set | [Shell hardware and power](#shared-hardware) | Use the four M4 × 50 screws, four brass inserts, one [extension with matching trays](#electronics-and-power), USB-C lead, supply and optional clip. Skip the P4 display and its M2.5 screws. |
| 1 | [66 mm driver](#66-mm-direct-mount) or [40 mm driver](#40-mm-adapter-mount) | Include [M3 inserts](#speaker-fasteners), gaskets, washers and the matching machine screws. Skip the P4 GH harness. Connect the driver pair to the amplifier output. |
| 1 set | MAX98357A for **either** speaker size | **Sound only.** Choose the [Adafruit 3006](https://www.adafruit.com/product/3006) reference or the [BTFO trial](#electronics-and-power). Add [amplifier fasteners](#amplifier-fasteners), one [locking five-wire pair](Piglet/#amplifier-connection), speaker wire and heat shrink. Leave J1 empty due to [shared camera pins](Piglet/Camera/#why-sound-and-camera-are-separate). |
| 1 set | Pink and black PLA, optional yellow PLA, adhesive and [tools](#tools-and-consumables) | Print two black pupils for the first build. |
| Optional | **Camera trial** with the 2-C kit OV5640, thin insulating tape, soft shim, one ADA4524 or a [PCB coupler with the alternate display](Piglet/Camera/PCB/), one compatible 24-way ribbon and the [8° insert](Piglet/Camera/) | Disconnect the amplifier. Skip speaker and audio hardware for a camera-only prototype. Keep the original key and one black pupil. No P4 camera parts or LED. |

## Where to buy in the UK

**Can I buy everything on Amazon UK?** The [66 mm build](#66-mm-direct-mount) with the [YINGAYOU-106 trial mount](One/USB106.md) and plain pupils has Amazon candidates for every row. The exact Pimoroni CAB0909 remains a separate order if using the standard trays. The optional camera extensions still need a fit and streaming test. For the 40 mm build, order the exact **Adafruit 3968** separately. No complete Amazon-only basket has been verified.

For either pig, buy the shared parts once, then choose a display, one speaker and the matching screws. Daddy with a 66 mm speaker uses the onboard amplifier. Piglet always needs the external amplifier for sound. Start with two black pupils if the camera hardware is undecided.

**Using the standard Pimoroni trays.** With the Amazon UK Sourcing Map speaker, add just the [CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) from Pimoroni for Daddy (£3.90). For Piglet, add [ADA3006](https://shop.pimoroni.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) to that same order (£9.60 combined before postage). Both showed in stock at the check. Amazon UK had two offers for the exact amplifier from £11.36 under **See all buying options**. Neither showed a Prime badge. This route assumes plain pupils, trial hardware and a compatible USB supply.

For **three sound Piglets**, one BTFO four-pack and one Lyeteung ten-pair pack cost **£17.28** together. That covers the amplifier and interconnect only. Test one before soldering the rest. Omit ADA3006 when using BTFO.

### Reading the supplier tables

UK offers checked **13 December 2026**. Piglet BTFO, Lyeteung and Type A ribbon prices checked **14 December**. **Prime** means the matching item showed a Prime badge in Amazon UK results. **Member** means the listing offered free delivery to Prime members without a confirmed badge. **Listed** means delivery eligibility was unconfirmed. Prices are snapshots for a pack, before any delivery charges. Recheck the selected variant, seller and delivery address. A dash means no verified listing in that column. The links in each row are alternatives. Check the notes for differences between parts.

### Electronics and power

| Part per pig | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| Daddy display × 1 | [P4 with OV5647](https://www.amazon.co.uk/dp/B0GQ9Y2T3Y) £51.99 · [P4 base](https://www.amazon.co.uk/dp/B0GQB5PY1X) £41.99 · Listed | — | — | — | Select one Waveshare 4.3″ P4. Match 33875 with camera or 33874 without. Confirm the packing list and rear posts. |
| Piglet display × 1 | [S3 with OV5640](https://www.amazon.co.uk/dp/B0F1YJSWPJ) £27.79 · **Prime** | — | — | — | Select ESP32-S3-Touch-LCD-2-C, 29668. Check the camera is included. |
| Internal USB-C extension × 1 | [YINGAYOU-106](https://www.amazon.co.uk/dp/B0GF6GF366) £9.98 · **Prime** | — | [CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) £3.90 | — | Choose one. The [standard trays](One/USB.md) take the 25 cm CAB0909. The 30 cm Left Right cable needs [106 trays](One/USB106.md) and, on Piglet with a 40 mm driver only, Strap106. |
| External lead × 1 | [AVOLT New Pink 2 m](https://www.amazon.co.uk/dp/B0DMPC34WZ) £18 · **Prime** | — | — | — | Optional colour. Reuse a straight USB-C plug that seats fully in the trial. |
| USB supply × 1 | [Anker 20 W UK](https://www.amazon.co.uk/dp/B095GNGP6S) £8.99 · Listed | [Ansmann UK](https://thepihut.com/products/ansmann-65w-usb-pd-travel-charger-uk-eu-us) | — | — | For a C-to-C lead. Confirm the supply's 5 V output, board requirements and startup under load. |
| 66 mm speaker × 1 | [Sourcing Map 32 mm deep, pair](https://www.amazon.co.uk/dp/B07YYWKNY3) £13.29 · **Prime** · [33 mm deep, pair](https://www.amazon.co.uk/dp/B07LGHBLXX) £14.39 · **Prime** | — | — | — | Choose one [66 mm option](#66-mm-direct-mount). Both Amazon packs contain two 8 Ω drivers. For three pigs buy two packs. Trial-fit one driver on the [seat sample](One/PrusaSlicer/Piggy-Seat.3mf) first. |
| Daddy 66 mm lead × 1 | [Elechawk GH kit](https://www.amazon.co.uk/dp/B07PBHN7TM) £14.99 · **Prime** | — | — | — | Reuse the supplied speaker plug or use the 2-way GH 1.25 mm shell with 150 mm pre-crimped wires. Extend and insulate both to reach roughly 220 mm. Check latch and polarity. |
| 40 mm speaker × 1 | [Grobo pair](https://www.amazon.co.uk/dp/B0H2LXFCD6) £9.99 · **Prime** | — | — | [3968](https://www.adafruit.com/product/3968) | Adafruit 3968 is the reference. Grobo is a **trial alternative** rated 4 Ω, 5 W. Its listing shows Ø40 × 20 mm. Check the stationary rim against the gasket, terminal clearance and magnet pad before assembly. |
| Amplifier × 1 when needed | [ADA3006](https://www.amazon.co.uk/dp/B01K5GCFA6) from £11.36 · Listed | [3006](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) · Sold out | [3006](https://shop.pimoroni.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) £5.70 | [3006](https://www.adafruit.com/product/3006) | Piglet with either driver or Daddy with 40 mm. Generic MAX98357A boards can move the mounting holes and terminal. Check regional stock. |
| Daddy amplifier signal leads × 3 | [Sourcing Map 300 mm](https://www.amazon.co.uk/dp/B0DZXMYF5W) £6.89 · **Prime** | [Adafruit 5018](https://thepihut.com/products/premium-female-male-extension-jumper-wires-10-x-12-300mm) | — | [5018](https://www.adafruit.com/product/5018) | 2.54 mm male–female jumpers for BCLK, LRC and DIN. Keep the male ends for Daddy’s 40 mm build. Trim to length and solder to the amplifier. |
| Daddy amplifier power plug × 1 | [Male strip](https://www.amazon.co.uk/dp/B0HC79CSZD) £4.99 · Listed | [Strip](https://thepihut.com/products/break-away-0-1-36-pin-strip-male-header-black-10-pack) · Sold out | — | [392](https://www.adafruit.com/product/392) | Daddy 40 mm only. Cut one 1×2 pair at 2.54 mm pitch for [J3](BUILD.md#40-mm-amplifier-wiring). The same strip can supply a separate pair for the LED. |
| Piglet alternative amp × 1 | [BTFO four-pack](https://www.amazon.co.uk/dp/B0HJW128D7) £10.29 · **Prime** | — | — | — | **Trial** in place of ADA3006. The [seller drawing](https://m.media-amazon.com/images/I/41+tW-d6cCL.jpg) gives 19 × 17 mm. Check MAX98357A markings, 12.7 mm mounting centres and terminal clearance on the [sample](One/PrusaSlicer/Piggy-Amp.3mf). |
| Piglet harness × 1 matched pair | [Lyeteung ten pairs](https://www.amazon.co.uk/dp/B0CBWZN11L) £6.99 · **Prime** | — | — | — | Prewired 5-way JST-SM style, 22 AWG, 150 mm each side. [Solder both ends](Piglet/#amplifier-connection). The latch joins the halves. Check lead gauge, insulation, current rating and pin order on arrival. No extra sockets, jumpers or crimp tool. |

### Fasteners and inserts

Quantities below cover one finished pig. For a trial set add one M4, four M3 and, if fitting an amplifier, two M2 inserts. **Current Daddy and Piglet backs** have Ø4.1 mm speaker pockets for M3 brass inserts. Use machine screws for the speaker. If you have already printed a Daddy back with Ø2.6 mm holes, follow the [earlier print notes](#earlier-daddy-prints) instead.

| Part | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| Shell inserts × 4 | [M4 × 6 × Ø6](https://www.amazon.co.uk/dp/B09MCVW4GQ) £6.79 · **Prime** | — | — | — | Original Sourcing Map brass. Avoid longer M4 variants. [Joint test](One/PrusaSlicer/Piggy-Joint.3mf). |
| Shell screws × 4 | [M4 × 50](https://www.amazon.co.uk/dp/B071JGL964) £6.59 · **Prime** | — | — | — | Black countersunk socket, Ø8 head, 2.5 mm hex drive. |
| Speaker inserts × 4 or 6 | [Valorada M3](https://www.amazon.co.uk/dp/B0HQ2V82KY) £6.79 · **Prime** | — | — | — | **Trial** with the Ruthex dimensions, 5.7 mm long × Ø4.6. Four in the back, plus two in the 40 mm adapter only. Check grip and knurl profile. |
| Amplifier inserts × 2 | [PATIKIL M2](https://www.amazon.co.uk/dp/B0DJ8YMKNJ) £4.39 · **Prime** | — | — | — | **Trial** 4 mm long × Ø3.5, 0.1 mm smaller than Ruthex. Test pull-out and rotation on the [amp sample](One/PrusaSlicer/Piggy-Amp.3mf) before using the shell. |
| Daddy display × 4 | [M2.5 × 6](https://www.amazon.co.uk/dp/B0FBMG9GWD) £3.99 · **Member** | — | — | — | DIN 965 Phillips, 6 mm overall including head. |
| Piglet display × 4 | [Accu M2 × 4](https://www.amazon.co.uk/dp/B0CJFPVYBP) £4 · **Member** | — | — | — | DIN 965Z, Pozi drive. Confirm 4 mm overall, head diameter and depth in the actual standoff. |
| 66 mm frame × 4 | [M3 × 10](https://www.amazon.co.uk/dp/B0FBMCQK5G) £3.69 · **Prime** | — | — | — | Phillips pan-head machine screws into M3 inserts. Check actual ear and gasket stack. |
| 40 mm adapter × 4 | [M3 × 12 brass](https://www.amazon.co.uk/dp/B0DKP69R8N) £4.59 · **Member** or [stainless](https://www.amazon.co.uk/dp/B076GKJVGY) £3.99 · Listed | — | — | — | DIN 7985 pan head, up to Ø6.2 mm. |
| 40 mm strap × 2 | [M3 × 35](https://www.amazon.co.uk/dp/B0FBMD6CP1) £3.99 · **Prime** | — | — | — | Pan head. Add [0.5 mm steel washers](https://www.amazon.co.uk/dp/B0B49NZBH7) **Prime** under both posts only when needed. Keep spacers equal, at most 1.8 mm per side. |
| Amplifier screws × 2 | [M2 × 6](https://www.amazon.co.uk/dp/B0FBMD7Y6G) £3.69 · **Prime** | — | — | — | Pan head, Ø3.7–4 mm. Check height ≤1.7 mm on the PCB. |

**Reference inserts.** [Ruthex M3 × 5.7](https://www.amazon.co.uk/dp/B08BCRZZS3) and [Ruthex M2 × 4](https://www.amazon.co.uk/dp/B088QJG676) both showed unavailable on Amazon UK at the check. Prefer those if already owned. The alternatives above have no physical fit test. The alternative [Prime M2 × 4 display screw](https://www.amazon.co.uk/dp/B0FMQ3KBCH) has a smaller Ø3.5 head and ambiguous length wording. Check seating and thread reach before substituting it.

### Filament, seals and assembly supplies

| Part | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| Pink PLA or PLA+, 1 kg | [OVERTURE PLA+ Pink · B09QGCKFWH](https://www.amazon.co.uk/s?k=B09QGCKFWH) · **Unavailable** · [OVERTURE High Speed PLA+ 2.0 Pink](https://www.amazon.co.uk/dp/B0GKP9QKX9) £16.99 · **Prime** · [eSUN Basic alternative](https://www.amazon.co.uk/dp/B0CR1DJRX7) £13.99 · **Prime** | [Daisy’s Pink](https://thepihut.com/products/daisys-pink-pla-filament-1-75mm-1kg) | — | — | 1.75 mm. The original OVERTURE link redirected to **01-Black**. Check the selected colour. High Speed PLA+ 2.0 is a different formulation. Choose the version supplied on a spool. |
| Optional colours | [Black](https://www.amazon.co.uk/dp/B0CR1DBBFN) · [Yellow](https://www.amazon.co.uk/dp/B0F99H9YND) · [Translucent red](https://www.amazon.co.uk/dp/B0GZVRSBR7) · Listed | [Black](https://thepihut.com/products/jet-black-pla-filament-1-75mm-1kg) · [Yellow](https://thepihut.com/products/brick-road-yellow-pla-filament-1-75mm-1kg) | — | — | Use scraps for the pupils. Yellow for MMU bolts, red only for Daddy’s diffuser. |
| 66 mm rim seal × 1 | [Sourcing Map EVA tape, 5 mm × 2 mm × 5 m](https://www.amazon.co.uk/dp/B07L6KP7GD) £4.49 · **Prime** | — | — | — | Trial option. Trim to the fixed rim width and form a [flat ring](#speaker-gaskets). One roll covers three pigs. |
| 66 mm ear washers × 4 | [PATIKIL M3 rubber washers, 12 pack](https://www.amazon.co.uk/dp/B0DFC9VNHV) £3.79 · **Prime** | — | — | — | Trial option. One pack covers three pigs. Verify [compression and screw clearance](#66-mm-direct-mount) before assembly. |
| 40 mm magnet pad or custom ear washers | [3 mm foam](https://www.amazon.co.uk/dp/B09KTSPFRX) £6.84 · Listed | [Foam tape](https://thepihut.com/products/double-sided-foam-tape-10m) | — | — | Cut to the measured gap if needed. Keep metal spacers off the ears. |
| Speaker and amp leads | [TUOFENG 24 AWG](https://www.amazon.co.uk/dp/B07G72FZCR) £15.99 · **Prime** | [Wire range](https://thepihut.com/collections/prototyping-wire-heat-shrink) | [Paired wire](https://shop.pimoroni.com/products/dual-silicone-wire-per-metre) | [Hookup wire](https://www.adafruit.com/product/1877) · Sold out | Allow a speaker pair and, with an amp, a separate power pair plus the three signal leads above. Verify wire and contact current ratings before using a header for power. |
| Insulation | [1 and 1.5 mm](https://www.amazon.co.uk/dp/B0BS9NVRK7) £5.49 · **Prime** · [larger sizes](https://www.amazon.co.uk/dp/B092VWZN4W) Listed | [Range](https://thepihut.com/collections/prototyping-wire-heat-shrink) | — | [4559](https://www.adafruit.com/product/4559) | Size each sleeve to its joint. For Piglet, the locking harness includes the power pair and three signals above. Use the loose 24 AWG wire for the speaker only. |
| Adhesive and desk clip | [Neutral RTV candidate](https://www.amazon.co.uk/dp/B0H973X37J) · [3–5 mm clips](https://www.amazon.co.uk/dp/B0HJ2JHNN2) · Listed | — | — | — | Check the adhesive is nonconductive, compatible with PLA and removable where needed. The clip anchors the external cable. |
| Insulating tape and shims | [5 mm polyimide](https://www.amazon.co.uk/dp/B01N12WALU) £3.99 · **Prime** · [low tack](https://www.amazon.co.uk/dp/B07QXLH9PL) Listed | [Polyimide](https://thepihut.com/products/polyimide-tape) · Sold out | — | — | Trim to 5 mm. Verify ≤0.1 mm for the camera. Cut shims and pads to fit. |
| Workshop supplies | [M2–M4 insert tips](https://www.amazon.co.uk/dp/B0F37ZWBYL) · [solder](https://www.amazon.co.uk/dp/B07R6J8DXH) · [spring clamps](https://www.amazon.co.uk/dp/B0002YYW3A) · Listed | [Solder](https://thepihut.com/products/antex-lead-free-solder) | — | — | Match the tips to the iron. Add soft pads to clamp jaws. Reuse [ordinary tools](#tools-and-consumables). |

### Optional eyes

| Part | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| Daddy red LED × 1 | [3 mm diffused](https://www.amazon.co.uk/dp/B0DHX6DD85) £4.99 · **Prime** | [3 mm red](https://thepihut.com/products/diffused-red-3mm-led-25-pack) · Sold out | — | [4202](https://www.adafruit.com/product/4202) | Adafruit is the reference. Check alternative flange and body in the eye sample. |
| Series resistor × 1 | [1 kΩ ¼ W](https://www.amazon.co.uk/dp/B0CL6XM7RD) £5.69 · **Prime** | [Choose 1 kΩ](https://thepihut.com/products/resistor-packs) | — | [4294](https://www.adafruit.com/product/4294) | Daddy LED only. Use one 1 kΩ resistor. |
| Straight 2.54 mm pins × 2 | [Single row](https://www.amazon.co.uk/dp/B0HC79CSZD) £4.99 · Listed | [Strip](https://thepihut.com/products/break-away-0-1-36-pin-strip-male-header-black-10-pack) · Sold out | — | [392](https://www.adafruit.com/product/392) | Cut as one pair for J3. |
| LED leads, 220 mm each | [30 AWG kit](https://www.amazon.co.uk/dp/B0FCY2ZXD5) £13.99 · Listed | [Black](https://thepihut.com/products/silicone-cover-stranded-core-wire-50ft-30awg-black) · Sold out · [Yellow](https://thepihut.com/products/silicone-cover-stranded-core-wire-50ft-30awg-yellow) | — | [Black](https://www.adafruit.com/product/2003) · [Yellow](https://www.adafruit.com/product/2004) | The Amazon kit specifies Ø0.8 mm and includes both colours. Check finished connections in the guide. |
| Daddy OV5647 extension | 100 mm [A](https://www.amazon.co.uk/dp/B0GFVWC3LW) or [B](https://www.amazon.co.uk/dp/B0FKBPFTN6) · Listed | — | — | — | **Hold.** 15 ways, 0.5 mm. No verified coupler. [21.85 × 20 mm board](https://www.amazon.co.uk/dp/B0GY7WS7GR) exceeds the 15 × 13 mm target. |
| Piglet trial coupler × 1 | — | [ADA4524](https://thepihut.com/products/24-pin-0-5mm-ffc-fpc-extender) £1 sold out | — | [4524](https://www.adafruit.com/product/4524) $0.95 | **Trial** with [8° cradle](Piglet/Camera/). For 0.30 mm flex. The straight position hits the shell. |
| Piglet compact PCB × 1 | [Sourcing Map two-pack](https://www.amazon.co.uk/dp/B09VPHYT84) £7.29 · **Prime** | — | — | — | Preferred PCB trial. [21 × 20 × 3 mm](https://m.media-amazon.com/images/I/31fP-bXbZEL.jpg). Requires the [PCB display half](Piglet/Camera/PCB/) and 8° cradle. Check the contact map before choosing the ribbon. |
| Piglet larger PCB × 1 | [Sourcing Map kit](https://www.amazon.co.uk/dp/B0BCG2N25J) £9.99 · **Prime** | — | — | — | Alternate 20 × 24 × 3.5 mm trial in the same PCB half. The kit includes 150 mm Type A ribbons. The routing study uses a separate 100 mm ribbon. |
| Piglet trial ribbon × 1 | [Type A 100 mm, ten](https://www.amazon.co.uk/dp/B09R9T4D57) £6.59 · **Prime** or [five](https://www.amazon.co.uk/dp/B0F4JTNVHG) £4.79 · check delivery | — | — | — | 24 contacts, 0.5 mm pitch, same side. [12.5 mm wide](https://m.media-amazon.com/images/I/3175hXfXMqL.jpg), matching the camera tongue. Check 0.30 ± 0.03 mm reinforced tips, continuity, route and streaming. |
| Piglet alternatives on hold | [Sourcing Map coupler](https://www.amazon.co.uk/dp/B07SXRTD52) £7.99 · **Prime** · [Type B, five](https://www.amazon.co.uk/dp/B0FKBS8JSG) £4.59 · Listed | — | — | — | No confirmed drawing or contact mapping for this coupler. Type B has opposite faces. Avoid it with ADA4524. |

For **three camera trials**, choose three couplers and one compatible pack of ribbons. Two compact PCB packs cover three pigs with one spare. If only one pack is available, use one larger kit for the third and verify each style separately. Both PCB options were listed on Amazon UK on 14 December 2026. No matching PCB was verified at The Pi Hut, Adafruit or Pimoroni. The [SB Components inline extender](https://shop.sb-components.co.uk/products/24-pin-0-5mm-ffc-fpc-extender) is another source for the slim option. The 2-C kit includes the camera with its short flex only. Daddy uses a different 15-way interface.

### Outstanding fit checks

- **Pimoroni speakers** · No exact match found for Adafruit 3968 or Same Sky GF0668. The [40 mm mini speaker](https://shop.pimoroni.com/products/mini-speaker-4-3w?variant=2976551927818) has a square frame with 32.5 mm mounting centres. The [3-inch speaker](https://shop.pimoroni.com/products/3-speaker-4-3w?variant=380549926) has 60 mm centres. Neither fits the existing mounts directly.
- **USB-C** · [Pimoroni](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) specifies a 250 mm extension. The [Amazon 300 mm flat cable](https://www.amazon.co.uk/dp/B0FQNPK1SQ) has different routing and unverified flange dimensions. The [YINGAYOU 300 mm cable](https://www.amazon.co.uk/dp/B0GF6GF366) shows a 25 × 10.2 × 5 mm flange. That is 0.8 mm taller than the [9.4 mm tray seat](One/USB.md#adjust-the-fit). Use the [separate 106 trays](One/USB106.md) and test the longer route. Skip the flat cable. Check [socket, elbow and both plug orientations](One/USB.md) with actual parts.
- **Camera** · Test the included camera directly. The options above are leads for investigation. The sensor name and pin count alone cannot establish compatibility. Fit a second printed pupil until the extension passes a streaming test.

### Earlier Daddy prints

Check the four speaker posts and tail opening independently. Skip this section for new prints.

- **Ø2.6 mm speaker holes, 9 mm deep** · The [older 66 mm mount](https://github.com/BenGWeeks/lightning-piggy-model/blob/f7eb7f4c74abd8d558d142c57664dd253a3eb1da/BOM.md) takes four 3 × 10 mm thread-forming screws directly into plastic. Omit the speaker inserts and M3 machine screws for this back. [Black self-tapping pan-head screws](https://www.amazon.co.uk/dp/B0DJP24WLY) are a trial option. The pack contains 100 and the listed heads are Ø5.3 mm. Check that the head covers the frame hole, the tip projects less than 9 mm beyond the compressed washer and frame, and the screw grips a spare printed pilot before fitting. The shell joint still uses four M4 × 50 mm screws and M4 brass inserts.
- **Fixed cable exit** · The [pink 2 m BASESAILOR right-angle USB-C lead](https://www.amazon.co.uk/dp/B0CRTWWKKM) is braided. Check the elbow and jacket in the [original trial piece](https://github.com/BenGWeeks/lightning-piggy-model/blob/f7eb7f4c74abd8d558d142c57664dd253a3eb1da/One/Print/Trial.stl) before assembly. The [split sleeve](https://github.com/BenGWeeks/lightning-piggy-model/blob/f7eb7f4c74abd8d558d142c57664dd253a3eb1da/BUILD.md#usb-c-strain-relief) uses 8 mm of [Ø4 mm ID × Ø8 mm OD silicone tubing](https://www.amazon.co.uk/dp/B0CXPTY8T3) for a nominal Ø4.2 mm jacket. Plug clearance and grip are unverified. The current [USB extension shells](One/USB.md) use the matching trays instead.

### Other suppliers and alternatives

| Supplier | Item | When to use |
|---|---|---|
| [Waveshare](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | ESP32-P4-WIFI6-Touch-LCD-4.3 | Choose 33874 without camera or 33875 with the OV5647. |
| [OpenELAB](https://openelab.io/products/waveshare-esp32-p4-wifi6-4) | Waveshare 33875 camera bundle | Alternative to ordering the same kit from Waveshare. Check UK delivery. |
| [DigiKey UK](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/GF0668/304440) | Same Sky GF0668 and [AGHGH28K305 pre-crimped leads](https://www.digikey.co.uk/en/products/detail/jst-sales-america-inc/AGHGH28K305/6009450) | [66 mm option](#66-mm-direct-mount). Buy the leads only if making the harness. See the [Molex ribbon options](One/Camera.md#extension-for-the-kit-camera) separately for camera builds. |
| [TME](https://www.tme.eu/gb/details/ghr-02v-s/raster-signal-connectors-1-25mm/jst/) | JST GHR-02V-S two-pin housing | Only if making the 66 mm speaker harness from individual leads. |

AVOLT and Same Sky provide the cable and speaker specifications. [Robotechy’s original kit](https://robotechy.com/products/lightning-piggy) is the reference for the case fasteners. No separate orders from those three are needed.

## Printed parts

| When | Qty | Parts | PLA estimate |
|---|---:|---|---:|
| Every build | 1 set | [Display](One/Print/Display.stl), [back](One/Print/Back.stl) and [two trays](One/PrusaSlicer/Piggy-Tray.3mf) | 522.27 g |
| Raised LED version | 1 set | Replace Back with the [seven-part plate](One/LED/PrusaSlicer/Piggy-USB-Back-LED-Camera-Bolt.3mf). Includes the open pupil, cap, forked key and camera parts. | 538.89 g including display and trays |
| 40 mm speaker only | 1 each | [Adapter](One/Print/Adapter.stl) and [Strap](One/Print/Strap.stl) | 19.57 g |
| Black eyes | 0–2 | [Pupil](One/Print/Pupil.stl) in black PLA. One per unoccupied eye. | 0.35 g each |
| Camera only | 1 + 1 | [Reference](One/Print/Cradle.stl) or [adjustable](One/Print/CradleWide.stl) cradle, plus the same [key](One/Print/Key.stl) | 3.8 g or 3.7 g |
| Camera fit check | 1 | [Eye cutaway](One/PrusaSlicer/Piggy-Eye.3mf) | 20.1 g |
| Recommended fit checks | 1 each | [Joint](One/PrusaSlicer/Piggy-Joint.3mf), [Seat](One/PrusaSlicer/Piggy-Seat.3mf) and [USB trial](One/PrusaSlicer/Piggy-Trial.3mf) | 55.85 g |

For the [matching yellow forehead and grille bolts](One/Bolt/), replace the two shell projects with their MMU versions. Allow about **537.0 g pink and 22.0 g yellow PLA** for the detachable shells, including purge towers. Add the socket trays. Allow extra for loading and tuning. There is no separate badge or glue.

**Printing both sizes?** One full 1 kg spool covers the [standard Daddy shells and trays](One/PrusaSlicer/) at 522.27 g and the [Piglet 66 mm plate](Piglet/PrusaSlicer/Piglet-PLA.3mf) at 280.80 g. That leaves about **197 g** for test pieces, accessories and reprints. These are slicer estimates for the single-colour PLA projects. Check the temperature range on the spool when using PLA+.

## Shared hardware

| Qty | Shared component | Fit notes |
|---:|---|---|
| 1 | [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | Choose **33874** without camera or **33875** with OV5647. Check the four rear standoffs. Both microphones and the 8 Ω speaker amplifier are onboard. |
| 4 | [Screws City G07B 2.5x6_20](https://www.amazon.co.uk/dp/B0FBMG9GWD), DIN 965 Phillips countersunk machine screws | Display ribs only. M2.5 × 0.45, **6 mm overall including head**, 90° seat, Ø4.4–4.7 mm head. One pack of 20. [Check the fit before tightening](BUILD.md#display-and-tail). |
| 4 | [M4 × 50 mm black countersunk hex socket screws](https://www.amazon.co.uk/gp/product/B071JGL964) | Shell joint. Length includes the head. Check Ø8 mm, 90° head geometry. |
| 4 | [M4 brass heat-set inserts](https://www.amazon.co.uk/gp/product/B09MCVW4GQ) | Ø6 mm outside × 6 mm long, threaded through. Fit flush in the display half. Allow one spare for the [joint test](One/PrusaSlicer/Piggy-Joint.3mf). |
| 1 | [Pimoroni CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) or [YINGAYOU-106](https://www.amazon.co.uk/dp/B0GF6GF366) | 25 cm or 30 cm respectively. Use the matching tray pair. |
| 1 | External USB power cable | Straight USB-C plug at the pig. Check the moulded housing in the trial. |
| 1 | Compatible USB power source | Check startup and playback under load with the chosen lead. Leave BAT empty. |
| 1 recommended | External cable clip sized for the lead | Anchor the lead at the desk with slack while testing socket retention. |

**Detachable tail prototype** · Buy one internal extension and one external lead with a straight USB-C plug at the pig. Choose your own length and colour. The 18 × 11 mm opening has 4 mm corner radii. Aim for a rounded 14 × 8 mm plug housing. Check the [split trial and trays](One/USB.md) before the full print. Set the supplied M3 bolts aside. Thin nonconductive shims are optional. Check the actual fit and elbow before printing both halves. The extension is outside the standard [USB Type-C cable assemblies](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=37). Check the chosen combination in both orientations under load.

**Smooth pink lead, optional** · [AVOLT Cable 1, New Pink, 2 m on Amazon UK](https://www.amazon.co.uk/dp/B0DMPC34WZ). Choose USB-C to USB-C. Check for SKU `C1CCI1002OP` or EAN `7350103843985` if the listing offers multiple variants. The [manufacturer’s dimensions](https://avolt.com/en-ie/products/new-cable-1-usb-c-usb-c-new-pink) informed the [CAD clearance check](One/USB.md#digital-checks-and-rebuild). Confirm availability and physical fit before assembly. Any compatible lead that passes the trial can be used.

The [Waveshare packing list](https://www.waveshare.com/product/iot-communication/short-range-wireless/esp32-p4-wifi6-touch-lcd-4.3.htm) includes a small 8 Ω speaker with a short lead. Test the board with it first. To reuse the plug for the 66 mm build, disconnect power, unplug the lead, mark polarity and desolder it from the small speaker. Extend both wires and heat-shrink each joint separately. The replacement drivers below are separate purchases. The two socket trays fit inside the case. No separate clamp screws, battery or external microphones are required.

[Robotechy’s original kit](https://robotechy.com/products/lightning-piggy) lists two screws, two pre-installed inserts and the key. The M4 screw and insert links above are the shop’s original hardware references. Check the selected variants before ordering. You can reuse the two original screws and add two matching ones. Use four fresh inserts for a new print. The [section drawing](Renders/One-joint.svg) shows why the Ø6 mm insert uses a Ø5.8 mm printed hole.

## Speaker fasteners

Both speaker mounts were designed for the **Ruthex RX-M3x5.7** insert. Buy **four for a 66 mm driver** or **six for a 40 mm driver** including its two strap mounts. Allow four more for the [seat trial](One/PrusaSlicer/Piggy-Seat.3mf). The amplifier and shell have separate M2 and M4 hardware.

| Part | Sources | Fit |
|---|---|---|
| Ruthex RX-M3x5.7 brass heat-set inserts | [Amazon UK reference](https://www.amazon.co.uk/dp/B08BCRZZS3) · [Ruthex STEP](https://www.ruthex.de/en/pages/cad-daten) | M3 × 0.5 thread, Ø4.6 × 5.7 mm knurl envelope. Choose the standard version. [Install flush](BUILD.md#speaker-inserts). |

Use M3 × 0.5 pan-head machine screws measured under the head. See [availability and substitutes](#fasteners-and-inserts). Verify the screw length, Ø6.2 mm maximum head and actual ear thickness. Older Ø2.6 mm pilot backs take their original plastic screws.

## Speaker gaskets

Use one flat foam ring per speaker. Start with 2 mm soft foam including adhesive and aim for about 1.5 mm installed. Measure the stationary rim before cutting. Stop if the frame bows, the seal lifts or the foam touches the moving surround.

**Tape for the 66 mm trial.** Cut a length of [5 mm wide EVA tape](https://www.amazon.co.uk/dp/B07L6KP7GD) slightly longer than the rim circumference. With the backing on, trim it lengthwise to fit the fixed rim. The reference ring is only 1.5 mm wide. Lay the strip flat without stretching it and trim the ends so they meet without a gap or overlap. Try a sheet-cut ring if the tape wrinkles or lifts.

**Sheet alternative for either size.** Print the [A4 cutting guide](One/Gaskets.pdf) at actual size and measure the 100 mm scale bar. The [SVG](One/Gaskets.svg) uses millimetres. Cut the inside first from [black A4 EVA](https://www.amazon.co.uk/dp/B0074GOFRW) or [self-adhesive EVA](https://www.amazon.co.uk/dp/B0C24888Y6). Check softness and compression on a scrap.

The GF0668 CAD rim spans Ø60–64 mm and the shell opening is Ø60.2 mm. The Adafruit 3968 CAD rim spans Ø36–40 mm and its adapter opening is Ø35 mm. The patterns allow for these edges when centred. Measure the actual rim before cutting for either Sourcing Map driver. Neither seat has a retaining groove for a round O-ring.

## 66 mm direct mount

Choose **one** 8 Ω driver per pig. Daddy uses the onboard amplifier. Piglet needs one [Adafruit 3006](#electronics-and-power) per pig. The two Sourcing Map options share the nominal 52 mm mounting pitch. Both are untested alternatives to the GF0668. Their 5 W rating describes power handling. It does not predict loudness.

| Qty | Item | Fit and wiring |
|---:|---|---|
| 4 | [M3 heat-set inserts](#speaker-fasteners) | Four in the back for either 66 mm driver. |
| 1 | [Same Sky GF0668](https://www.sameskydevices.com/product/resource/gf0668.pdf) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/same-sky-formerly-cui-devices/GF0668/304440) | 8 Ω, 3 W nominal, 5 W maximum. Marked GF0668 on the back. |
| 1 alternative | [Sourcing Map B07YYWKNY3](https://www.amazon.co.uk/dp/B07YYWKNY3) · Amazon UK, pack of two | 8 Ω, 5 W, 66 × 66 × 32 mm, Ø38 mm magnet. Listed hole centres 52 × 52 mm. Check [frame, rim and terminal clearance](BUILD.md#66-mm-direct-mount) before assembly. |
| 1 alternative | [Sourcing Map B07LGHBLXX](https://www.amazon.co.uk/dp/B07LGHBLXX) · Amazon UK, pack of two | 8 Ω, 5 W rated, 33 mm high, Ø37.5 mm magnet. Listed hole spacing 52 mm. [Check the ears and washers](BUILD.md#66-mm-direct-mount) before printing either shell. |
| 4 | [M3 × 10 mm pan-head machine screws](https://www.amazon.co.uk/dp/B0FBMCQK5G) | Heads up to Ø6.2 mm. Check length and head coverage on the actual frame. |
| 4 | [PATIKIL rubber washers](https://www.amazon.co.uk/dp/B0DFC9VNHV) or custom foam washers | Trial size 3 mm ID × 8 mm OD × 3 mm thick. Check each M3 screw passes freely and the washer sits flat. If the rubber binds or is too stiff, cut foam to the measured gap with a 3.6 mm bore and about 7.5 mm OD. [Check the tab height](BUILD.md#66-mm-direct-mount). |
| 1 | [Soft rim gasket](#speaker-gaskets) | GF0668 Ø63.6 mm outside × Ø60.6 mm inside, about 1.5 mm compressed. Measure each Sourcing Map rim separately. |
| 1 | **Two-wire speaker lead** | Daddy uses a 2-pin GH 1.25 mm plug at SPK / H4. Allow about 220 mm including slack. On [Piglet](Piglet/#amplifier-connection) run the pair from the amplifier screw terminal to the speaker tabs. |
| 2 | Short heat-shrink sleeves | Insulate the two speaker terminations separately. Mark the positive wire. |

To keep Daddy’s supplied speaker intact, use the [pre-crimped GH kit](#electronics-and-power) or make a lead using one [JST GHR-02V-S housing](https://www.tme.eu/gb/details/ghr-02v-s/raster-signal-connectors-1-25mm/jst/) and two [AGHGH28K305 pre-crimped leads](https://www.digikey.co.uk/en/products/detail/jst-sales-america-inc/AGHGH28K305/6009450). Each lead is one black conductor with contacts at both ends. Keep one contact per wire and trim the speaker ends to suit. Identify polarity against the supplied plug and [schematic](https://files.waveshare.com/wiki/ESP32-P4-WIFI6-Touch-LCD-4.3/ESP32-P4-WIFI6-Touch-LCD-4.3-schematic.pdf). Verify latch fit and pin order on the actual board.

## 40 mm adapter mount

| Qty | Item | Fit and wiring |
|---:|---|---|
| 6 | [M3 heat-set inserts](#speaker-fasteners) | Four in the back and two in the adapter. |
| 1 | [Adafruit 3968](https://www.adafruit.com/product/3968) | 4 Ω, 5 W. Adafruit removed the red and black leads in the 2024 revision. Allow a pair of flexible wires and heat shrink. Solder to the bare tabs or extend any fitted leads. |
| 1 | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) | Current version includes the speaker terminal block and optional header. Direct-solder the signal leads or check the connector and wire height. On Daddy leave SPK empty. |
| 1 set | [Amplifier wiring](#electronics-and-power) | Piglet uses the [locking five-wire pair](Piglet/#amplifier-connection) counted above. Daddy uses three signal leads and a two-pin power connector. [Check Daddy’s I²S pins and power budget](BUILD.md#40-mm-amplifier-wiring). |
| 4 | [M3 × 12 mm pan-head machine screws](https://www.amazon.co.uk/dp/B0DKP69R8N) | Adapter to shell. Heads up to Ø6.2 mm. Check length and head coverage on the actual frame. |
| 2 | [M3 × 35 mm pan-head machine screws](https://www.amazon.co.uk/dp/B0FBMD6CP1) | Strap to adapter. Heads up to Ø6.2 mm. Check length and head coverage on the actual frame. |
| 1 set | [Amplifier fasteners](#amplifier-fasteners) | Count once per amplifier. |
| 1 | [Soft rim gasket](#speaker-gaskets) | Ø39.6 mm outside × Ø36.6 mm inside, about 1.5 mm compressed. |
| 1 | Compliant magnet pad | Adafruit lists 20 mm height. The reference STEP is 25 mm deep. Measure the driver and strap gap first. Keep any vent clear. |
| 2 if needed | Matching strap spacer washers | For a 25 mm deep driver, provide room for the pad and check screw engagement. |

## Amplifier fasteners

Use one set for **Piglet with either speaker** or **Daddy with the 40 mm speaker**. The [two printed posts](BUILD.md#amplifier-mount) replace the loose spacers. See [availability and substitutes](#fasteners-and-inserts). Confirm the listed dimensions before ordering.

| Qty | Item | Fit |
|---:|---|---|
| 2 | [Ruthex RX-M2x4 brass heat-set inserts](https://www.amazon.co.uk/dp/B088QJG676) | M2 × 0.4 thread, Ø3.6 × 4 mm body. Check the [manufacturer’s dimensions and STEP](https://www.ruthex.de/en/products/ruthex-gewindeeinsatz-m2-70-stuck-rx-m2x4-messing-gewindebuchsen). Allow two spare inserts for the [test print](One/PrusaSlicer/Piggy-Amp.3mf). |
| 2 | [M2 × 6 mm Phillips pan-head machine screws](https://www.amazon.co.uk/dp/B0FBMD7Y6G) | M2 × 0.4, 6 mm under the head, head up to Ø4 × 1.7 mm. Check with the amplifier PCB before tightening. |

## Optional red LED eye

On Daddy only, use the [LED back with open holder or diffuser](One/LED/) instead of the standard back and grille-side pupil. For yellow bolts, select the [combined LED and MMU3 shell projects](One/Bolt/#add-the-red-eye) instead. Keep one black pupil for the display side or omit both pupils with a camera. The red LED in the mixed pack has a [dimensioned drawing](https://cdn-shop.adafruit.com/product-files/4202/C176-001_Fedy____FD-3AR40-1.pdf). Test the actual LED in the printed sample before making the shell.

| Qty used | Item | Purpose |
|---:|---|---|
| 1 | [Adafruit 4202](https://www.adafruit.com/product/4202), red FD-3AR40-1 from the diffused 3 mm pack | Red indicator behind the closed face |
| 1 | [Adafruit 4294](https://www.adafruit.com/product/4294), 1 kΩ ¼ W | In series between GPIO48 and the anode |
| 1 pair | [Adafruit 392](https://www.adafruit.com/product/392), cut two straight male pins together | Removable 2.54 mm plug for J3 |
| 220 mm each | [Yellow 2004](https://www.adafruit.com/product/2004) and [black 2003](https://www.adafruit.com/product/2003) silicone stranded wire, 30 AWG, Ø0.8 mm | Signal and ground, trim to fit |
| Short lengths | [Adafruit 4559](https://www.adafruit.com/product/4559) heat-shrink assortment | Insulate joints individually. Check finished joint sizes. |
| About 1.1 g | [Translucent red PLA, 1.75 mm](https://www.amazon.co.uk/dp/B0GZVRSBR7) | Test light transmission through 1.2 mm of the chosen filament. |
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
