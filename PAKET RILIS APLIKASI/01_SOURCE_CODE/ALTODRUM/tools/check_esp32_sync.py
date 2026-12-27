#!/usr/bin/env python3
"""Check that the ESP32 firmware and Android app stay in sync."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


proto = read("esp32-firmware/include/protocol.h")
main = read("esp32-firmware/src/main.cpp")
trig_h = read("esp32-firmware/include/trigger.h")
parser = read("android-app/app/src/main/java/com/altomedia/altodrum/PacketParser.java")
activity = read("android-app/app/src/main/java/com/altomedia/altodrum/MainActivity.java")
trigger = read("android-app/app/src/main/java/com/altomedia/altodrum/Trigger.java")
drum = read("android-app/app/src/main/java/com/altomedia/altodrum/DrumView.java")
wiring = read("documentation/hardware-wiring.md")
tutorial = read("TUTORIAL_ESP32_PIEZO.txt")

errors = []


def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    if not ok:
        errors.append(name)


def const(src, name):
    m = re.search(rf"\b{name}\s*=\s*(0x[0-9A-Fa-f]+|\d+)", src)
    return int(m.group(1), 0) if m else None


sync = const(proto, "SYNC")
ver = const(proto, "VERSION")
hit = const(proto, "HIT")
status = const(proto, "STATUS")
sensors = const(proto, "SENSORS")
frame = const(proto, "FRAME")
fw = const(main, "FW_VERSION")

check("protocol constants present", None not in (sync, ver, hit, status, sensors, frame))
check("SYNC = 0xA5", sync == 0xA5)
check("protocol version = 1", ver == 1)
check("HIT = 1 / STATUS = 2", hit == 1 and status == 2)
check("sensor count = 12", sensors == 12)
check("frame length = 12", frame == 12)
check("firmware version present", fw is not None and fw >= 1, f"v{fw}")

m = re.search(r"PINS\s*\[[^\]]*\]\s*=\s*\{([^}]*)\}", main)
pins = [int(x) for x in re.findall(r"\d+", m.group(1))] if m else []
check("firmware pin table", len(pins) == sensors, str(pins))

m = re.search(r"Serial\.begin\((\d+)\)", main)
baud = int(m.group(1)) if m else None
m = re.search(
    r"setParameters\(\s*(\d+)\s*,\s*8\s*,\s*UsbSerialPort\.STOPBITS_1\s*,\s*UsbSerialPort\.PARITY_NONE\s*\)",
    activity,
)
app_baud = int(m.group(1)) if m else None
check("baud 921600 (firmware/app)", baud == app_baud == 921600, f"{baud}/{app_baud}")

check("app frame buffer 12", "new byte[12]" in parser)
check("app SYNC 0xA5", "0xA5" in parser)
check("app protocol version 1", re.search(r"f\[1\]\s*==\s*1", parser) is not None)
check("app HIT/STATUS types", re.search(r"f\[2\]\s*==\s*1\s*\|\|\s*f\[2\]\s*==\s*2", parser) is not None)
check("app sensor count < 12", re.search(r"f\[3\]\s*<\s*12", parser) is not None)
check("app CRC-8 poly 0x07", "0x07" in parser)

m = re.search(r"PADS\s*=\s*(\d+)", trigger)
app_pads = int(m.group(1)) if m else None
check("Android pad count = 12", app_pads == sensors, f"{app_pads}/{sensors}")
check("firmware 12-bit ADC", "analogReadResolution(12)" in main)
check("firmware ADC 11dB", "analogSetAttenuation(ADC_11db)" in main)
check("app voltage uses 3.3V/4095", "3.3f / 4095" in drum)

rows = re.findall(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(\d+)", wiring, re.M)
doc_pins = [int(r[2]) for r in rows]
check("wiring table pins match firmware", doc_pins[:sensors] == pins, str(doc_pins[:sensors]))

tut_rows = re.findall(r"^\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|", tutorial, re.M)
tut_pins = [int(r[2]) for r in tut_rows]
check("tutorial pin table matches firmware", tut_pins[:sensors] == pins, str(tut_pins[:sensors]))

for key in ("threshold", "window_us", "mask_us"):
    m = re.search(rf"\b{key}\s*=\s*(\d+)", trig_h)
    print(f"INFO  firmware {key} = {m.group(1) if m else '?'}")

print()
if errors:
    print(f"SYNC FAILED: {len(errors)} mismatch(es)")
    sys.exit(1)
print("SYNC OK: protocol, pins, baud, and app parser match the ESP32 firmware.")
