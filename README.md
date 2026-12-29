# Belt Joint Rupture and Conveyor Belt Damages in Iron Ore Mining Industry: Intelligent Monitoring and Prediction of Conveyor Belt Joint Rupture and Damages in Iron Ore Mining Industry

### PredBelt – Intelligent Conveyor Anomaly Detector & Predictor

[![SIH 2026](https://img.shields.io/badge/SIH_2026-PS_SIH26008-0b5394)](#problem-statement)
[![Theme](https://img.shields.io/badge/Theme-Smart_Automation-1f6feb)](#problem-statement)
[![Category](https://img.shields.io/badge/Category-Hardware-2ea043)](#problem-statement)
[![Status](https://img.shields.io/badge/Evaluation-Under_SIH_Inspection-d97706)](#scope--honest-disclosures)
[![Live Digital Twin](https://img.shields.io/badge/Live_Demo-Digital_Twin-0ea5e9)](https://trinetraa-predbelt.lovable.app/)
[![Hardware Demo](https://img.shields.io/badge/YouTube-Hardware_Prototype-ff0000?logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=JYtppd1aMqA)

> **Team Name:** `_Trinetraa_` · **Team ID:** `161751` · **Smart India Hackathon 2026 | Problem Statement: `SIH26008`**

---

## Project Overview

Conveyor belt damage — including cuts and splice failures — can lead to unexpected downtime, costly repairs, and operational risks in mining and material-handling environments. **PredBelt** is an affordable, AI-powered conveyor belt monitoring prototype designed to detect visible belt damage, integrate physical sensor monitoring, and support earlier, more informed inspection and maintenance decisions.

**Objective:** To develop an affordable prototype (`~₹11,500` prototype tier) that combines computer vision and sensor-based monitoring to identify conveyor belt anomalies and support condition-based maintenance decisions.

---

## Quick Links for Judges & Evaluators

| Resource | Link |
| --- | --- |
| **Live Digital Twin Dashboard** | [trinetraa-predbelt.lovable.app](https://trinetraa-predbelt.lovable.app/) |
| **Hardware Prototype Demo Video** | [Watch on YouTube (`youtu.be/JYtppd1aMqA`)](https://www.youtube.com/watch?v=JYtppd1aMqA) |
| **Hardware Prototype BOM** | [`docs/HARDWARE_BOM.md`](./docs/HARDWARE_BOM.md) |
| **Competitive Benchmark** | [Markdown Summary](./docs/COMPETITIVE_BENCHMARK.md) · [PDF Slide](./docs/competitive-benchmark.pdf) |
| **Business Model Canvas & Feasibility** | [Markdown Summary](./docs/BUSINESS_MODEL_CANVAS.md) · [PDF Slide](./docs/business-model-canvas.pdf) |
| **Core Edge AI, Models & HMI** | [`codebase/`](./codebase) |
| **Digital Twin Source Code** | [`dashboard/`](./dashboard) |

---

## Problem Statement

- **Problem Statement ID:** `SIH26008`
- **Official Title:** *Belt Joint Rupture and Conveyor Belt Damages in Iron Ore Mining Industry: Intelligent Monitoring and Prediction of Conveyor Belt Joint Rupture and Damages in Iron Ore Mining Industry.*
- **Theme:** Smart Automation
- **Category:** Hardware
- **Team Name:** `_Trinetraa_` · **Team ID:** `161751`

---

## Key Features

- **AI-Based Defect Detection:** Uses computer vision (`YOLOv8n`) to identify visible conveyor belt anomalies across 4 classes: `healthy_belt`, `splice_open`, `edge_cut`, and `center_cut`.
- **Edge AI Processing:** Deploys the trained vision model on a **Raspberry Pi 4 Model B (8 GB)** via **NCNN** for local, low-latency inference (with PyTorch `.pt` fallback).
- **Sensor Monitoring:** Integrates physical sensors (temperature, acoustic level, motor speed, and IR pass-count proximity sensing) to collect machine-condition data.
- **Real-Time Monitoring:** Provides a live camera feed, bounding-box detection results, health condition status, and SQLite-backed event history.
- **Predictive Maintenance Direction:** Combines visual and sensor evidence across belt passes via progressive degradation scoring and trend analysis to support earlier inspection and maintenance decisions.

---

## Technology Stack & Hardware Summary

- **Compute & Vision:** Raspberry Pi 4 Model B (8 GB), `YOLOv8n`-based computer vision (`Ultralytics 8.4.147`), OpenCV, and NCNN
- **Application & Data:** Python, **Streamlit** (Edge HMI committed in [`codebase/app.py`](./codebase/app.py)), SQLite (`WAL` mode), React 19 + TypeScript + TanStack Start (Digital Twin simulation in [`dashboard/`](./dashboard))
- **Embedded Sensors & Control Hardware:** USB webcam, DHT11 (temperature/humidity), LM358 sound sensor, IR proximity sensor, L298N motor driver, 500 RPM geared DC motor, 0.96-inch I2C OLED display (listing: SSD1315)
- **Full Bill of Materials & Assembly Supplies:** See [`docs/HARDWARE_BOM.md`](./docs/HARDWARE_BOM.md) (power supplies, Samsung EVO Select 32 GB microSD, hard-cloth stitched belt, brackets, rollers, and assembly materials).

---

## Repository Structure

```text
_Trinetraa_Livedashboard/
├── codebase/     # Edge AI pipeline, trained YOLO/NCNN models, serial telemetry, SQLite, Streamlit HMI & tests
├── dashboard/    # Interactive Digital Twin web simulation (React 19 + TypeScript + TanStack Start)
├── docs/         # Hardware BOM, Competitive Benchmark & Business Model Canvas (PDF + Markdown)
├── .gitignore    # Excludes virtualenvs, secrets, runtime SQLite DBs, logs, and build artifacts
└── README.md     # Project overview, architecture, benchmarks, references & evaluation guide
```

---

## System Architecture (`codebase/`)

The HMI never opens the camera or serial port directly. A single background `engine.py` thread runs the **DETECT → LOCALIZE → TRACK → ASSESS → TREND → ACT** pipeline and exposes read-only snapshots to the UI:

```mermaid
flowchart LR
    CAM["USB Webcam<br/>camera.py (5 fps)"] --> YOLO["YOLO / NCNN Detector<br/>yolo_detector.py"]
    ESP["Embedded Sensor Node<br/>(Temp, Sound, RPM, IR Pass)"] --> TEL["Serial JSON Validator<br/>telemetry.py (115200 baud)"]
    YOLO --> ENG["Background Pipeline<br/>engine.py (1 infer/s)"]
    TEL --> ENG
    ENG --> DEG["Degradation Scorer<br/>degradation.py (EMA + slope)"]
    ENG --> SAF["Heartbeat & Safety Latch<br/>safety.py"]
    ENG --> DB["SQLite (WAL, bounded)<br/>database.py"]
    ENG --> UI["Streamlit HMI<br/>app.py (read-only snapshot)"]
```

---

## Trained Defect Detection Model

Located under [`codebase/models/`](./codebase/models), supporting both desktop PyTorch fallback and **Raspberry Pi 4 Model B** NCNN edge inference:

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

> *License & prototype note:* Export metadata lists Ultralytics **AGPL-3.0**. Class weights and alert thresholds in `config.py` are prototype defaults to be calibrated on the target industrial rig.

---

## Competitive Positioning (`~₹11,500` Prototype)

Full comparison: [`docs/COMPETITIVE_BENCHMARK.md`](./docs/COMPETITIVE_BENCHMARK.md) · [`docs/competitive-benchmark.pdf`](./docs/competitive-benchmark.pdf)

| Feature | **PredBelt (Ours)** | Fenner Dunlop EagleEye | Continental SpliceProtect | ABB Conveyor Instrumentation |
| --- | --- | --- | --- | --- |
| **Detection Method** | Vision (YOLOv8n) + acoustic + motion fusion | Steel-cord sensors + inductive loop rip detection | Magnetic markers, splice elongation | Drive / PLC-based condition monitoring |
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

**LIVE Hardware Mode (Raspberry Pi 4B + Sensor Node + USB Camera):**  
See [`codebase/README.md`](./codebase/README.md) for the serial JSON contract, `requirements-ai.txt`, `systemd` service setup, and Cloudflare Tunnel instructions.

### 2. Digital Twin Web Dashboard (`dashboard/`)

Open the deployed demo directly at **[trinetraa-predbelt.lovable.app](https://trinetraa-predbelt.lovable.app/)**, or run locally:

```bash
cd dashboard
npm install   # or: bun install
npm run dev   # or: bun run dev
```

Use **Power Supply → ON**, click **▶ Start Conveyor**, vary load profiles, and open **⚠ Inject Defect** (*Splice Open* / *Edge Cut* / *Center Cut*) to watch the synchronized Digital Twin halt automatically at the 7 m AI camera checkpoint.

---

## Scope & Honest Disclosures

> **SIH 2026 Status:** Prototype submission is currently **under SIH evaluation**; no selection or results have been released yet.

| Capability | Status in This Repository |
| --- | --- |
| Custom-trained 4-class defect detector (`SIH26008_FINAL_best`, PyTorch + NCNN) | **Implemented** (`codebase/models/`) |
| Real-time webcam + serial JSON telemetry pipeline with SQLite WAL logging | **Implemented** (`codebase/`) |
| Pass-based EMA degradation score + least-squares trend (`INCREASING` / `STABLE` / `DECREASING`) | **Implemented** (`codebase/degradation.py`) |
| Fault-safe UI separation, sensor fault handling, and unit/contract tests | **Implemented** (`codebase/`) |
| Interactive Digital Twin walkthrough UI | **Live simulation** ([link](https://trinetraa-predbelt.lovable.app/)) & [`dashboard/`](./dashboard) |
| Physical rig BOM (RPi 4B 8 GB, DHT11, LM358, IR, L298N, 500 RPM motor, SSD1315 OLED) | **Documented** ([`docs/HARDWARE_BOM.md`](./docs/HARDWARE_BOM.md)) |
| Conceptual `65% vs 95%` card inside `dashboard/` | **Illustrative UI placeholder** (not a measured model benchmark) |
| Microcontroller firmware, SSD1315 OLED driver, DHT11 humidity logging | **Not yet committed in `codebase/`** |
| Physics-based Paris-law crack-growth / RUL estimator, SMS/email alerts, Modbus/OPC UA | **Planned roadmap** |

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
