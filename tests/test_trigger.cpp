#include <cassert>
#include <cstdio>
#include <initializer_list>
#include "../esp32-firmware/include/trigger.h"
int main() {
  for (uint32_t base : {0u, 0xFFFFF000u}) {  // termasuk saat micros() berputar
    alto::Trigger t; uint16_t peak = 0; int hits = 0;
    for (uint32_t us = 0; us < 100000; us += 100) {
      uint16_t s = 0;
      if (us == 1000) s = 500;
      if (us == 2000) s = 900;
      if (us == 10000) s = 700;   // pantulan, harus diabaikan
      if (us == 60000) s = 300;
      if (us == 80000) s = 50;    // di bawah threshold
      if (t.update(s, base + us, peak)) { hits++; assert(peak == (hits == 1 ? 900 : 300)); }
    }
    assert(hits == 2);
  }
  puts("trigger OK");
}
