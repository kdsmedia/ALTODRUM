#pragma once
#include <stdint.h>
#include <stddef.h>

namespace alto {
constexpr uint8_t SYNC = 0xA5, VERSION = 1, HIT = 1, STATUS = 2, SENSORS = 12;
constexpr size_t FRAME = 12;

struct Packet { uint8_t type, sensor; uint16_t peak; uint32_t time_us; uint8_t seq; };

inline uint8_t crc8(const uint8_t* d, size_t n) {
  uint8_t c = 0;
  while (n--) {
    c ^= *d++;
    for (int i = 0; i < 8; i++) c = (c & 0x80) ? uint8_t((c << 1) ^ 0x07) : uint8_t(c << 1);
  }
  return c;
}

inline void encode(const Packet& p, uint8_t* o) {
  o[0] = SYNC; o[1] = VERSION; o[2] = p.type; o[3] = p.sensor;
  o[4] = p.peak >> 8; o[5] = p.peak & 0xFF;
  for (int i = 0; i < 4; i++) o[6 + i] = uint8_t(p.time_us >> (24 - 8 * i));
  o[10] = p.seq; o[11] = crc8(o + 1, 10);
}

inline bool decode(const uint8_t* f, Packet& p) {
  if (f[0] != SYNC || f[1] != VERSION || (f[2] != HIT && f[2] != STATUS)) return false;
  if (f[3] >= SENSORS || crc8(f + 1, 10) != f[11]) return false;
  p.type = f[2]; p.sensor = f[3]; p.peak = uint16_t(f[4] << 8 | f[5]);
  p.time_us = uint32_t(f[6]) << 24 | uint32_t(f[7]) << 16 | uint32_t(f[8]) << 8 | f[9];
  p.seq = f[10];
  return true;
}
}
