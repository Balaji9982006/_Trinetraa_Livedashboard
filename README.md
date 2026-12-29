# Trinetraa — PredBelt: Intelligent Conveyor Belt Health Monitoring

[![SIH 2026](https://img.shields.io/badge/SIH_2026-PS_SIH26008-0b5394)](#problem-statement)
[![Theme](https://img.shields.io/badge/Theme-Smart_Automation-1f6feb)](#problem-statement)
[![Category](https://img.shields.io/badge/Category-Hardware-2ea043)](#problem-statement)
[![Live Digital Twin](https://img.shields.io/badge/Live_Demo-Digital_Twin-0ea5e9)](https://trinetraa-predbelt.lovable.app/)
[![Hardware Demo](https://img.shields.io/badge/YouTube-Hardware_Prototype-ff0000?logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=JYtppd1aMqA)

> **Team `_Trinetraa_` · Team ID: `161751` · Prototype Cost Tier: `~₹11,500`**

**PredBelt** is a low-cost, retrofit-friendly predictive maintenance prototype for conveyor belt systems in iron-ore mining and bulk material handling. It combines a custom-trained **Ultralytics YOLO / NCNN** computer vision detector, **ESP32 multimodal sensor telemetry** (temperature, acoustic level, motor speed, IR pass count), **progressive pass-based degradation scoring** in SQLite, a **Raspberry Pi 4B Edge HMI (Streamlit)**, and an interactive **Digital Twin web dashboard**.

---

## Quick Links for Judges & Evaluators

| Resource | Link |
| --- | --- |
| **Live Digital Twin Dashboard** | [trinetraa-predbelt.lovable.app](https://trinetraa-predbelt.lovable.app/) |
| **Hardware Prototype Demo Video** | [Watch on YouTube (`youtu.be/JYtppd1aMqA`)](https://www.youtube.com/watch?v=JYtppd1aMqA) |
| **Competitive Benchmark** | [Markdown Summary](./docs/COMPETITIVE_BENCHMARK.md) · [PDF Slide](./docs/competitive-benchmark.pdf) |
| **Business Model Canvas & Feasibility** | [Markdown Summary](./docs/BUSINESS_MODEL_CANVAS.md) · [PDF Slide](./docs/business-model-canvas.pdf) |
| **Core Edge AI, Models & HMI** | [`codebase/`](./codebase) |
| **Digital Twin Source Code** | [`dashboard/`](./dashboard) |

---

## Problem Statement

- **Problem Statement ID:** `SIH26008`
- **Title:** *Belt Joint Rupture and Conveyor Belt Damages in Iron Ore Mining Industry: Intelligent Monitoring and Prediction of Conveyor Belt Joint Rupture and Damages in Iron Ore Mining Industry.*
- **Theme:** Smart Automation
- **Category:** Hardware
- **Team Name:** `_Trinetraa_` · **Team ID:** `161751`

---

## Repository Structure

```text
_Trinetraa_Livedashboard/
├── codebase/     # Edge AI pipeline, trained YOLO/NCNN models, ESP32 serial ingestion, SQLite, Streamlit HMI & tests
├── dashboard/    # Interactive Digital Twin web simulation (React 19 + TypeScript + TanStack Start)
├── docs/         # Competitive Benchmark & Business Model Canvas (PDF + Markdown)
├── .gitignore    # Excludes virtualenvs, secrets, runtime SQLite DBs, logs, and build artifacts
└── README.md     # Project overview, architecture, benchmarks, references & evaluation guide
```

---

## System Architecture (`codebase/`)

The HMI never opens the camera or serial port directly. A single background `engine.py` thread runs the **DETECT → LOCALIZE → TRACK → ASSESS → TREND → ACT** pipeline and exposes read-only snapshots to the UI:

```mermaid
flowchart LR
    CAM["USB Webcam<br/>camera.py (5 fps)"] --> YOLO["YOLO / NCNN Detector<br/>yolo_detector.py"]
    ESP["ESP32 Sensors<br/>(Temp, Sound, RPM, IR Pass)"] --> TEL["Serial JSON Validator<br/>telemetry.py (115200 baud)"]
    YOLO --> ENG["Background Pipeline<br/>engine.py (1 infer/s)"]
    TEL --> ENG
    ENG --> DEG["Degradation Scorer<br/>degradation.py (EMA + slope)"]
    ENG --> SAF["Heartbeat & Safety Latch<br/>safety.py"]
    ENG --> DB["SQLite (WAL, bounded)<br/>database.py"]
    ENG --> UI["Streamlit HMI<br/>app.py (read-only snapshot)"]
```

---

## Trained Defect Detection Model

Located under [`codebase/models/`](./codebase/models), ready for both desktop PyTorch fallback and **Raspberry Pi 4B** NCNN edge inference:

| Artifact | Format | Size | Purpose |
| --- | --- | --- | --- |
| `SIH26008_FINAL_best_ncnn_model/` | NCNN (`model.ncnn.bin` + `.param`) | ~12.1 MB | Primary edge deployment target (Raspberry Pi 4B) |
| `SIH26008_FINAL_best.pt` | PyTorch (`Ultralytics 8.4.147`) | ~6.2 MB | Desktop / GPU fallback |

- **Task:** Object detection (`imgsz: 640 × 640`, 3-channel RGB, `stride: 32`)
- **Classes (from [`metadata.yaml`](./codebase/models/SIH26008_FINAL_best_ncnn_model/metadata.yaml)):**
  - `0: healthy_belt` — normal belt / splice surface (weight `0.0`, severity `NONE`)
  - `1: splice_open` — opening / damaged belt splice (weight `55.0`, severity `MEDIUM`)
  - `2: edge_cut` — tear or cut along belt edge (weight `70.0`, severity `HIGH`)
  - `3: center_cut` — longitudinal / central belt cut (weight `90.0`, severity `HIGH`)
- **Alignment Verified:** `config.py`, `yolo_detector.py`, `telemetry.py`, and the contract test in `tests/test_core.py` are locked to these exact class names and `640` input resolution.

> *Class weights and alert thresholds in `config.py` are prototype defaults to be calibrated on the target industrial rig.*

---

## Competitive Positioning (`~₹11,500` Prototype)

Full comparison: [`docs/COMPETITIVE_BENCHMARK.md`](./docs/COMPETITIVE_BENCHMARK.md) · [`docs/competitive-benchmark.pdf`](./docs/competitive-benchmark.pdf)

| Feature | **PredBelt (Ours)** | Fenner Dunlop EagleEye | Continental SpliceProtect | ABB Conveyor Instrumentation |
| --- | --- | --- | --- | --- |
| **Detection Method** | Vision (YOLO) + acoustic + motion fusion | Steel-cord sensors + inductive loop rip detection | Magnetic markers, splice elongation | Drive / PLC-based condition monitoring |
| **Target Belt Type** | Hard-friction fabric belt (rubber / denim-equivalent) | Steel-cord belts only | Steel-cord belts only | General industrial |
| **Early-Warning Logic** | Detection + Trend (Progressive Degradation Scoring) | Real-time anomaly threshold | Elongation threshold vs. baseline | Threshold-based alarms |
| **Approx. Cost Tier** | **~₹11,500** *(prototype)* | Enterprise — custom quoted | Enterprise — custom quoted | Enterprise — custom quoted |
| **Best Suited For** | Low-cost retrofit, SME mines, education | Large-scale steel-cord mining conveyors | High-tension steel-cord conveyors | Integrated plant automation |

> **Honest positioning:** PredBelt does not claim to outperform certified industrial steel-cord monitoring systems. It brings the same early-warning principle at a fraction of the cost as a retrofit-friendly layer for fabric belts and budgets those enterprise systems do not target.

---

## Fault-Tolerant Engineering Highlights

- **Never masks sensor failures as normal:** Missing fields report `N/A`; `NaN`, out-of-range values, or device `"FAULT"` flags become `FAULT`, contribute `0` points to scoring, and leave visible gaps in plots.
- **Vision-gap honesty:** If the camera disconnects or YOLO fails during a pass, that pass is explicitly **not scored** and logged in `system_events`.
- **Source isolation:** `DEMO` and `LIVE` records are tagged with `source` in every SQLite table and never mixed.
- **Heartbeat & safety separation:** Silence > 3 s marks telemetry `STALE`; > 5 s raises `COMMUNICATION FAULT`. Motor-stop serial commands (`{"cmd":"MOTOR_STOP"}`) stay behind `ENABLE_STOP_COMMAND=0` by default (advisory only unless firmware implements independent failsafe handling).
- **Bounded offline persistence:** SQLite runs in `WAL` mode with automatic pruning (`MAX_ROWS_PER_TABLE = 5000`), keeping logging active without Wi-Fi.
- **Hardened controls:** Optional `ADMIN_PASSWORD` locks mode switching, demo reset, and stop-latch acknowledgement using constant-time `hmac.compare_digest`. Zero secrets or runtime DBs are committed.

---

## Impact & Risk Mitigation

Condensed from our SIH submission & [`docs/BUSINESS_MODEL_CANVAS.md`](./docs/BUSINESS_MODEL_CANVAS.md):

- **Maintenance Crew:** Targeted, explainable alerts reduce manual inspection time and pinpoint damaged passes.
- **Plant / Shift Supervisors:** Early warnings turn unplanned emergency stoppages into scheduled maintenance windows.
- **Mining Operations Management:** Reduced downtime, material spillage, and repair cost from avoidable belt breakages.
- **Workers Near Conveyors:** Lower injury risk from sudden, unpredicted belt failures.

| Risk | Mitigation |
| --- | --- |
| **Data Gaps** (limited real mine failure data) | Lab-created defects on the scaled test rig + synthetic augmentation |
| **Model Reliability** (dust, lighting, vibration) | Multimodal fusion + fault-safe sensor/vision handling + Digital Twin cross-check |
| **Operational Trust** | Explainable condition scores, clear `NORMAL / WARNING / CRITICAL` stages, trend direction & operator ack |
| **Legacy SCADA/PLC Integration** | Modular design with planned Modbus / OPC UA connectivity |

---

## Quick Start (Evaluation Guide)

### 1. Core Edge AI & HMI (`codebase/` — DEMO Mode, No Hardware Required)

```bash
cd codebase
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
# Copy .env.example to .env (defaults to APP_MODE=DEMO)
streamlit run app.py
```

Open `http://localhost:8501` to observe simulated passes moving `NORMAL → WARNING → CRITICAL`, trend plots, fault localization, and the temperature sensor fault-injection toggle.

**Run automated tests:**

```bash
pip install pytest
pytest -v codebase/tests
```

**LIVE Hardware Mode (Raspberry Pi 4B + ESP32 + USB Camera):**  
See [`codebase/README.md`](./codebase/README.md) for the ESP32 JSON serial contract, `requirements-ai.txt`, `systemd` service setup, and Cloudflare Tunnel instructions.

### 2. Digital Twin Web Dashboard (`dashboard/`)

Open the deployed demo directly at **[trinetraa-predbelt.lovable.app](https://trinetraa-predbelt.lovable.app/)**, or run locally:

```bash
cd dashboard
npm install   # or: bun install
npm run dev   # or: bun run dev
```

Use **Power Supply → ON**, click **▶ Start Conveyor**, vary load profiles, and open **⚠ Inject Defect** (*Splice Open* / *Edge Cut* / *Center Cut*) to watch the synchronized Digital Twin halt automatically at the 7 m AI camera checkpoint.

---

## Scope & Honest Disclosures (Implemented MVP vs. Planned Vision)

| Capability | Status in This Repository |
| --- | --- |
| Custom-trained 4-class defect detector (`SIH26008_FINAL_best`, PyTorch + NCNN) | **Implemented** (`codebase/models/`) |
| Real-time webcam + ESP32 serial JSON pipeline with SQLite WAL logging | **Implemented** (`codebase/`) |
| Pass-based EMA degradation score + least-squares trend (`INCREASING` / `STABLE` / `DECREASING`) | **Implemented** (`codebase/degradation.py`) |
| Fault-safe UI separation, sensor fault handling, and unit/contract tests | **Implemented** (`codebase/`) |
| Interactive Digital Twin walkthrough UI | **Live simulation** ([link](https://trinetraa-predbelt.lovable.app/)) & [`dashboard/`](./dashboard) |
| Conceptual `65% vs 95%` card inside `dashboard/` | **Illustrative UI placeholder** (not a measured model benchmark) |
| Physics-based Paris-law crack-growth & RUL / replacement-date estimator | **Planned / pitch-deck roadmap** (not implemented in `codebase/` yet) |
| On-site OLED display driver, DHT11 humidity, SMS/email alerts, maintenance calendar | **Planned / pitch-deck roadmap** (not implemented in `codebase/` yet) |
| Industrial sensors (MPU6050, DS18B20, INMP441, HX711, thermal camera) & Modbus/OPC UA | **Roadmap** |

---

## Authoritative Data & Research References

### Government & Industry Sources
- [NMDC Limited](https://www.nmdc.co.in/)
- [Directorate General of Mines Safety (DGMS)](https://dgms.gov.in/)
- [Ministry of Steel, Government of India](https://steel.gov.in/)

### Research Literature
- [Health Monitoring of Conveyor Belt Using UHF RFID and Multi-Class Neural Networks](https://www.researchgate.net/publication/365429511_Health_Monitoring_of_Conveyor_Belt_Using_UHF_RFID_and_Multi-Class_Neural_Networks) *(ResearchGate)*
- [Belt Tear Detection for Coal Mining Conveyors](https://pmc.ncbi.nlm.nih.gov/articles/PMC8955949/) *(PMC8955949)*
- [Object Detection for Digital Inspection](https://ieeexplore.ieee.org/document/8999243/) *(IEEE Xplore 8999243)*

---

## Automated Verification Run

- `python -m py_compile` across all 11 Python modules in `codebase/` — **passed**
- `python -m pytest -v codebase/tests` — **5/5 passed** (`parse_errors`, `missing_and_fault_never_look_normal`, `score_progression_and_trend`, `failed_sensor_adds_nothing`, `config_matches_ncnn_model_metadata`)

*(Frontend `dashboard/` build/test was not executed locally because `node_modules` is not pre-installed.)*
