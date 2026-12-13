\# MCAII Visual Architecture \& Protocol Diagrams: Satellite Comms, Incident Response \& Audits

\*\*Vessel Cyber Readiness (VCR-101) — Shipboard Reference Schematics\*\*



\---



\## MCAII-DIAG-01: Multi-Bearer Maritime WAN \& VLAN Segregation

```text

\[ VSAT / Starlink LEO / 4G LTE ]

&#x20;              │

&#x20;       \[ MARINE ROUTER ] (Default passwords changed + Web UI locked!)

&#x20;              │

&#x20;      \[ MARINE FIREWALL ]

&#x20;      ├── VLAN 10 (Crew Wi-Fi) ──► Internet ONLY (Zero access to Ship LAN)

&#x20;      ├── VLAN 20 (Business IT) ─► Captain/CE PCs, Ship Email, PMS

&#x20;      └── VLAN 30 (OT Conduit) ──► Strict One-Way / Filtered Bridge \& ECR

```



\---



\## MCAII-DIAG-02: Business Email Compromise (BEC) \& Persistence Traps

```text

\[ Phishing Email to Master/Agent ] ──► \[ Stolen Password ]

&#x20;                                             │

&#x20;         ┌───────────────────────────────────┴───────────────────────────┐

&#x20;         ▼                                                               ▼

\[ Trap 1: Hidden Auto-Forward Rule ]                  \[ Trap 2: Malicious OAuth App ]

&#x20; (Copies all bunker/port invoices                      (Keeps reading mail even AFTER

&#x20;  to attacker's external inbox)                         you reset your password!)

```



\---



\## MCAII-DIAG-03: Third-Party Vendor Remote Access (IDMZ Bastion)

```text

\[ Shore OEM Technician ] ──(VPN + MFA)──► \[ OUTER FIREWALL ]

&#x20;                                                 │

&#x20;                                   \[ IDMZ JUMP HOST (Bastion) ]

&#x20;                                   (Master/CE unlocks ONLY via Work Permit;

&#x20;                                    Screen recorded; Zero direct routing)

&#x20;                                                 │

&#x20;                                         \[ INNER FIREWALL ]

&#x20;                                                 │

&#x20;                                   \[ Bridge ECDIS / Engine PLC ]

```



\---



\## MCAII-DIAG-04: Cloud Fleet SaaS (Fleet-Wide Risk Multiplier)

```text

\[ Shore Cloud Portal (Compromised) ] ══(Pushes Bad Route/Setpoint to 50 Ships)══►

&#x20;      │

&#x20;      ├──► \[ Ship Without Staging ] ──► Overwrites ECDIS/Governor Directly (DANGER!)

&#x20;      └──► \[ Safe Ship Protocol ]   ──► Lands in Staging Folder ──► Master/CE Manual Check

```



\---



\## MCAII-DIAG-05: Vessel vs. Shore SOC Alert Workflow

```text

\[ Bridge / ECR Anomaly ] ──(Telemetry)──► \[ Shore SOC Analyst ]

&#x20;                                             │ (Correlates logs \& threat intel)

&#x20;                                             ▼

\[ Vessel Watch Officer ] ◄──(Alert)─── \[ Confirms Real Threat ]

&#x20; 1. Checks physical gauges/radar

&#x20; 2. Switches to Safe-State manual control

&#x20; 3. Unplugs affected network cable

```



\---



\## MCAII-DIAG-06: RF / SDR L1-Band Spectrogram (1575.42 MHz)

```text

Normal Sky Noise:   | .  .   .    .  .   .  . |  (Quiet, uniform low floor)

GNSS Jammer Active: | ███████████████████████ |  (Bright solid vertical bar flooding L1!)

```



\---



\## MCAII-DIAG-07: Multi-System Cascade Failure Triage

```text

\[ Simultaneous Alarms: ECDIS + Radar + AIS + VDR ]

&#x20;      │

&#x20;      ▼

&#x20; STEP 1: STOP     ──► Hand Steering + Radar Parallel Index + Local Engine Control

&#x20;      │

&#x20;      ▼

&#x20; STEP 2: STABILIZE ─► Disconnect infected Ethernet switch link (Stop broadcast storm)

&#x20;      │

&#x20;      ▼

&#x20; STEP 3: INVESTIGATE ► Check 24V DC Power Supply first vs. Cyber Spoofing/Malware

```



\---



\## MCAII-DIAG-08: Out-of-Band Crisis Reporting Chain

```text

\[ Ship Primary Email Server = COMPROMISED (Do NOT use! Attacker is reading!) ]

&#x20;      │

&#x20;      ▼ (Switch to Out-of-Band Channel: Inmarsat/Iridium Voice or Clean Mobile)

\[ Master ] ──► \[ Company DPA / CSO ] ──► \[ Flag State / MMD / Class / P\&I Club ]

```



\---



\## MCAII-DIAG-09: Continuous ISM / SIRE 2.0 / TMSA Compliance Loop

```text

&#x20; \[ 1. Asset Inventory \& Safety Risk Register ] ──► \[ 2. SMS Procedures \& Port Locks ]

&#x20;                      ▲                                           │

&#x20;                      │                                           ▼

&#x20; \[ 4. SIRE 2.0 / PSC / DOC Audit \& Lessons ] ◄── \[ 3. Quarterly Crew Drills \& Logs ]

```



