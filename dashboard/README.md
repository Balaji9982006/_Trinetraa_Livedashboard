# Trinetraa PredBelt Digital Twin Dashboard (`dashboard/`)

Standalone, offline-resilient **Digital Twin** simulation built with React 19, TypeScript, TanStack Start, Vite, and Tailwind CSS.

> **Offline Replay Notice:** Sensor telemetry (temperature, sound), **Splice ID (`J-01`)**, analytical Paris' Law **da/dN / RUL** indicators, **Safety Relay** state, and the conceptual Physical vs. Digital Twin comparison card (`65%` vs. `95%`) are **browser-side simulations** so evaluators can test the UI without connecting a Raspberry Pi 4B. Live YOLOv8n/NCNN inference, serial telemetry parsing, SQLite WAL storage, Paris' Law helper functions, and the Streamlit HMI live in [`../codebase/`](../codebase).

## Features

- Synchronized **Physical Conveyor Belt** and **Digital Twin** animations (0–10 m, AI camera checkpoint at 7 m)
- Expandable **Inject Defect** menu (*Splice Open*, *Edge Cut*, *Center Cut*) with automatic halt on detection
- Predictive Twin diagnostic strip showing **Splice ID**, simulated **Paris' Law crack growth (`da/dN`) & RUL**, **NCNN Offline Replay** mode (no fabricated latency), and **Safety Relay** status
- Graceful image fallback if the external `splice.jpg.asset.json` asset URL is unreachable offline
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

## Live Hosted Demo

[https://trinetraa-predbelt.lovable.app/](https://trinetraa-predbelt.lovable.app/)
