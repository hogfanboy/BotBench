// hello-me: shows Hog on the screen and lights the LED ring green.

#include <BotBench.h>
#include <U8g2lib.h>
#include <Adafruit_NeoPixel.h>

// The screen: 1.3 inch SH1106 on the I2C bus.
U8G2_SH1106_128X64_NONAME_F_HW_I2C screen(U8G2_R0, U8X8_PIN_NONE, BB_SCL, BB_SDA);

// The LED ring: 12 colour LEDs.
Adafruit_NeoPixel ring(BB_RING_COUNT, BB_RING, NEO_GRB + NEO_KHZ800);

void setup() {
  Serial.begin(115200);
  Serial.println("hello-me started");

  // Show Hog on the screen.
  screen.begin();
  screen.clearBuffer();
  screen.setFont(u8g2_font_ncenB14_tr);
  screen.drawStr(48, 36, "Hog");
  screen.sendBuffer();
  Serial.println("Screen is showing Hog");

  // Light the whole ring green at a USB-safe brightness.
  ring.begin();
  ring.setBrightness(40);
  ring.fill(ring.Color(0, 255, 0));
  ring.show();
  Serial.println("LED ring is green");
}

void loop() {
}
