# Hardware Prototype Bill of Materials — PredBelt (`SIH26008`)

> Physical scaled-conveyor prototype components used by **Team `_Trinetraa_`** for **Smart India Hackathon 2026 (`SIH26008`)**.  
> Approximate prototype cost tier (per [`COMPETITIVE_BENCHMARK.md`](./COMPETITIVE_BENCHMARK.md)): **`~₹11,500`**

## Components by Subsystem

| Subsystem | Component | Specification / Notes |
| --- | --- | --- |
| **Compute & Storage** | Raspberry Pi 4 Model B | 8 GB RAM (primary Edge AI & HMI host) |
| **Compute & Storage** | microSD Card | Samsung EVO Select, 32 GB |
| **Vision & Sensing** | USB Webcam | Overhead belt-surface defect capture |
| **Vision & Sensing** | DHT11 Sensor | Temperature and humidity sensing |
| **Vision & Sensing** | LM358 Sound Sensor | Acoustic anomaly sensing module |
| **Vision & Sensing** | IR Proximity Sensor | Belt-pass / object detection & localization trigger |
| **Actuation & Control** | Geared DC Motor | 500 RPM conveyor drive motor |
| **Actuation & Control** | L298N Motor Driver | Motor drive & direction/speed control module |
| **Local Display** | 0.96-inch I2C OLED Display | Listing: SSD1315 *(local status readout — driver not yet committed in `codebase/`)* |
| **Power Supply (Motor)** | DC Power Adapter | 12 V, 2 A motor power supply |
| **Power Supply (Compute)** | USB-C Power Supply | 5 V, 3 A — 18 W charger (INR 309) + 3 A Type-C cable (INR 129) |
| **Belt & Mechanics** | Conveyor Belt Surface | Hard cloth belt with belt stitching |
| **Belt & Mechanics** | Frame & Motion | L-angle mounting brackets and roller-related materials |
| **Assembly & Consumables** | Prototyping Supplies | Tape, glue stick, and soldering supplies |

## Software / Telemetry Note

- `codebase/telemetry.py` expects newline-delimited JSON sensor payloads over serial (`115200 baud`) from a microcontroller node (referenced as **ESP32** in [`codebase/README.md`](../codebase/README.md)).
- The microcontroller firmware sketch and wiring schematic are not yet committed to this repository.
- Listed components reflect the scaled lab prototype for demonstration and feasibility validation — industrial mine deployments would require ruggedized enclosures, industrial-grade sensors, and certified motor-control safety hardware.
