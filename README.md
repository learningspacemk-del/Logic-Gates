# Logic Gate Tester with Camera Detection

A complete system for testing digital logic gates using an Arduino microcontroller, light sensors (LDRs), and a camera module running on a Linux SBC (Arduino Uno R4 or similar).

## System Overview

```
┌─────────────────────────────────────────────────────────┐
│         Arduino SBC (Debian Linux, 2GB RAM)             │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────────┐        ┌──────────────────────┐  │
│  │  Camera Module   │────────│  Python Script       │  │
│  │  (CSI/USB)       │        │  - Gate Detection    │  │
│  └──────────────────┘        │  - Serial Comm       │  │
│                               │  - HDMI Display      │  │
│                               └──────────────────────┘  │
│                                       ↓                 │
│                               ┌────────────────────┐    │
│                               │  HDMI Monitor      │    │
│                               │  (Live Output)     │    │
│                               └────────────────────┘    │
└─────────────────────────────────────────────────────────┘
                        ↑
                        │ Serial (USB/UART)
                        │
                ┌──────────────────┐
                │  Arduino Uno R4  │
                ├──────────────────┤
                │ • 7x LDR inputs  │
                │ • 2x Button inputs│
                │ • 1x LED output  │
                │ • Truth tables   │
                └──────────────────┘
```

## Hardware Requirements

### Arduino Side
- **Arduino Uno R4 WiFi** (or compatible board with serial)
- **7x LDR (Light Dependent Resistors)** - For gate selection
- **2x Push Buttons** - For truth table inputs (A, B)
- **1x LED** - For output display
- **Resistors and connecting wires**

### SBC Side
- **Arduino Uno R4 with Debian OS** (or Raspberry Pi alternative)
- **Camera Module** (USB or CSI)
- **HDMI Display/Monitor**
- **USB Cable** for Arduino serial communication

## Pin Configuration

### Arduino Pins
```
LDRs (Analog Inputs):
- LDR1: A0  (Gate selector bit 0)
- LDR2: A1  (Gate selector bit 1)
- LDR3: A2  (Gate selector bit 2)
- LDR4: A3  (Gate selector bit 3)
- LDR5: A4  (Gate selector bit 4)
- LDR6: A5  (Gate selector bit 5)
- LDR7: A6  (Gate selector bit 6)

Inputs (Digital):
- B1: Digital Pin 2  (Truth table input A)
- B2: Digital Pin 3  (Truth table input B)

Output:
- LED: Digital Pin 13 (Gate output)

Serial:
- TX: Pin 1
- RX: Pin 0
```

## Installation

### On Arduino IDE
1. Open `arduino_sketch/logic_gate_tester.ino`
2. Select board: **Arduino Uno R4 WiFi**
3. Select correct serial port
4. Upload sketch

### On SBC (Debian)
```bash
# Install dependencies
sudo apt-get update
sudo apt-get install python3-opencv python3-serial python3-pip

# Install Python packages
pip3 install opencv-python pyserial numpy

# Clone repository
git clone https://github.com/learningspacemk-del/Logic-Gates.git
cd Logic-Gates
```

## Usage

### Start the System

1. **Upload Arduino sketch** to your board
2. **On SBC, run Python script:**
   ```bash
   python3 python_sbc/logic_gate_detector.py
   ```

3. **Output will display on HDMI:**
   - Current gate detected
   - Input A and B values
   - Gate output (LED state)
   - Truth table for current gate
   - Live camera feed with overlays

### Operation
- **Adjust LDRs** to select different logic gates
- **Press buttons** B1 and B2 to change inputs A and B
- **Observe LED** output
- **Monitor HDMI display** for real-time feedback
- **Press 'q'** to exit Python script

## Truth Tables

Each gate implements the correct truth table:

```
WIRE:   0→0, 1→1
NOT:    0→1, 1→0
OR:     00→0, 01→1, 10→1, 11→1
AND:    00→0, 01→0, 10→0, 11→1
NOR:    00→1, 01→0, 10→0, 11→0
NAND:   00→1, 01→1, 10→1, 11→0
XOR:    00→0, 01→1, 10→1, 11→0
XNOR:   00→1, 01→0, 10→0, 11→1
```

## File Structure

```
Logic-Gates/
├── arduino_sketch/
│   └── logic_gate_tester.ino      # Arduino sketch
├── python_sbc/
│   └── logic_gate_detector.py     # Python display script
├── docs/
│   ├── HARDWARE_SETUP.md          # Wiring diagram
│   └── TROUBLESHOOTING.md         # Common issues
└── README.md                       # This file
```

## Features

✅ **7 LDR sensors** for gate selection  
✅ **2 Push buttons** for truth table inputs  
✅ **LED output** for visual feedback  
✅ **Real-time HDMI display** with overlays  
✅ **Serial communication** between Arduino and SBC  
✅ **All 8 logic gates** implemented (WIRE, NOT, OR, AND, NOR, NAND, XOR, XNOR)  
✅ **Accurate truth tables** for each gate  
✅ **Educational** - Interactive learning of digital logic  

## Troubleshooting

For common issues, see [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)

## Hardware Setup

For detailed wiring diagrams and component specifications, see [docs/HARDWARE_SETUP.md](docs/HARDWARE_SETUP.md)

## License

MIT License - Feel free to use and modify

## Support

For issues or questions, check the documentation or create an issue on GitHub.

---

**Author:** Learning Space MK  
**Last Updated:** 2026  
**Compatible Boards:** Arduino Uno R4 WiFi, Arduino Uno R4 Minima, Raspberry Pi