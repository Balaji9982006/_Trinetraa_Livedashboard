# Belt Joint Rupture and Conveyor Belt Damages in Iron Ore Mining Industry: Intelligent Monitoring and Prediction of Conveyor Belt Joint Rupture and Damages in Iron Ore Mining Industry

### PredBelt – Intelligent Conveyor Anomaly Detector & Predictor

[![SIH 2026](https://img.shields.io/badge/SIH_2026-PS_SIH26008-0b5394)](#problem-statement)
[![Ministry](https://img.shields.io/badge/Organization-Ministry_of_Steel_%2F_NMDC-1d4ed8)](#problem-statement)
[![Edge AI](https://img.shields.io/badge/Edge_AI-YOLOv8n_%2B_NCNN-059669)](#trained-defect-detection-model)
[![Digital Twin](https://img.shields.io/badge/Physics_Twin-Paris'_Law_Analytical-7c3aed)](#anti-vaporware-proof-index)
[![Prototype](https://img.shields.io/badge/Prototype-Hardware--in--the--Loop-ea580c)](./docs/HARDWARE_BOM.md)
[![Live Digital Twin](https://img.shields.io/badge/Live_Demo-Digital_Twin-0ea5e9)](https://trinetraa-predbelt.lovable.app/)
[![Hardware Demo](https://img.shields.io/badge/YouTube-Hardware_Prototype-ff0000?logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=JYtppd1aMqA)

> **Team `_Trinetraa_` · Team ID: `161751` · SIH26008 (Smart Automation · Hardware)**  
> **Status:** Prototype submitted & currently under SIH 2026 evaluation (no results released yet).

### 📂 Key Evaluation Documents

* **[Hardware Bill of Materials & Industrial Upgrade Path](docs/HARDWARE_BOM.md)** — ₹22,176 Lab Prototype BOM + NMDC Industrial Pilot Sensor Mapping
* **[Competitive Benchmark](docs/COMPETITIVE_BENCHMARK.md)** — PredBelt vs. Fenner Dunlop EagleEye, Continental SpliceProtect & ABB
* **[Business Model Canvas](docs/BUSINESS_MODEL_CANVAS.md)** — Deployment, Revenue & Mining Integration Strategy

## Working Hardware Prototype

![PredBelt physical conveyor belt prototype rig with Raspberry Pi 4B, USB webcam, IR proximity sensor, DHT11, LM358 sound sensor, OLED display, L298N driver, and geared DC motor](docs/media/hardware-prototype.jpg)

*Scaled `60 cm × 17 cm` conveyor rig showing the stitched/zippered splice joint and belt defect patch, Raspberry Pi 4 Model B, USB webcam, IR proximity sensor, DHT11 temperature/humidity sensor, sound sensor module, 0.96″ I2C OLED display, L298N motor driver, and geared DC drive motor.*

---

## High-Resolution System Architecture

*(Replaces the small, low-resolution workflow diagrams from Slides 2 & 3 of our October 10 SIH submission PDF.)*

```mermaid
flowchart LR
    S1["1. Multi-Modal Acquisition<br/>USB Camera + IR Splice Indexer<br/>+ Acoustic / Temp / RPM"] --> S2["2. Edge Preprocessing &<br/>NCNN YOLOv8n Inference<br/>(Raspberry Pi 4B · yolo_detector.py)"]
    S2 --> S3["3. IR-Indexed Splice<br/>Localization & Pass Window<br/>(engine.py · telemetry.py)"]
    S3 --> S4["4. Physics Digital Twin<br/>EMA Trend & Paris' Law RUL<br/>(degradation.py)"]
    S4 --> S5["5. Two-Stage False-Positive<br/>Defense (Consecutive Passes)<br/>(safety.py)"]
    S5 --> S6["6. Hardware Safety Interlock<br/>Software Stop Latch / E-Stop Gate<br/>(safety.py · engine.py)"]
    S6 --> S7["7. Live Telemetry HMI &<br/>SQLite WAL Audit Logs<br/>(app.py · database.py)"]
```

**False-Positive Defense in Dusty Iron-Ore Environments:**
1. Single-frame anomalies (falling hematite ore chunks, dust occlusion, brief glare) are aggregated over an **IR-indexed belt-pass window** in `engine.py` rather than tripping on isolated frames.
2. `ConsecutivePassGate` in `safety.py` requires **2 consecutive `CRITICAL` belt passes** (`STOP_CONFIRM_PASSES = 2`) before escalating to the software stop latch.
3. Missing, `NaN`, or out-of-range sensor values become explicit `FAULT`/`N/A` states (never masked as normal); vision-fault passes are explicitly **not scored**.

---

## Anti-Vaporware Proof Index

Direct links for evaluators auditing real engineering artifacts inside this repository:

| Engineering Artifact | File / Path | What It Proves |
| --- | --- | --- |
| **Trained & Quantized Edge Weights** | [`codebase/models/SIH26008_FINAL_best.pt`](./codebase/models/SIH26008_FINAL_best.pt) (~6.2 MB)<br/>[`codebase/models/SIH26008_FINAL_best_ncnn_model/`](./codebase/models/SIH26008_FINAL_best_ncnn_model) (~12.1 MB) | Real 4-class object detector (`healthy_belt`, `splice_open`, `edge_cut`, `center_cut`), exported to NCNN (`640×640`) for Raspberry Pi 4B |
| **Degradation & Paris' Law RUL Engine** | [`codebase/degradation.py`](./codebase/degradation.py) | Pass-based EMA scoring, least-squares trend slope, plus analytical `paris_crack_growth_rate` ($da/dN = C\cdot\Delta K^m$) & `estimate_rul_passes` *(illustrative uncalibrated defaults clearly flagged `calibrated=False`)* |
| **Safety Interlock & False-Positive Gate** | [`codebase/safety.py`](./codebase/safety.py) | Telemetry heartbeat timeout (`HEALTHY / TIMEOUT / NO DATA`), `ConsecutivePassGate` rejecting single-pass spikes, and motor/switch state reporting |
| **Threaded Edge Pipeline & Boundary Validation** | [`codebase/engine.py`](./codebase/engine.py) · [`codebase/telemetry.py`](./codebase/telemetry.py) · [`codebase/camera.py`](./codebase/camera.py) | Non-blocking camera/serial threads, stale-frame rejection (>3 s), strict JSON range/NaN checks, and source-isolated `DEMO` vs `LIVE` SQLite WAL storage |
| **Automated Unit & Contract Test Suite** | [`codebase/tests/test_core.py`](./codebase/tests/test_core.py) | **10 passing `pytest` tests** locking `config.py` to model `metadata.yaml`, verifying fault honesty, Paris' Law math, RUL edge cases, heartbeat timeout, and false-positive rejection |
| **Hardware Prototype & Pilot Upgrade Matrix** | [`docs/HARDWARE_BOM.md`](./docs/HARDWARE_BOM.md) | Transparent `₹22,176` lab-rig BOM (`60 cm × 17 cm`) mapped 1:1 to industrial IP66/IP67 NMDC pilot hardware |
| **Interactive Digital Twin & Video** | [Live Demo](https://trinetraa-predbelt.lovable.app/) · [YouTube Video](https://www.youtube.com/watch?v=JYtppd1aMqA) | Clickable browser simulation + hardware prototype demonstration |

---

## Quick Links

| Resource | Link |
| --- | --- |
| **Live Digital Twin Dashboard** | [trinetraa-predbelt.lovable.app](https://trinetraa-predbelt.lovable.app/) |
| **Hardware Prototype Demo Video** | [Watch on YouTube (`youtu.be/JYtppd1aMqA`)](https://www.youtube.com/watch?v=JYtppd1aMqA) |
| **Hardware BOM & Pilot Upgrade Matrix** | [`docs/HARDWARE_BOM.md`](./docs/HARDWARE_BOM.md) |
| **Competitive Benchmark** | [Markdown](./docs/COMPETITIVE_BENCHMARK.md) · [PDF](./docs/competitive-benchmark.pdf) |
| **Business Model Canvas & Feasibility** | [Markdown](./docs/BUSINESS_MODEL_CANVAS.md) · [PDF](./docs/business-model-canvas.pdf) |

---

## Problem Statement

- **Problem Statement ID:** `SIH26008`
- **Organization / Stakeholder:** Ministry of Steel / NMDC Limited
- **Official Title:** *Belt Joint Rupture and Conveyor Belt Damages in Iron Ore Mining Industry: Intelligent Monitoring and Prediction of Conveyor Belt Joint Rupture and Damages in Iron Ore Mining Industry.*
- **Theme:** Smart Automation · **Category:** Hardware
- **Team:** `_Trinetraa_` · **Team ID:** `161751`

---

## Zero-Friction Run Guide (No Physical Rig Required)

### 1. Edge AI HMI & Pipeline (`codebase/` — Simulated `DEMO` Replay Mode)

```bash
cd codebase
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
# Optional: copy .env.example to .env (APP_MODE=DEMO is the default)
streamlit run app.py
```

Open `http://localhost:8501`. You will immediately see simulated belt passes (`healthy_belt`, `splice_open`, `edge_cut`, `center_cut`) progressing `NORMAL → WARNING → CRITICAL`, live trend plots, fault localization, and the `inject temperature sensor fault` toggle.

**Run the automated unit & model-contract tests:**

```bash
pip install pytest
pytest -v codebase/tests
```

**LIVE Hardware Mode (Raspberry Pi 4B + Sensor Node + USB Camera):**  
See [`codebase/README.md`](./codebase/README.md) for the serial JSON contract, `requirements-ai.txt`, `systemd` service setup, and Cloudflare Tunnel deployment.

### 2. Interactive Digital Twin Dashboard (`dashboard/` — Offline Replay)

Open directly at **[trinetraa-predbelt.lovable.app](https://trinetraa-predbelt.lovable.app/)**, or run locally:

```bash
cd dashboard
npm install   # or: bun install
npm run dev   # or: bun run dev
```

Switch **Power Supply → ON**, click **▶ Start Conveyor**, vary load profiles, and use **⚠ Inject Defect** (*Splice Open* / *Edge Cut* / *Center Cut*) to watch the synchronized Digital Twin halt at the 7 m AI camera mark and display simulated Splice ID, Paris' Law RUL, and Safety Relay status.

---

## Trained Defect Detection Model

| Artifact | Format | Size | Resolution | Classes (`metadata.yaml`) |
| --- | --- | --- | --- | --- |
| `SIH26008_FINAL_best_ncnn_model/` | NCNN (`.bin` + `.param`) | ~12.1 MB | `640 × 640` | `0: healthy_belt`, `1: splice_open`, `2: edge_cut`, `3: center_cut` |
| `SIH26008_FINAL_best.pt` | PyTorch (`Ultralytics 8.4.147`) | ~6.2 MB | `640 × 640` | Same 4 classes |

*License note:* Export metadata specifies Ultralytics **AGPL-3.0**. Class weights, alert cut-offs, and Paris' Law defaults in `codebase/config.py` are **prototype defaults** requiring calibration on the target mine belt.

---

## Competitive Positioning

Full comparison: [`docs/COMPETITIVE_BENCHMARK.md`](./docs/COMPETITIVE_BENCHMARK.md) · [`docs/competitive-benchmark.pdf`](./docs/competitive-benchmark.pdf)

| Feature | **PredBelt (Ours)** | Fenner Dunlop EagleEye | Continental SpliceProtect | ABB Conveyor Instrumentation |
| --- | --- | --- | --- | --- |
| **Detection Method** | Vision (`YOLOv8n`) + acoustic + motion fusion | Steel-cord sensors + inductive loop rip detection | Magnetic markers, splice elongation | Drive / PLC-based condition monitoring |
| **Belt Compatibility** | Surface wear on fabric & steel-cord belts *(rig uses stitched fabric belt)* | Steel-cord belts only | Steel-cord belts only | General industrial |
| **Early-Warning Logic** | Detection + Trend + Analytical Paris' Law | Real-time anomaly threshold | Elongation threshold vs. baseline | Threshold-based alarms |
| **Approx. Cost Tier** | **`₹22,176`** full rig *(benchmark slide: `~₹11,500`)* | Enterprise — custom quoted | Enterprise — custom quoted | Enterprise — custom quoted |

> **Honest positioning:** PredBelt complements — rather than replaces — embedded steel-cord rip-detection systems like EagleEye or SpliceProtect by acting as an affordable, non-invasive surface-wear and splice-monitoring retrofit layer.

---

## Repository Structure

```text
_Trinetraa_Livedashboard/
├── codebase/     # Edge AI pipeline, trained YOLO/NCNN weights, degradation/Paris' Law, safety gate, SQLite, Streamlit HMI & pytest
├── dashboard/    # Standalone React 19 + TypeScript + TanStack Start Digital Twin simulation
├── docs/         # Hardware BOM + NMDC pilot matrix, Competitive Benchmark & BMC (PDF + Markdown)
├── .gitignore    # Excludes virtualenvs, secrets, runtime SQLite DBs, logs, and build artifacts
└── README.md     # Architecture, proof index, run guide & honest disclosures
```

---

## Scope & Honest Disclosures

| Capability | Status in This Repository |
| --- | --- |
| Trained 4-class `YOLOv8n` model (PyTorch `.pt` + Raspberry Pi NCNN export) | **Implemented** (`codebase/models/`) |
| Multi-threaded webcam + serial JSON pipeline, SQLite WAL storage, Streamlit HMI | **Implemented** (`codebase/`) |
| Pass-based EMA degradation score + trend slope | **Implemented** (`codebase/degradation.py`) |
| Analytical Paris' Law crack-growth & RUL helper functions | **Implemented** (`codebase/degradation.py` — uncalibrated defaults, `calibrated=False`) |
| Consecutive-pass false-positive defense (`ConsecutivePassGate`) & heartbeat monitor | **Implemented** (`codebase/safety.py` + `codebase/engine.py`) |
| Standalone React Digital Twin simulation | **Implemented** (`dashboard/` & [live URL](https://trinetraa-predbelt.lovable.app/)) |
| Conceptual `65% vs 95%` card inside `dashboard/` | **Illustrative UI placeholder** (not a measured model benchmark) |
| Microcontroller firmware sketch, SSD1315 OLED driver, DHT11 humidity logging | **Not yet committed in `codebase/`** |
| Industrial hardware upgrades (global-shutter camera, IP66/IP67 sensors, Modbus TCP / OPC-UA PLC relay) | **Planned NMDC pilot** ([`docs/HARDWARE_BOM.md`](./docs/HARDWARE_BOM.md)) |

---

## Authoritative Data & Research References

- **Government & Industry:** [NMDC Limited](https://www.nmdc.co.in/) · [DGMS](https://dgms.gov.in/) · [Ministry of Steel](https://steel.gov.in/)
- **Research Literature:**
  - [Health Monitoring of Conveyor Belt Using UHF RFID and Multi-Class Neural Networks](https://www.researchgate.net/publication/365429511_Health_Monitoring_of_Conveyor_Belt_Using_UHF_RFID_and_Multi-Class_Neural_Networks) *(ResearchGate)*
  - [Belt Tear Detection for Coal Mining Conveyors](https://pmc.ncbi.nlm.nih.gov/articles/PMC8955949/) *(PMC8955949)*
  - [Object Detection for Digital Inspection](https://ieeexplore.ieee.org/document/8999243/) *(IEEE Xplore 8999243)*

---

## Automated Verification

- `python -m py_compile` across all 11 Python modules in `codebase/` — **passed**
- `python -m pytest -v codebase/tests` — **10/10 passed** *(run after latest edits)*
- *(Note: `dashboard/` `npm install` / `build` / `test` was not run in this environment because `node_modules` is not pre-installed locally.)*
