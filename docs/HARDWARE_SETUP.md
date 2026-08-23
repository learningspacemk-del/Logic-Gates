# Hardware Setup Guide

## Arduino Wiring Diagram

### LDR Sensors (Light Dependent Resistors)

```
Power Supply (5V)
    │
    ├─────[10kΩ]─────┬─────── A0 (LDR1)
    │              │
    │             LDR (1MΩ variable)
    │              │
    └─────────────GND


Repeat for:
- A1 (LDR2)
- A2 (LDR3)
- A3 (LDR4)
- A4 (LDR5)
- A5 (LDR6)
- A6 (LDR7)
```

## Component Specifications

| Component | Value | Quantity |
|-----------|-------|----------|
| LDR (GL5516) | Variable | 7 |
| Pull-up resistor | 10kΩ | 7 |
| Button pull-up | 10kΩ | 2 |
| LED current limiting | 220Ω | 1 |
| Capacitor (debounce) | 0.1μF | 2 |

## Assembly Steps

1. **Prepare the breadboard** - Use full-size for more space
2. **Install LDR voltage dividers** - For each LDR (7 total)
3. **Install push buttons** - With debounce capacitors
4. **Install LED** - With current limiting resistor
5. **Connect serial** - USB to SBC

## Testing Each Component

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for component testing procedures.
