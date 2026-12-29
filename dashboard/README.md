# Trinetraa Digital Twin Dashboard (`dashboard/`)

Interactive web-based conveyor belt monitoring and **Digital Twin** simulation built with React 19, TypeScript, TanStack Start, Vite, and Tailwind CSS.

> **Simulation Notice:** Sensor telemetry (temperature, sound), defect detection events, and the conceptual Physical vs. Digital Twin comparison card (`65%` vs. `95%`) in this UI are **browser-side simulations** for workflow demonstration. The live YOLOv8/NCNN detector, ESP32 serial ingestion, SQLite logging, and Streamlit HMI reside in [`../codebase/`](../codebase).

## Features

- Synchronized **Physical Conveyor Belt** and **Digital Twin** animations (0–10 m, AI camera checkpoint at 7 m)
- Expandable **Inject Defect** control for all three fault classes (*Splice Open*, *Edge Cut*, *Center Cut*) with auto-halt on detection
- Power supply interlock (`ON` / `OFF`), load profile switcher (*Low*, *Normal*, *High*, *No Load*), simulated temperature (`°C`) and sound (`dB`) meters
- Live 8-stage **Process Block Diagram** and timestamped `info` / `edge` / `cloud` telemetry log feed

## Local Development

```bash
npm install   # or: bun install
npm run dev   # or: bun run dev
```

| Script | Purpose |
| --- | --- |
| `npm run dev` | Start development server |
| `npm run build` | Build production bundle |
| `npm run preview` | Preview production build |
| `npm run test` | Run Vitest suite |
| `npm run lint` | Run ESLint |

## Note on External Asset Reference

`src/assets/splice.jpg.asset.json` references a hosted asset path used for the *Splice Open* visual marker during simulation. For offline or standalone builds, replace it with a local image under `public/`.
