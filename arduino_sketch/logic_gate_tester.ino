#define LDR1 A0
#define LDR2 A1
#define LDR3 A2
#define LDR4 A3
#define LDR5 A4
#define LDR6 A5
#define LDR7 A6

#define B1 2
#define B2 3
#define LED 13

#define LDR_Threshold 250

// Store sensor states
bool sensor1, sensor2, sensor3, sensor4, sensor5, sensor6, sensor7;
String currentGate = "NONE";

// Truth table data for all gates
struct GateTruthTable {
  String name;
  bool outputs[4];  // Truth table: 00, 01, 10, 11
};

GateTruthTable gates[8] = {
  {"WIRE",  {0, 1, 1, 1}},    // A = output
  {"NOT",   {1, 0, 0, 0}},    // !A
  {"OR",    {0, 1, 1, 1}},    // A | B
  {"AND",   {0, 0, 0, 1}},    // A & B
  {"NOR",   {1, 0, 0, 0}},    // !(A | B)
  {"NAND",  {1, 1, 1, 0}},    // !(A & B)
  {"XOR",   {0, 1, 1, 0}},    // A ^ B
  {"XNOR",  {1, 0, 0, 1}}     // !(A ^ B)
};

void setup() {
  // Configure LDR pins as inputs
  pinMode(LDR1, INPUT);
  pinMode(LDR2, INPUT);
  pinMode(LDR3, INPUT);
  pinMode(LDR4, INPUT);
  pinMode(LDR5, INPUT);
  pinMode(LDR6, INPUT);
  pinMode(LDR7, INPUT);
  
  // Configure button pins as inputs
  pinMode(B1, INPUT);
  pinMode(B2, INPUT);
  
  // Configure LED pin as output
  pinMode(LED, OUTPUT);
  
  // Initialize serial communication
  Serial.begin(9600);
  Serial.println("Logic Gate Tester Initialized");
}

void loop() {
  // Read all LDR sensors once
  int ldr1 = analogRead(LDR1);
  int ldr2 = analogRead(LDR2);
  int ldr3 = analogRead(LDR3);
  int ldr4 = analogRead(LDR4);
  int ldr5 = analogRead(LDR5);
  int ldr6 = analogRead(LDR6);
  int ldr7 = analogRead(LDR7);

  // Convert to boolean states
  sensor1 = ldr1 > LDR_Threshold;
  sensor2 = ldr2 > LDR_Threshold;
  sensor3 = ldr3 > LDR_Threshold;
  sensor4 = ldr4 > LDR_Threshold;
  sensor5 = ldr5 > LDR_Threshold;
  sensor6 = ldr6 > LDR_Threshold;
  sensor7 = ldr7 > LDR_Threshold;

  // Detect which gate is selected based on LDR pattern
  detectGate();

  // Read button inputs
  bool buttonA = digitalRead(B1);
  bool buttonB = digitalRead(B2);
  
  // Calculate truth table index (00=0, 01=1, 10=2, 11=3)
  int truthIndex = (buttonA << 1) | buttonB;
  
  // Get output from current gate's truth table
  bool gateOutput = gates[getGateIndex()].outputs[truthIndex];
  
  // Write output to LED
  digitalWrite(LED, gateOutput);
  
  // Send data to Python script via serial
  sendSerialData(buttonA, buttonB, gateOutput);
  
  delay(100);  // Prevent overwhelming the serial port
}

void detectGate() {
  // Pattern detection based on which LDRs are illuminated
  // Gate selection patterns (adjust based on your physical setup)
  
  if (!sensor1 && !sensor2 && !sensor3 && !sensor4 && !sensor5 && !sensor6 && !sensor7) {
    currentGate = "WIRE";
  }
  else if (!sensor1 && !sensor2 && !sensor3 && !sensor4 && !sensor5 && !sensor6 && sensor7) {
    currentGate = "NOT";
  }
  else if (!sensor1 && !sensor2 && !sensor3 && !sensor4 && !sensor5 && sensor6 && sensor7) {
    currentGate = "OR";
  }
  else if (!sensor1 && !sensor2 && !sensor3 && !sensor4 && sensor5 && sensor6 && sensor7) {
    currentGate = "AND";
  }
  else if (!sensor1 && !sensor2 && !sensor3 && sensor4 && sensor5 && sensor6 && sensor7) {
    currentGate = "NOR";
  }
  else if (!sensor1 && !sensor2 && sensor3 && sensor4 && sensor5 && sensor6 && sensor7) {
    currentGate = "NAND";
  }
  else if (!sensor1 && sensor2 && sensor3 && sensor4 && sensor5 && sensor6 && sensor7) {
    currentGate = "XOR";
  }
  else if (sensor1 && sensor2 && sensor3 && sensor4 && sensor5 && sensor6 && sensor7) {
    currentGate = "XNOR";
  }
  else {
    currentGate = "UNKNOWN";
  }
}

int getGateIndex() {
  // Return the index of the current gate
  for (int i = 0; i < 8; i++) {
    if (gates[i].name == currentGate) {
      return i;
    }
  }
  return 0;  // Default to WIRE
}

void sendSerialData(bool a, bool b, bool output) {
  // Format: GATE:name,A:a,B:b,OUTPUT:output
  Serial.print("GATE:");
  Serial.print(currentGate);
  Serial.print(",A:");
  Serial.print(a);
  Serial.print(",B:");
  Serial.print(b);
  Serial.print(",OUTPUT:");
  Serial.println(output);
}