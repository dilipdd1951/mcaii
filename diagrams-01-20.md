# Visual Architecture & Protocol Diagrams (Chapters 1–20)

---

## 1. IMO MSC.428(98) & ISM Code Cyber Risk Lifecycle (Chapters 1–5)

```text
+-------------------+     +-------------------+     +-------------------+

|   1. IDENTIFY     |     |   2. PROTECT      |     |    3. DETECT      |
|-------------------|     |-------------------|     |-------------------|
| - OT/IT Inventory | --> | - VLAN Isolation  | --> | - Passive SPAN    |
| - Critical Bridge |     | - USB Port Locks  |     | - Bridge Alarms   |
|   & Engine Assets |     | - Role-Based Auth |     | - Anomaly Logs    |
+-------------------+     +-------------------+     +-------------------+
          ^                                                   |
          |                                                   v
+-------------------+                               +-------------------+

|    5. RECOVER     |                               |    4. RESPOND     |
|-------------------|                               |-------------------|
| - Offline Golden  | <---------------------------- | - Isolate Host    |
|   Image Restore   |   Continuous ISM Audit Loop   | - Manual Fallback |
| - DR/EP Nav Mode  |   (DOC & Annual SMS Review)   | - Alert DPA/Flag  |
+-------------------+                               +-------------------+
```

| NIST / IMO Function | Shipboard Implementation | Audit Evidence (PSC / SIRE 2.0) |
| :--- | :--- | :--- |
| **Identify** | Maintain live register of ECDIS, GNSS, AIS, VDR, and Engine PLCs | Signed OT/IT Asset & Software Inventory |
| **Protect** | Air-gap or firewall bridge/engine buses from crew Wi-Fi and VSAT | Network Topology Diagram & USB Policy |
| **Detect** | Monitor switch SPAN ports passively without injecting traffic | SIEM / Edge Alert Logs & Bridge Checklist |
| **Respond** | Disconnect compromised workstation; switch to backup navigation | Ship-to-Shore Cyber Incident Playbook |
| **Recover** | Restore clean OS from offline verified media; verify manual controls | Annual Tabletop Drill & Backup Test Log |

---

## 2. Shipboard IT vs. OT Convergence & Exposure Vectors (Chapters 6–12)

```text
================================================================================
              SHIPBOARD IT vs. OT CONVERGENCE & PIVOT BOUNDARY
================================================================================

  [ INFORMATION TECHNOLOGY (IT) ]             [ OPERATIONAL TECHNOLOGY (OT) ]
  -------------------------------             -------------------------------
  * Master & Chief Eng. Admin PCs             * ECDIS, Radar, AIS & Gyro
  * Crew Welfare Wi-Fi & BYOD                 * Main Engine & Steering PLCs
  * Cargo Manifest & Port Email               * Ballast Water & Cargo Valves
                 |                                           ^
                 +------->  [ FIREWALL / IDMZ ]  ------------+
                           (Strict One-Way Diode
                            & Jump-Host Boundary)

  IT Priority: Confidentiality                OT Priority: Safety & 24/7 Uptime
  IT Threats : Phishing, Ransomware           OT Threats : Unpatched OS, USBs
================================================================================
```

---

## 3. ECDIS Chart-Update Kiosk & USB Sanitization Workflow (Chapters 13–20)

```text
+-----------------------+      +-----------------------+      +-----------------------+

|  1. SHORE / VSAT PC   |      | 2. QUARANTINE KIOSK   |      | 3. BRIDGE ECDIS UNIT  |
|-----------------------|      |-----------------------|      |-----------------------|
| - Download ENC / AVCS | ---> | - Air-Gapped Scanner  | ---> | - Hardware-Locked USB |
| - Verify S-63 Sig &   |      | - Dual-Engine AV Scan |      | - Import ENC Update   |
|   SHA-256 Checksum    |      | - Bridge-Only USB     |      | - Log in USB Register |
+-----------------------+      +-----------------------+      +-----------------------+
```

| Stage | Security Control | Purpose |
| :--- | :--- | :--- |
| **1. Download** | Verify S-63 digital certificate & SHA-256 hash | Prevents tampered or corrupted chart cells |
| **2. Quarantine** | Scan dedicated bridge USB on standalone offline kiosk | Blocks autorun worms and USB-borne malware |
| **3. ECDIS Import** | Use physically locked/supervised port; log serial number | Enforces accountability and clean chain of custody |
