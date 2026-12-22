volatile bool ready = false;

void latchISR() {
  ready = true;
}

void setup() {
  Serial.begin(115200);
  for (int p = 4; p <= 11; p++) {
    pinMode(p, INPUT);
  }
  pinMode(2, INPUT);
  attachInterrupt(digitalPinToInterrupt(2), latchISR, RISING);
}

void loop() {
  if (ready) {
    ready = false;
    byte b = 0;
    for (int i = 0; i < 8; i++) {
      if (digitalRead(4 + i)) {
        b |= (1 << i);
      }
    }
    Serial.write(b);
  }
}
