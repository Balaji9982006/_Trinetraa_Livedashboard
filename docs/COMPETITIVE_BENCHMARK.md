# Competitive Benchmark — PredBelt vs. Industrial Systems

> Source slide: [`competitive-benchmark.pdf`](./competitive-benchmark.pdf)

PredBelt targets a gap left open by enterprise steel-cord belt-monitoring systems: **retrofit-friendly, low-cost condition monitoring for fabric conveyor belts, SME mines, pilot rigs, and educational labs.**

| Feature | **PredBelt (Ours)** | Fenner Dunlop EagleEye | Continental SpliceProtect | ABB Conveyor Instrumentation |
| --- | --- | --- | --- | --- |
| **Detection Method** | Vision (YOLO) + acoustic + motion fusion | Steel-cord sensors + inductive loop rip detection | Magnetic markers, splice elongation | Drive / PLC-based condition monitoring |
| **Target Belt Type** | Hard-friction fabric belt (rubber / denim-equivalent) | Steel-cord belts only | Steel-cord belts only | General industrial |
| **Fault Localization** | Yes — IR pass-count / frame-X tagged localization | Yes — precise cord / rip location | Yes — per-splice ID | Drive-level, not belt-surface |
| **Early-Warning Logic** | Detection + Trend — Progressive Degradation Scoring | Real-time anomaly threshold | Elongation threshold vs. baseline | Threshold-based alarms |
| **Approx. Cost Tier** | **~₹11,500** *(prototype)* | Enterprise — custom quoted | Enterprise — custom quoted | Enterprise — custom quoted |
| **Best Suited For** | Low-cost retrofit, SME mines, education | Large-scale steel-cord mining conveyors | High-tension steel-cord conveyors | Integrated plant automation systems |

## Honest Positioning

PredBelt does **not** claim to outperform certified industrial systems engineered for high-tension steel-cord mining belts. Instead, it brings the same early-warning, condition-based maintenance principle at a fraction of the prototype cost as a retrofit-friendly monitoring layer for belts and budgets those enterprise systems do not address.
