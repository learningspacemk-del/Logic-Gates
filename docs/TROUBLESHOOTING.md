# Troubleshooting Guide

## Serial Communication Issues

### Problem: "Serial port not found" error

**Solution:**
```bash
ls /dev/tty*
```
Look for `/dev/ttyUSB0` or `/dev/ttyACM0`

Update the port in `python_sbc/logic_gate_detector.py`:
```python
serial_port = '/dev/ttyACM0'  # Or correct port
```

### Problem: Garbled data from Arduino

**Verify baud rate matches:**
- Arduino: `Serial.begin(9600)`
- Python: `serial.Serial(..., 9600)`

## LDR Sensor Issues

### Problem: LDR values not changing

**Test with Serial Monitor:**
```cpp
void loop() {
  Serial.print("LDR1: ");
  Serial.println(analogRead(A0));
  delay(500);
}
```

Expected readings:
- Bright light: > 700
- Normal light: 400-700
- Dark: < 300

### Problem: Wrong gate selected

**Adjust threshold if needed:**
```cpp
#define LDR_Threshold 250  // Try different values (0-1023)
```

## Push Button Issues

### Problem: Buttons not responding

**Add debounce delay:**
```cpp
if (digitalRead(B1) == HIGH) {
  delay(20);
  if (digitalRead(B1) == HIGH) {
    // Button actually pressed
  }
}
```

## LED Output Issues

### Problem: LED not lighting

**Check polarity:**
- Long leg (anode) → 220Ω resistor → Pin 13
- Short leg (cathode) → GND

**Test directly:**
```cpp
void loop() {
  digitalWrite(13, HIGH);
  delay(1000);
  digitalWrite(13, LOW);
  delay(1000);
}
```

## Camera Detection Issues

### Problem: Camera not detected

**List available cameras:**
```bash
v4l2-ctl --list-devices
```

**Try different camera index:**
```python
camera_index = 0  # Try 0, 1, 2, etc.
```

### Problem: HDMI display not showing

**Set display:**
```bash
export DISPLAY=:0
python3 logic_gate_detector.py
```

## Truth Table Issues

### Problem: Wrong gate output

**Verify truth table:**
```
AND: 00→0, 01→0, 10→0, 11→1
OR:  00→0, 01→1, 10→1, 11→1
```

## General Debugging

1. **Test components separately**
2. **Use Serial Monitor** to verify data
3. **Check connections** with multimeter
4. **Start simple** - test one gate first

---

For more detailed troubleshooting, see the full TROUBLESHOOTING.md in the docs folder.
