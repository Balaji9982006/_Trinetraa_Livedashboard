# Hardware Prototype Bill of Materials & NMDC Industrial Pilot Upgrade Matrix

> **SIH 2026 · Problem Statement: `SIH26008` (Ministry of Steel / NMDC)**  
> **Team `_Trinetraa_` (ID: `161751`) · Solution: PredBelt**  
> **Prototype Rig:** `60 cm × 17 cm` scaled stitched-belt conveyor rig · **Reported Full Prototype Total:** **`₹22,176`**

![PredBelt scaled conveyor hardware prototype](media/hardware-prototype.jpg)

> *Cost reconciliation note:* `docs/competitive-benchmark.pdf` (submitted summary slide) cites `~₹11,500` for the core electronics/prototype tier, while the full lab-rig build total (including mechanical frame, rollers, assembly, power supplies, and spares) is **`₹22,176`**. Only unit prices explicitly recorded by the team are listed below — unitemized components are not estimated or fabricated.

---

## 1. Scaled Lab Prototype BOM (Full Build Total: `₹22,176`)

| Subsystem | Component | Specification | Recorded Unit Cost |
| --- | --- | --- | --- |
| **Compute & Storage** | Raspberry Pi 4 Model B | 8 GB RAM (primary Edge AI & HMI host) | *Part of ₹22,176 total* |
| **Compute & Storage** | microSD Card | Samsung EVO Select, 32 GB | *Part of ₹22,176 total* |
| **Vision** | USB Webcam | Real-time USB/V4L2 frame capture | **₹529** |
| **Splice Indexing** | IR Proximity Sensor | Belt-revolution / splice-joint indexing trigger | **₹35** |
| **Condition Sensing** | LM358 Sound Sensor | Acoustic anomaly sensing module | **₹36** |
| **Condition Sensing** | DHT11 Sensor | Temperature & humidity sensing | **₹59** |
| **Actuation & Control** | L298N Motor Driver | Motor drive & stop-control module | *Part of ₹22,176 total* |
| **Actuation & Control** | Geared DC Motor | 500 RPM conveyor drive motor | *Part of ₹22,176 total* |
| **Local Display** | 0.96-inch I2C OLED Display | Listing: SSD1315 *(driver not yet committed in `codebase/`)* | *Part of ₹22,176 total* |
| **Power (Motor)** | DC Power Adapter | 12 V, 2 A motor supply | *Part of ₹22,176 total* |
| **Power (Compute)** | USB-C Power Supply | 5 V, 3 A — 18 W charger + 3 A Type-C cable | **₹309 + ₹129** |
| **Belt & Mechanics** | Stitched Fabric Belt | Hard cloth belt (`60 cm × 17 cm` rig) with stitched joints | *Part of ₹22,176 total* |
| **Belt & Mechanics** | Frame & Rollers | L-angle mounting brackets and roller-related materials | *Part of ₹22,176 total* |
| **Assembly** | Prototyping Supplies | Tape, glue stick, soldering supplies, belt stitching | *Part of ₹22,176 total* |

*Telemetry bridge note:* `codebase/telemetry.py` consumes newline-delimited JSON at `115200 baud` from a microcontroller node (referenced as **ESP32** in [`codebase/README.md`](../codebase/README.md)). The microcontroller firmware sketch and wiring schematic are not yet committed to this repository.

---

## 2. Why Lab Components Were Chosen & NMDC Industrial Pilot Upgrade Matrix

We intentionally built a physical rig with readily available lab components to validate **real Edge AI inference, sensor fusion pipelines, and closed-loop stop actuation on Raspberry Pi 4B hardware** — rather than mocking a demo with a smartphone screen recording. Every hobbyist sensor maps cleanly to an industrial-grade equivalent for a mine-site pilot:

| Lab Prototype Component | Validation Role on Scaled Rig | NMDC Industrial Pilot Equivalent | Industrial Failure Mode Solved |
| --- | --- | --- | --- |
| **USB Webcam (₹529)** | Validates live USB/V4L2 frame capture and local NCNN object-detection pipeline on Raspberry Pi 4B (no pre-recorded video shortcuts) | **Global-Shutter Industrial Camera + Pulsed LED Strobe & IP66 Air-Knife Enclosure** | Eliminates motion blur at 3–5 m/s belt speed and prevents hematite dust fouling |
| **IR Proximity Sensor (₹35)** | Indexes individual splice joints per revolution so degradation history tracks specific joint positions over time | **Industrial Inductive / Magnetic Splice-Indexing Encoder** | Immune to optical dust occlusion, iron-ore fines, and ambient lighting glare |
| **LM358 Sound Sensor (₹36) & DHT11 (₹59)** | Validates multi-modal edge telemetry ingestion, NaN/FAULT validation, and degradation scoring fusion | **IP67 Piezo/MEMS Accelerometer on Idler Bearing Blocks + Non-Contact IR Thermal Sensor** | Isolates mechanical splice impact vibration and friction heat from ambient mine noise and air |
| **L298N Driver + 500 RPM DC Motor** | Demonstrates closed-loop hardware E-stop actuation from software interlock | **24 V Opto-Isolated Industrial PLC Safety Relay (Modbus TCP / OPC-UA)** | Integrates cleanly with certified mine pull-cord E-stop chains and SCADA alarms |

---

## 3. Steel-Cord vs. Fabric Belt Positioning

Consistent with [`COMPETITIVE_BENCHMARK.md`](./COMPETITIVE_BENCHMARK.md):

- Our lab rig uses a **stitched fabric belt (`60 cm × 17 cm`)** to safely simulate progressive splice opening and tear propagation at bench scale.
- PredBelt's computer vision and surface-wear pipeline targets **visible top-cover anomalies** — splice peeling/opening (`splice_open`), edge fraying/cuts (`edge_cut`), and longitudinal cuts (`center_cut`) — applicable to **both fabric and steel-cord conveyors**.
- It is positioned as a **non-invasive, low-cost retrofit layer** that complements (rather than replaces) embedded internal steel-cord rip-detection systems such as **Fenner Dunlop EagleEye** or **Continental SpliceProtect**.
