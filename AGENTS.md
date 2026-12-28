# AGENTS.md — ALTO DRUM

Repository-specific notes for future agent sessions.

## What this project is
ALTO DRUM (ALTOMEDIA INDONESIA) is an Android electronic-drum sound module
(`com.altomedia.altodrum`) paired with custom ESP32 piezo trigger firmware.
`BRIEF_MASTER_ALTO_DRUM.txt` is the product spec; `documentation/progres.md`
tracks status; `documentation/hardware-wiring.md` maps ESP32 pins.

## Layout
- `android-app/` — Gradle Android app (Java). All app classes in
  `app/src/main/java/com/altomedia/altodrum/`.
- `esp32-firmware/` — PlatformIO/Arduino firmware (`src/main.cpp`, `include/`).
- `protocol/README.md` — fixed 12-byte big-endian USB-serial protocol v1.
- `tests/` — plain C++ tests for protocol + trigger (no framework).
- `ALTOMEDIA/` — release artifacts + `version.json` consumed by in-app updater.
- `tools/render_kit.py` — generator for kit artwork and `KitData.java`.
- `tools/check_esp32_sync.py` — checks firmware protocol/pins/baud against the app.
- `TUTORIAL_ESP32_PIEZO.txt` — assembly, wiring, firmware upload, calibration.

## Build & verify
- Android: `gradle -p android-app testDebugUnitTest assembleRelease bundleRelease`
  (CI uses Java 17, Gradle 8.13; version name/code come from `GITHUB_RUN_NUMBER`).
- Firmware: `pio run -d esp32-firmware`; merged binary via `esptool merge_bin`.
- C++ tests: `g++ -std=c++17 tests/test_protocol.cpp -o /tmp/t && /tmp/t`
  (same for `test_trigger.cpp`).
- Sync check: `python3 tools/check_esp32_sync.py` (also runs in CI).
- Firmware hardware tests are still pending; see `documentation/progres.md`.
- Without an Android SDK, the app can be compile-checked with
  `javac` against `org.robolectric:android-all` (API 36 equivalent) plus the
  `androidx.core` and `usb-serial-for-android` AARs, and a generated `R` stub.

## Conventions / invariants
- Protocol: `[SYNC=0xA5][ver=1][type][sensor][peak hi][peak lo][time..4][seq][crc8]`,
  CRC-8 poly 0x07 over bytes 1..10. Never send debug text on the serial stream.
- ADC peak is 12-bit (0..4095). Firmware applies threshold + peak window +
  retrigger mask; Android applies per-pad sensitivity / curve via `Trigger.java`.
- `Trigger.velocity()` returns 0 below threshold, otherwise 1..127.
- Settings live in `SharedPreferences("alto")`; per-pad trigger keys are
  `trigsens/trigthr/trigceil/trigcurve/trigminv/trigmaxv{pad}`.
- Keep the audio thread (`Audio.run`) free of allocation, locks and UI work.
- Keep firmware pins/baud/protocol in sync; run `tools/check_esp32_sync.py`.
- Firmware threshold/window/mask are fixed in `trigger.h` (120 / 3000us /
  30000us). App Trigger Setup only maps peak to velocity; it does not
  change firmware detection.
- MIDI Studio is implemented (USB/Bluetooth MIDI, program change, clock,
  velocity curve). Hardware MIDI behavior is not bench-tested.
- Do not claim hardware-tested behavior; hardware status lives in
  `documentation/progres.md` and the tutorial checklist.
