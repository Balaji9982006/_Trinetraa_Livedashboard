# Trinetraa — Predbelt: Intelligent Conveyor Belt Digital Twin

> **Smart India Hackathon (SIH) 2026 · Problem Statement ID: 26008**  
> **Domain:** Smart Monitoring & Predictive Maintenance

**Trinetraa Predbelt** is an AI-oriented predictive maintenance and digital twin platform designed to monitor conveyor belt health, detect belt anomalies early, and support condition-based maintenance. It combines a real-time **Digital Twin Live Dashboard** with an extensible repository layout for edge AI, sensor ingestion, and cloud alerting integrations.

---

## Repository Structure

```text
_Trinetraa_Livedashboard/
├── dashboard/    # Live React + TanStack Start Digital Twin web dashboard
├── codebase/     # Reserved for core Edge AI, IoT/firmware, and backend codebase
└── README.md     # Project overview, architecture, and setup guide
```

| Directory | Status | Description |
| --- | --- | --- |
| [`dashboard/`](./dashboard) | Active | Interactive web-based conveyor belt monitoring dashboard and synchronized Digital Twin simulation built with React, TypeScript, TanStack Start, Vite, and Tailwind CSS. |
| [`codebase/`](./codebase) | Reserved | Dedicated folder for upcoming hardware/sensor firmware, computer vision & Edge AI models, and backend/cloud telemetry services. |

---

## System Architecture & Process Flow

The dashboard models an 8-stage end-to-end predictive maintenance pipeline reflected live in the **Process Block Diagram** view:

```mermaid
flowchart LR
    A["1. Power Supply<br/>(ON / OFF)"] --> B["2. Drive Motor<br/>(Running / Idle)"]
    B --> C["3. Ore Loading<br/>(Low / Normal / High / None)"]
    C --> D["4. Conveyor Belt<br/>(0–10 m)"]
    D --> E["5. Sensors<br/>(Temperature & Sound)"]
    E --> F["6. AI Camera<br/>(7 m Checkpoint)"]
    F --> G["7. Edge Processing<br/>(Defect Detection)"]
    G --> H["8. Cloud & Alerts<br/>(Future Integration)"]
```

---

## Key Features (Live Dashboard)

The current interactive prototype inside [`dashboard/`](./dashboard) includes:

- **Physical Conveyor Belt Simulation (0–10 m):** Animated 3D-perspective conveyor visualization with load-dependent ore spawning and an AI camera checkpoint at the **7 m mark**.
- **Synchronized Digital Twin (Virtual Replica):** Mirrors belt movement, item positions, live object count, belt speed (`1.0 m/s` running / `0.0 m/s` idle), and fault counters in real time.
- **Defect Injection & Auto-Halt Workflow:** Expandable **Inject Defect** control supporting three conveyor fault scenarios:
  - **Splice Open**
  - **Edge Cut**
  - **Center Cut**  
  When an injected defect reaches the 7 m AI camera checkpoint, the system logs an `EDGE AI` detection event, raises a simulated maintenance alert, and halts the conveyor belt until reset.
- **Power Supply & Condition Monitoring Meters:**
  - Main power toggle (`ON` / `OFF`) with interlock preventing motor start when unpowered or faulted.
  - Simulated **Belt Temperature** (`°C`, 20–100 °C scale: *Normal* / *Warm* / *Critical*).
  - Simulated **Sound Detection** (`dB`, 0–100 dB scale: *Normal* / *Elevated* / *Abnormal*).
- **Load Profile & Twin Controls:** Start/Stop conveyor, switch between *Low*, *Normal*, *High*, and *No Load* profiles, and perform full system reset.
- **Detection Accuracy Comparison Panel:** Illustrative comparison card contrasting physical inspection conditions vs. digital twin sensor visibility (`65%` vs. `95%` conceptual visualization in the prototype).
- **Real-Time Telemetry Log Feed:** Timestamped console categorizing `info`, `edge` (Edge AI), and `cloud` (alert/fault) events.

> **Prototype Note:** Sensor readings, defect detection triggers, and cloud alert logs in `dashboard/` are currently **simulated in-browser** to demonstrate the operational workflow and Digital Twin UX. Live hardware telemetry, trained computer vision inference, and cloud backend services are designated for integration under `codebase/`.

---

## Tech Stack (`dashboard/`)

- **Framework:** [TanStack Start](https://tanstack.com/start) & [TanStack Router](https://tanstack.com/router) (SSR-capable React framework)
- **UI & Visualization:** React 19, TypeScript 5.8, Tailwind CSS v4, Radix UI / shadcn-ui, Lucide Icons, Recharts
- **State & Data:** TanStack React Query, React Hook Form, Zod
- **Build & Quality Tooling:** Vite 8, Vitest, Testing Library, ESLint, Prettier

---

## Getting Started (Local Development)

### Prerequisites
- [Node.js](https://nodejs.org/) (v20+ recommended) with `npm`, **or** [Bun](https://bun.sh/) (a `bun.lock` lockfile is included).

### Run the Dashboard

```bash
# 1. Clone the repository
git clone https://github.com/Balaji9982006/_Trinetraa_Livedashboard.git
cd _Trinetraa_Livedashboard/dashboard

# 2. Install dependencies
npm install
# or: bun install

# 3. Start the development server
npm run dev
# or: bun run dev
```

### Available Scripts

Run these commands inside `dashboard/`:

| Command | Description |
| --- | --- |
| `npm run dev` | Start the Vite development server |
| `npm run build` | Build the production bundle |
| `npm run preview` | Preview the production build locally |
| `npm run test` | Run unit tests with Vitest |
| `npm run lint` | Run ESLint across the dashboard project |
| `npm run format` | Format code with Prettier |

---

## Evaluation Walkthrough (For Judges & Faculty)

1. Open the running dashboard (`npm run dev` → local URL shown in terminal).
2. Switch **Power Supply** to **ON**.
3. Click **▶ Start Conveyor** and observe both the Physical Belt and Digital Twin running in sync along with temperature and sound telemetry changes.
4. Vary load levels (**Low / Normal / High / Remove Load**) to observe responsive telemetry and item density.
5. Open **⚠ Inject Defect** and select **Splice Open**, **Edge Cut**, or **Center Cut**.
6. Watch the fault pass the **7 m AI Camera** mark — the system logs an Edge AI detection, raises a simulated maintenance alert, and halts the belt automatically.
7. Click **🔄 Reset System** to clear fault flags and resume operation.

---

## Roadmap

- [x] Interactive Physical Belt & synchronized Digital Twin simulation (`dashboard/`)
- [x] Defect injection menu (*Splice Open*, *Edge Cut*, *Center Cut*) with auto-halt flow
- [x] Live process block diagram and categorized telemetry log stream
- [ ] Hardware sensor ingestion pipeline (temperature, acoustic/vibration, PLC/motor status) under `codebase/`
- [ ] Real-time computer vision / Edge AI inference integration at camera checkpoints
- [ ] Cloud backend, persistent telemetry storage, and automated maintenance ticketing alerts

---

## Project Context

Developed for **Smart India Hackathon (SIH) 2026 — Problem Statement ID: 26008**.  
This repository tracks the live dashboard prototype and prepares the structure for full-stack hardware/AI integration.
