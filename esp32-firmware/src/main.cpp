// ALTO DRUM - ESP32 WROOM-32 DevKit V1. WiFi/Bluetooth sengaja tidak dipakai (ADC2 butuh WiFi mati).
#include <Arduino.h>
#include "protocol.h"
#include "trigger.h"

// Urutan = ID sensor: Kick, Snare, Tom1, Tom2, Tom3, FloorTom, HiHat1, HiHat2, Crash, Ride, Crash2, Splash
static const uint8_t PINS[alto::SENSORS] = {32, 33, 34, 35, 36, 39, 25, 26, 27, 14, 13, 4};
static const uint16_t FW_VERSION = 2;

static alto::Trigger triggers[alto::SENSORS];
static uint8_t seq = 0;
static uint32_t lastStatus = 0;

static void sendPacket(uint8_t type, uint8_t sensor, uint16_t value, uint32_t t) {
  uint8_t f[alto::FRAME];
  alto::encode({type, sensor, value, t, seq++}, f);
  Serial.write(f, sizeof f);
}

void setup() {
  Serial.begin(921600);
  analogReadResolution(12);
  analogSetAttenuation(ADC_11db);
}

void loop() {
  for (uint8_t i = 0; i < alto::SENSORS; i++) {
    uint16_t sample = analogRead(PINS[i]), peak;
    uint32_t now = micros();
    if (triggers[i].update(sample, now, peak)) sendPacket(alto::HIT, i, peak, now);
  }
  if (millis() - lastStatus >= 1000) {
    lastStatus = millis();
    sendPacket(alto::STATUS, 0, FW_VERSION, micros());
  }
}
