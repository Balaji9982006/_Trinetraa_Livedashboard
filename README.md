# Trinetraa — Predbelt: Intelligent Conveyor Belt Health Monitoring

> **Smart India Hackathon (SIH) 2026 · Problem Statement ID: 26008**  
> **Domain:** Smart Monitoring, Edge AI & Predictive Maintenance

**Trinetraa Predbelt** is an end-to-end predictive maintenance prototype for conveyor belt systems. It detects visible belt defects with a custom-trained **Ultralytics YOLO / NCNN** computer vision model, fuses **ESP32 sensor telemetry** (temperature, acoustic level, motor speed, IR pass count), tracks **progressive pass-based degradation** in SQLite, and presents both an **Edge HMI (Streamlit)** and an interactive **Digital Twin web dashboard (React + TanStack Start)**.

---

## Repository Structure

```text
_Trinetraa_Livedashboard/
├── codebase/     # Edge AI pipeline, trained YOLO/NCNN models, ESP32 telemetry, SQLite, Streamlit HMI & tests
├── dashboard/    # Interactive Digital Twin web simulation (React 19 + TypeScript + TanStack Start)
├── .gitignore    # Excludes virtualenvs, secrets, runtime SQLite DBs, logs, and build artifacts
└── README.md     # Project overview, architecture, and evaluation guide
```

| Directory | Role | Status |
| --- | --- | --- |
| [`codebase/`](./codebase) | **Core Prototype System** — Python background engine, trained defect detector (`.pt` + NCNN), ESP32 JSON-over-serial ingestion, degradation scoring, safety heartbeat monitor, SQLite WAL storage, Streamlit HMI, and `pytest` suite | Runnable in `DEMO` (no hardware) and `LIVE` (ESP32 + USB camera + Pi 4B) modes |
| [`dashboard/`](./dashboard) | **Digital Twin Visualization** — Browser-based synchronized physical-belt & virtual-replica interface for stakeholder walkthroughs and fault-injection demos | Runnable standalone with Node.js or Bun |

---

## System Architecture (`codebase/`)

The HMI never opens the camera or serial port directly. A single background `engine.py` thread runs the **DETECT → LOCALIZE → TRACK → ASSESS → TREND → ACT** pipeline and exposes read-only state snapshots to the UI:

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

Located under [`codebase/models/`](./codebase/models), ready for both desktop PyTorch fallback and **Raspberry Pi 4B** NCNN inference:

| Artifact | Format | Size | Purpose |
| --- | --- | --- | --- |
| `SIH26008_FINAL_best_ncnn_model/` | NCNN (`model.ncnn.bin` + `.param`) | ~12.1 MB | Primary edge deployment target |
| `SIH26008_FINAL_best.pt` | PyTorch (`Ultralytics 8.4.147`) | ~6.2 MB | Desktop/GPU fallback |

- **Task:** Object detection (`imgsz: 640 × 640`, 3-channel RGB, `stride: 32`)
- **Classes (from [`metadata.yaml`](./codebase/models/SIH26008_FINAL_best_ncnn_model/metadata.yaml)):**
  - `0: healthy_belt` — normal belt / splice surface (weight `0.0`, severity `NONE`)
  - `1: splice_open` — opening / damaged belt splice (weight `55.0`, severity `MEDIUM`)
  - `2: edge_cut` — tear or cut along belt edge (weight `70.0`, severity `HIGH`)
  - `3: center_cut` — longitudinal / central belt cut (weight `90.0`, severity `HIGH`)
- **Alignment Verified:** `config.py`, `yolo_detector.py`, `telemetry.py`, and the automated contract test in `tests/test_core.py` are locked to these exact class names and `640` input resolution.

> *Model class weights and alert thresholds in `config.py` are prototype defaults meant to be calibrated on the target industrial rig.*

---

## Fault-Tolerant Engineering Highlights

- **Never masks sensor failures as normal:** Missing fields report `N/A`; `NaN`, out-of-range values, or device `"FAULT"` flags become `FAULT` and contribute `0` points to the degradation score (rendering visible gaps in sensor plots).
- **Vision-gap honesty:** If the camera disconnects or YOLO fails during a belt pass, that pass is explicitly **not scored** and recorded in `system_events`.
- **Source isolation:** `DEMO` and `LIVE` records are tagged with `source` in every SQLite table and never mixed.
- **Heartbeat & safety separation:** Telemetry silence > 3 s marks data `STALE`; > 5 s raises `COMMUNICATION FAULT`. Motor-stop serial commands (`{"cmd":"MOTOR_STOP"}`) are gated behind `ENABLE_STOP_COMMAND=0` by default (advisory mode unless firmware implements independent failsafe handling).
- **Bounded offline persistence:** SQLite runs in `WAL` mode with automatic pruning (`MAX_ROWS_PER_TABLE = 5000`), keeping logging operational even without Wi-Fi.
- **Remote access hardening:** Optional `ADMIN_PASSWORD` locks mode switching, demo reset, and stop-latch acknowledgement using constant-time `hmac.compare_digest`. No real secrets or runtime DBs are committed.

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

Open `http://localhost:8501`. You will see live simulated belt passes progressing from `NORMAL` → `WARNING` → `CRITICAL`, the degradation trend plot, fault localization, and the `inject temperature sensor fault` toggle.

**Run the automated unit & model-contract tests:**

```bash
pip install pytest
pytest -v codebase/tests
```

**LIVE Hardware Mode (Raspberry Pi 4B + ESP32 + USB Camera):**  
See [`codebase/README.md`](./codebase/README.md) for the ESP32 JSON serial contract, `requirements-ai.txt`, `systemd` service setup, and Cloudflare Tunnel configuration.

### 2. Digital Twin Web Dashboard (`dashboard/`)

```bash
cd dashboard
npm install   # or: bun install
npm run dev   # or: bun run dev
```

Use **Power Supply → ON**, click **▶ Start Conveyor**, vary load profiles, and open **⚠ Inject Defect** (*Splice Open* / *Edge Cut* / *Center Cut*) to watch the synchronized Digital Twin halt automatically at the 7 m AI camera checkpoint.

---

## Scope & Honest Disclosures

| Capability | Status |
| --- | --- |
| Custom-trained 4-class defect detector (`SIH26008_FINAL_best`, PyTorch + NCNN) | **Included** |
| Real-time webcam + ESP32 serial JSON pipeline with SQLite WAL logging | **Implemented** (`codebase/`) |
| Pass-based EMA degradation score + least-squares trend (`INCREASING` / `STABLE` / `DECREASING`) | **Implemented** (`codebase/degradation.py`) |
| Fault-safe UI separation, sensor fault handling, and unit/contract tests | **Implemented** (`codebase/`) |
| Interactive Digital Twin walkthrough UI | **Simulated in-browser** (`dashboard/`) |
| Conceptual `65% vs 95%` card inside `dashboard/` | **Illustrative UI placeholder** (not a measured model benchmark) |
| Rupture date prediction / RUL / certified industrial safety | **Not claimed / out of MVP scope** |
| Additional industrial sensors (MPU6050, DS18B20, INMP441, HX711, thermal camera, PLC/SCADA) | **Roadmap** |

---

## Automated Verification Run

- `python -m py_compile` across all 11 Python modules in `codebase/` — **passed**
- `python -m pytest -v codebase/tests` — **5/5 passed** (`parse_errors`, `missing_and_fault_never_look_normal`, `score_progression_and_trend`, `failed_sensor_adds_nothing`, `config_matches_ncnn_model_metadata`)

*(Frontend `dashboard/` build/test was not executed in this environment because `node_modules` is not pre-installed locally.)*
