// Arduino C++ Project 03: HC-SR04 Ultrasonic Flood-Rise Alert Node (Agri-IoT Unit Economics)
const int TRIG_PIN = 9, ECHO_PIN = 10;
const float ALERT_WARN_CM = 35.0, ALERT_CRIT_CM = 20.0;

float readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW); delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  return pulseIn(ECHO_PIN, HIGH) * 0.0343 / 2.0;
}

void setup() { Serial.begin(9600); pinMode(TRIG_PIN, OUTPUT); pinMode(ECHO_PIN, INPUT); }
void loop() {
  float d = readDistanceCm();
  if (d < ALERT_CRIT_CM) Serial.println("TIER4_CRITICAL_SMS");
  else if (d < ALERT_WARN_CM) Serial.println("TIER2_WARNING_SMS");
  delay(5000);
}
