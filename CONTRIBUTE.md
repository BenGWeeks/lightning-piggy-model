# Contributing to Lightning Piggy Model

A photo of a real print, a measured clearance or a slicer preview can help as much as a CAD change. [Open an issue](https://github.com/BenGWeeks/lightning-piggy-model/issues/new) with the speaker option and part you tested.

## Share a fit or print report

Please include the details you have.

- **Design** — Model (P3 ROBOTECHY — Daddy or P1 ROBOTECHY — Piglet), speaker size, camera choice, version on the rear sole, part name and commit or download date.
- **Hardware** — Board revision, speaker diameter and depth, USB plug dimensions, cable diameter and which way the elbow points.
- **Print** — Printer, material, nozzle, layer height, orientation, supports and any slicer scaling.
- **Result** — What fitted, where it rubbed or sagged, and the measured gap or interference in millimetres. A photo with a ruler helps.

For a tail fit report, print the [split sample and trays](One/USB.md). Compare insertion depth with the socket loose and mounted, in both orientations.

For the [detachable tail](One/USB.md), report flange span, height and depth, neck width, external plug housing size and any difference in insertion depth with the trays fitted. Include the supplier and batch if known.

Crop wallet details, QR codes, personal information and private keys out of public screenshots.

## Change the model

Each case has its own `case_version` in [Piglet/design.json](Piglet/design.json) or [One/design.json](One/design.json). For a new shell revision, update that value, rebuild both halves and check the engraved letters in [check_prints.py](Source/check_prints.py). Review the new recess areas before updating the reference values. Render the underside with `python Source/soles.py` using the Blender environment and both sets of assembly STLs.

1. Fork the repository, create a branch and follow the [P3 ROBOTECHY — Daddy](BUILD.md#print-and-test) or [Piglet](Piglet/#assembly) build guide. Install the CAD dependencies with `python -m pip install -r requirements.txt` in a Python 3.12 virtual environment.
2. Change the source in [Source](Source/). Follow the SolidCraft rebuild steps for [P3 ROBOTECHY — Daddy](One/#rebuild) or [Piglet](Piglet/#rebuild). Check both speaker sizes and the SM66 trial envelope and the optional eye against the same two halves.
3. Regenerate the affected native, STEP, STL and 3MF files. Update the corresponding images, plate estimates and BOM. After changing the featured renders, run `sh Source/media.sh` with ImageMagick to refresh the [media kit](Media/). Preserve millimetres, the common assembly origin and split-face-down STL orientation. Use the supplier files listed in the [hardware checks](One/#hardware-and-renders).
4. Run the applicable checks from the repository root. For purchased parts, include the exact order code and a supplier STEP link. Record the model revision, placement and clearance result. Keep the supplier downloads and combined assemblies local. Inspect the first layers, bridges and any new overhangs in your slicer.
5. Open a pull request describing the problem, the changed dimensions and how you checked the result. Include a before-and-after image for visible changes. Distinguish CAD checks from physical tests and mention anything you could not verify.

Please leave printer-specific G-code, credentials and unrelated vendor assets out of the pull request. By contributing, you agree to share your changes under the project's [MIT licence](LICENSE).
