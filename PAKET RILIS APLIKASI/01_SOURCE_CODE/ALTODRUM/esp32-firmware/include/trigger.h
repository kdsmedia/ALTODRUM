#pragma once
#include <stdint.h>

namespace alto {
// Nilai awal saja: wajib disetel ulang dari pengukuran pad asli.
struct TriggerConfig { uint16_t threshold = 120; uint32_t window_us = 3000; uint32_t mask_us = 30000; };

class Trigger {
 public:
  TriggerConfig cfg;
  // Mengembalikan true sekali per pukulan, dengan nilai puncak di `peak`.
  bool update(uint16_t sample, uint32_t now_us, uint16_t& peak) {
    if (state_ == MASK) {
      if (uint32_t(now_us - start_) < cfg.mask_us) return false;
      state_ = IDLE;
    }
    if (state_ == IDLE) {
      if (sample < cfg.threshold) return false;
      state_ = SCAN; start_ = now_us; max_ = sample;
      return false;
    }
    if (sample > max_) max_ = sample;
    if (uint32_t(now_us - start_) < cfg.window_us) return false;
    peak = max_; state_ = MASK; start_ = now_us;
    return true;
  }
 private:
  enum State { IDLE, SCAN, MASK } state_ = IDLE;
  uint32_t start_ = 0;
  uint16_t max_ = 0;
};
}
