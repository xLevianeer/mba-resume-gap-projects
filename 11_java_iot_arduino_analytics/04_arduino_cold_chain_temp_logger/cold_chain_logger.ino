// Arduino C++ Project 04: Cold-Chain Spoilage SLA Monitor
const float MAX_TEMP_C = 8.0;
int breachCount = 0;

void checkTemp(float tempC) {
  if (tempC > MAX_TEMP_C) {
    breachCount++;
    Serial.print("SLA_BREACH_COUNT="); Serial.println(breachCount);
  }
}
void setup() { Serial.begin(9600); }
void loop() { checkTemp(6.4); delay(10000); }
