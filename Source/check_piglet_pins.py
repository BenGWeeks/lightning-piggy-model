"""Check both S3 schematic header maps and optionally Waveshare's demo archive."""

import argparse
import re
import zipfile

# Header positions start at 1. Supply pins have no GPIO number.
P1 = (None, 2, 4, 6, 16, 17, 18, 21, 8, 7, 10, 20, 19, None, None)
P2 = (None, None, None, 43, 44, 47, 48, 15, 13, 11, 12, 14, 9, None, None)
D = (12, 13, 15, 11, 14, 10, 7, 2)
SIGNALS = {
    "XCLK": 8,
    "PCLK": 9,
    "VSYNC": 6,
    "HREF": 4,
    "PWDN": 17,
    "SIOD": 21,
    "SIOC": 16,
}
CAMERA = set(D) | set(SIGNALS.values())
AUDIO = (P2[7], P2[8], P2[9])  # BCLK, LRC, DIN
V1_TRIAL = (P2[4], P1[6], P2[3])


def check_demo(path):
    with zipfile.ZipFile(path) as demo:
        for name in ("05_lvgl_camera/main/main.c", "09_lvgl_camera/09_lvgl_camera.ino"):
            matches = [n for n in demo.namelist() if n.endswith("/" + name)]
            if len(matches) != 1:
                raise ValueError(f"Expected one copy of {name}, found {matches}")
            src = re.sub(
                r"/\*.*?\*/|//[^\n]*",
                "",
                demo.read(matches[0]).decode(),
                flags=re.DOTALL,
            )
            pins = {
                k: int(v)
                for k, v in re.findall(r"#define\s+(\w+)_GPIO_NUM\s+(\d+)", src)
            }
            for i, gpio in enumerate(D):
                assert pins[f"Y{i + 2}"] == gpio
                assert re.search(rf"\.pin_d{i}\s*=\s*Y{i + 2}_GPIO_NUM\s*;", src)
            for signal, gpio in SIGNALS.items():
                assert pins[signal] == gpio
            print(name, "camera GPIOs match")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", help="local Waveshare demo ZIP")
    args = parser.parse_args()
    assert AUDIO == (15, 13, 11)
    assert [D.index(pin) for pin in AUDIO] == [2, 1, 3]
    print("Audio-only BCLK/LRC/DIN", AUDIO, "overlap camera D2/D1/D3")
    # Best case with UART0 released, preserving USB, touch and motion sensing.
    available = (set(P1) | set(P2)) - CAMERA - {None, 19, 20, 47, 48}
    assert available == set(V1_TRIAL) == {18, 43, 44}
    assert available - {18} == {43, 44}  # V2 CHG_DET
    print("Original board trial", V1_TRIAL, "V2 lacks a third free header GPIO")
    if args.demo:
        check_demo(args.demo)


if __name__ == "__main__":
    main()
