# WiFi-CSI Spatial Sensing (Lite Demo)

![Edition](https://img.shields.io/badge/Edition-Lite%20Demo-00e5ff?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?style=flat-square)
![WebSocket](https://img.shields.io/badge/Stream-WebSocket%2010Hz-00ff9d?style=flat-square)
![Privacy](https://img.shields.io/badge/Camera-None%20(RF%20Only)-ff9100?style=flat-square)

A privacy-preserving, camera-free indoor sensing system based on **Wi-Fi Channel State Information (CSI)**, paired with a real-time **3D Spatial Analytics Dashboard**.

> **Notice:** This repository contains the **feature-locked Lite Demo** for visualization and evaluation using synthetic CSI streams. Live hardware firmware, 50 Hz serial ingestion, and DSP vital-sign extraction pipelines are excluded from this public release.

<!-- Uncomment the line below after adding your preview.gif to assets/ -->
<!-- ![Dashboard Preview](assets/preview.gif) -->

---

## Core Capabilities
- **Presence Detection:** Identifies indoor occupancy solely from multipath Wi-Fi signal perturbations.
- **Motion vs. Stationary Classification:** Distinguishes active movement from still states in real time.
- **Non-Invasive Vital Sign Monitoring:** Estimates stationary breathing rate (BPM) without wearable or optical sensors *(Full Edition)*.
- **3D Spatial & RF Analytics:** Combines a 3D indoor viewport with a 32-subcarrier amplitude spectrum, activity monitor, and time-frequency waterfall heatmap.

---

## System Architecture (Lite vs. Full)

```text
[Full Edition]  RF Link (50Hz) ──▶ Signal Denoising + SVD/FFT DSP ──▶ WebSocket ──▶ 3D Studio
[Lite Edition]  Synthetic CSI Generator (10Hz Capped)             ──▶ WebSocket ──▶ 3D Studio
