================================================================
CHAPTER 21: MULTI-BEARER MARITIME WAN & VLAN SEGREGATION
================================================================
[ VSAT / Starlink LEO / 4G LTE ]
               │
        [ MARINE ROUTER ] (Default passwords changed + Web UI locked!)
               │
       [ MARINE FIREWALL ]
       ├── VLAN 10 (Crew Wi-Fi) ──► Internet ONLY (Zero access to Ship LAN)
       ├── VLAN 20 (Business IT) ─► Captain/CE PCs, Ship Email, PMS
       └── VLAN 30 (OT Conduit) ──► Strict One-Way / Filtered Bridge & ECR

================================================================
CHAPTER 22: BUSINESS EMAIL COMPROMISE (BEC) & PERSISTENCE TRAPS
================================================================
[ Phishing Email to Master/Agent ] ──► [ Stolen Password ]
                                              │
          ┌───────────────────────────────────┴───────────────────────────┐
          ▼                                                               ▼
[ Trap 1: Hidden Auto-Forward Rule ]                  [ Trap 2: Malicious OAuth App ]
  (Copies all bunker/port invoices                      (Keeps reading mail even AFTER
   to attacker's external inbox)                         you reset your password!)

================================================================
CHAPTER 23: THIRD-PARTY VENDOR REMOTE ACCESS (IDMZ BASTION)
================================================================
[ Shore OEM Technician ] ──(VPN + MFA)──► [ OUTER FIREWALL ]
                                                  │
                                    [ IDMZ JUMP HOST (Bastion) ]
                                    (Master/CE unlocks ONLY via Work Permit;
                                     Screen recorded; Zero direct routing)
                                                  │
                                          [ INNER FIREWALL ]
                                                  │
                                    [ Bridge ECDIS / Engine PLC ]

================================================================
CHAPTER 26: CLOUD FLEET SAAS (FLEET-WIDE RISK MULTIPLIER)
================================================================
[ Shore Cloud Portal (Compromised) ] ══(Pushes Bad Route/Setpoint to 50 Ships)══►
       │
       ├──► [ Ship Without Staging ] ──► Overwrites ECDIS/Governor Directly (DANGER!)
       └──► [ Safe Ship Protocol ]   ──► Lands in Staging Folder ──► Master/CE Manual Check

================================================================
CHAPTER 28: VESSEL VS. SHORE SOC ALERT WORKFLOW
================================================================
[ Bridge / ECR Anomaly ] ──(Telemetry)──► [ Shore SOC Analyst ]
                                              │ (Correlates logs & threat intel)
                                              ▼
[ Vessel Watch Officer ] ◄──(Alert)─── [ Confirms Real Threat ]
  1. Checks physical gauges/radar
  2. Switches to Safe-State manual control
  3. Unplugs affected network cable

================================================================
CHAPTER 31: RF / SDR L1-BAND SPECTROGRAM (1575.42 MHz)
================================================================
Normal Sky Noise:   | .  .   .    .  .   .  . |  (Quiet, uniform low floor)
GNSS Jammer Active: | ███████████████████████ |  (Bright solid vertical bar flooding L1!)

================================================================
CHAPTER 34: MULTI-SYSTEM CASCADE FAILURE TRIAGE
================================================================
[ Simultaneous Alarms: ECDIS + Radar + AIS + VDR ]
       │
       ▼
  STEP 1: STOP     ──► Hand Steering + Radar Parallel Index + Local Engine Control
       │
       ▼
  STEP 2: STABILIZE ─► Disconnect infected Ethernet switch link (Stop broadcast storm)
       │
       ▼
  STEP 3: INVESTIGATE ► Check 24V DC Power Supply first vs. Cyber Spoofing/Malware

================================================================
CHAPTER 35: OUT-OF-BAND CRISIS REPORTING CHAIN
================================================================
[ Ship Primary Email Server = COMPROMISED (Do NOT use! Attacker is reading!) ]
       │
       ▼ (Switch to Out-of-Band Channel: Inmarsat/Iridium Voice or Clean Mobile)
[ Master ] ──► [ Company DPA / CSO ] ──► [ Flag State / MMD / Class / P&I Club ]

================================================================
CHAPTERS 36–40: CONTINUOUS ISM / SIRE 2.0 / TMSA COMPLIANCE LOOP
================================================================
  [ 1. Asset Inventory & Safety Risk Register ] ──► [ 2. SMS Procedures & Port Locks ]
                       ▲                                           │
                       │                                           ▼
  [ 4. SIRE 2.0 / PSC / DOC Audit & Lessons ] ◄── [ 3. Quarterly Crew Drills & Logs ]
