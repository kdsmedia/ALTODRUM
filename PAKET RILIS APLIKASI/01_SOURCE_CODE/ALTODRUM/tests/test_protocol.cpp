#include <cassert>
#include <cstdio>
#include "../esp32-firmware/include/protocol.h"
using namespace alto;
int main() {
  Packet in{HIT, 9, 4095, 0xFEDCBA98u, 255}, out{};
  uint8_t f[FRAME];
  encode(in, f);
  assert(decode(f, out) && out.sensor == 9 && out.peak == 4095 && out.time_us == in.time_us && out.seq == 255);
  for (size_t i = 0; i < FRAME; i++)
    for (int b = 0; b < 8; b++) { f[i] ^= 1 << b; assert(!decode(f, out)); f[i] ^= 1 << b; }
  in.sensor = 12; encode(in, f); assert(!decode(f, out));
  puts("protocol OK");
}
