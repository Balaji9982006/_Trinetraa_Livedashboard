# Business Model Canvas & Feasibility — PredBelt

> Source slide: [`business-model-canvas.pdf`](./business-model-canvas.pdf)  
> **SIH 2026 · PS `SIH26008` · Team `_Trinetraa_` (ID `161751`)**

## Business Model Canvas

| Pillar | Summary |
| --- | --- |
| **Key Partnerships** | **NMDC & Mining Operators** (field validation & deployment) · **Conveyor OEMs** (conveyor-system integration) · **Industrial Automation Partners** (PLC/SCADA integration) · **Sensor & AI Partners** (industrial sensing & validation) · **Research Institutions** (dataset & predictive-maintenance research) |
| **Key Activities** | Real-time belt health monitoring · AI-based splice & damage detection · Multimodal sensor-data fusion · Progressive degradation & trend analytics · Predictive-maintenance alerts · Model retraining & field validation |
| **Key Resources** | Raspberry Pi 4B + ESP32 edge hardware · Camera & multimodal sensing suite · Custom YOLO defect-detection model (PyTorch + NCNN) · Conveyor defect/degradation dataset · Progressive degradation analytics · Embedded AI & automation engineering |
| **Value Propositions** | **Detect → Localize → Track → Assess → Trend → Act** · Early identification of belt-joint deterioration · Position-tagged fault localization · Degradation tracking across repeated belt passes · Low-latency Edge AI · Condition-based maintenance decisions · Reduced reliance on reactive manual inspection |
| **Customer Relationships** | Continuous automated monitoring · Real-time condition alerts · Operator-focused health status · Historical degradation & event records · Maintenance-oriented recommendations · Future remote monitoring support |
| **Channels** | NMDC / mining-site pilot deployment · Direct industrial deployment · Conveyor OEM partnerships · Industrial automation integrators · Mining technology demonstrations · Research & institutional collaborations |
| **Customer Segments** | **Primary:** Iron-ore mining companies · Conveyor operation & maintenance teams · Mining control-room operators · Bulk-material handling industries · Conveyor OEMs & system integrators · Industrial asset-management teams |
| **Cost Structure** | Edge computing & sensing hardware (~₹11,500 prototype tier) · Camera & industrial sensor deployment · AI dataset collection & model training · Conveyor-system integration · Installation & calibration · Software/model maintenance · Field validation & industrial testing |
| **Revenue Streams** | System installation & deployment · Conveyor health-monitoring contracts · Predictive-maintenance analytics · PLC/SCADA integration services · Annual maintenance & support · Multi-conveyor enterprise deployment · Hardware/software upgrades |

---

## Feasibility & Viability

- **Technical Feasibility:** Working prototype combining Raspberry Pi 4B, custom YOLO/NCNN detector, webcam, acoustic/temperature/RPM/IR sensing via ESP32, SQLite WAL persistence, Streamlit HMI, and an interactive Digital Twin simulator.
- **Operational Feasibility:** Designed for non-intrusive retrofit monitoring without halting production; planned on-site OLED readout for operators.
- **Economic Feasibility:** Built with affordable off-the-shelf components (~₹11,500 prototype) and open-source software; does not require replacing existing conveyor infrastructure.

## Key Challenges & Mitigations

| Challenge | Planned / Implemented Mitigation |
| --- | --- |
| **Data Gaps** — limited real-life mining belt failure data | Lab-created defects on the scaled test rig combined with synthetic augmentation |
| **Model Reliability** — lighting, dust, and vibration noise | Multimodal sensing + fault-safe handling (`FAULT`/`N/A` separation, unscored vision-fault passes) + Digital Twin cross-verification |
| **Operational Trust** — hesitation toward automated alerts | Explainable condition scores, clear `NORMAL / WARNING / CRITICAL` stages, trend direction, and operator-acknowledged stop latch |
| **Integration Issues** — connecting to legacy SCADA/PLC | Modular software architecture with planned Modbus / OPC UA connectivity |

## Stakeholder Impact

- **Maintenance Crew:** Targeted, explainable alerts reduce manual inspection time and eliminate guesswork on which splice needs attention.
- **Plant / Shift Supervisors:** Early warnings convert unplanned emergency breakdowns into scheduled maintenance windows.
- **Mining Operations Management:** Lower repair costs, reduced material spillage, and less unplanned downtime from avoidable belt breakages.
- **Workers Near Conveyors:** Lower injury risk from sudden, unpredicted belt failures during operation.
