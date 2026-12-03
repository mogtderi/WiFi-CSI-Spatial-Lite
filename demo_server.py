"""
WiFi-CSI Spatial Sensing — Public Lite Server (Simulation Only)
----------------------------------------------------------------
This public demo streams synthetic CSI frames over WebSocket at a
capped rate (10 Hz) to evaluate the 3D Spatial Studio dashboard.

Excluded from this public release:
  - Hardware firmware & real-time 50 Hz serial ingestion
  - SVD-based stationary breathing rate (BPM) extraction
  - Adaptive RF baseline auto-calibration
"""

import asyncio
import json
import math
import random
import time
import websockets

HOST = "localhost"
PORT = 8765
DEMO_FPS = 10  # Capped at 10 Hz in Lite Edition (Full Edition: 50 Hz)

# Automated demo scenario loop: (state, duration_seconds, people_count)
DEMO_CYCLE = [
    ("stand", 10, 1),
    ("walk", 8, 2),
    ("stand", 10, 3),
    ("empty", 6, 0),
]


def generate_demo_frame(elapsed: float) -> dict:
    total_cycle = sum(dur for _, dur, _ in DEMO_CYCLE)
    t = elapsed % total_cycle

    state, people = "stand", 1
    acc = 0
    for s, dur, count in DEMO_CYCLE:
        if t < acc + dur:
            state, people = s, count
            break
        acc += dur

    if state == "empty":
        motion = round(random.uniform(0.02, 0.08), 2)
        bpm = 0.0
        base = 11.5
        amp_var = 0.35
        rssi = -73
    elif state == "stand":
        motion = round(random.uniform(0.18, 0.30), 2)
        bpm = 15.0  # Static placeholder in Lite Edition
        breath = math.sin(2.0 * math.pi * (bpm / 60.0) * elapsed)
        base = 17.5 + breath * 1.5
        amp_var = 0.85
        rssi = -67
    else:  # walk
        motion = round(random.uniform(0.68, 0.94), 2)
        bpm = 0.0
        base = 22.0 + math.sin(elapsed * 4.5) * 3.8
        amp_var = 3.1
        rssi = -64

    csi_amp = [
        round(
            max(1.0, base + math.sin(i * 0.28 + elapsed * 1.4) * 2.4 + random.uniform(-amp_var, amp_var)),
            2,
        )
        for i in range(32)
    ]

    return {
        "edition": "LITE_DEMO",
        "state": state,
        "bpm": bpm,
        "motion": motion,
        "rssi": rssi,
        "people_count": people,
        "csi_amp": csi_amp,
    }


async def ws_handler(websocket):
    print("[LITE] Dashboard connected.")
    start_time = time.time()
    try:
        while True:
            frame = generate_demo_frame(time.time() - start_time)
            await websocket.send(json.dumps(frame))
            await asyncio.sleep(1.0 / DEMO_FPS)
    except websockets.exceptions.ConnectionClosed:
        print("[LITE] Dashboard disconnected.")


async def main():
    print("=" * 56)
    print("  WiFi-CSI Spatial Sensing — LITE DEMO SERVER")
    print(f"  Endpoint : ws://{HOST}:{PORT}")
    print(f"  Rate Cap : {DEMO_FPS} Hz (Simulated Stream)")
    print("  Note     : Live Hardware & DSP modules are locked.")
    print("=" * 56)
    async with websockets.serve(ws_handler, HOST, PORT):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())