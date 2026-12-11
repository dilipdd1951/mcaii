# Visual Architecture & Protocol Diagrams (Chapters 21–40)

---

## 1. Shipboard Purdue Model & Zero-Trust Boundaries (Chapters 21–24)

```text
================================================================================
              SHIPBOARD PURDUE MODEL & ZERO-TRUST SEGMENTATION
================================================================================

  +--------------------------------------------------------------------------+

  | LEVEL 4–5: Shore Fleet Ops, VSAT / Starlink LEO & Crew Wi-Fi (VLAN 10)   |
  +--------------------------------------------------------------------------+
                                       |
                        [ MARITIME NEXT-GEN FIREWALL ]
                                       |
  +--------------------------------------------------------------------------+

  | LEVEL 3.5 (IDMZ): Bastion Jump Host, Offline AV Staging & Vendor VPN      |
  +--------------------------------------------------------------------------+

                     |                                     |
       [ Hardware Data Diode ]               [ Read-Only Telemetry Tap ]
                     v                                     v
  +-----------------------------------+ +------------------------------------+

  | LEVEL 2–3: BRIDGE NAVIGATION OT   | | LEVEL 2–3: ENGINE & CARGO OT       |
  | - Primary & Backup ECDIS          | | - Integrated Automation (IAS)      |
  | - Radar / ARPA & VDR              | | - Power Management System (PMS)    |
  | - Integrated Bridge System (IBS)  | | - Ballast & Cargo Control HMIs     |
  +-----------------------------------+ +------------------------------------+

                     |                                     |
                     +------------------+------------------+
                                        v
  +--------------------------------------------------------------------------+

  | LEVEL 0–1: FIELD SENSORS, ACTUATORS & PLCs (AIR-GAPPED / HARDENED)       |
  | GNSS Receivers &bull; AIS Transponders &bull; Gyro &bull; Main Engine &amp; Steering Gear |
  +--------------------------------------------------------------------------+
================================================================================
```

| Purdue Zone | Network Policy | Permitted Traffic |
| :--- | :--- | :--- |
| **Level 4–5 (IT / Crew)** | Untrusted / Internet-facing | HTTPS, Email, Crew Welfare (strictly isolated from OT) |
| **Level 3.5 (IDMZ)** | Authenticated staging buffer | Time-bound OEM vendor MFA sessions & virus-scanned updates |
| **Level 2–3 (Bridge/Engine)** | Restricted OT control zone | IEC 61162-450 multicast & local HMI telemetry only |
| **Level 0–1 (Field I/O)** | Physical & serial isolation | NMEA 0183 / CAN bus / hardwired 4–20mA sensor loops |

---

## 2. GNSS Spoofing Detection & Bridge Fallback Flow (Chapters 26–30)

```text
+-----------------------+      +-----------------------+      +-----------------------+

| 1. RF THREAT INJECT   |      | 2. BRIDGE CROSS-CHECK |      | 3. OOW FALLBACK ACT   |
|-----------------------|      |-----------------------|      |-----------------------|
| - False L1/L5 Signal  | ---> | - GNSS vs Gyro + Log  | ---> | - Switch ECDIS to DR  |
| - C/N0 Power Spike    |      | - Radar Parallel Index|      | - Visual/Radar Fixing |
| - Clock / HDOP Jump   |      | - Multi-Constellation |      | - Log VDR & Alert DPA |
+-----------------------+      +-----------------------+      +-----------------------+
```

| Detection Indicator | Normal Baseline | Spoofing / Jamming Red Flag |
| :--- | :--- | :--- |
| **Signal-to-Noise (C/N0)** | Steady 38–48 dB-Hz across satellites | Sudden uniform jump across all channels |
| **Position vs. Dead Reckoning** | Matches Gyro + Speed Log within 0.1 NM | Instant position jump or drift toward shoals |
| **UTC Clock & AIS** | Synchronized to atomic GNSS time | Sudden UTC time offset or "ghost" AIS targets |

---

## 3. Low-Bandwidth Edge AI & Satellite SOC Pipeline (Chapters 33–40)

```text
+-----------------------+      +-----------------------+      +-----------------------+

|  1. PASSIVE SPAN TAP  |      | 2. ONBOARD EDGE AI    |      |  3. SHORE FLEET SOC   |
|-----------------------|      |-----------------------|      |-----------------------|
| - Hardware Data Diode | ---> | - Local Anomaly Score | ---> | - STIX/TAXII JSON     |
| - Zero Packet Inject  |      | - 99% Log Compression |      | - < 5 KB Alert Bursts |
| - Safe for Steering   |      | - Works Offline       |      | - VSAT / LEO Ready    |
+-----------------------+      +-----------------------+      +-----------------------+
```

| Pipeline Stage | Bandwidth / Resource Profile | Operational Benefit |
| :--- | :--- | :--- |
| **Passive SPAN Tap** | 0 kbps injected onto ship OT buses | Guarantees zero interference with class-approved equipment |
| **Onboard Edge AI** | Runs locally on ruggedized marine IPC | Detects anomalies even during total SATCOM blackouts |
| **Shore SOC Uplink** | < 5 KB compressed JSON alerts | Transmits cleanly over constrained Iridium, VSAT, or Starlink |
