# Module 4: Satellite Comms, VLANs & Incident Response
**Estimated Time:** 45 Minutes | **Track:** Vessel Cyber Readiness (VCR-101) – CSO & Ship-Shore Core | **Difficulty:** Foundational

---

## Unit 1: Learning Objectives
By the end of this module, you will be able to:
* Configure **VLAN segregation** on multi-bearer maritime WAN racks (VSAT, Starlink LEO, 4G/LTE).
* Eliminate **Business Email Compromise (BEC)** persistence traps (Inbox forwarding rules & rogue OAuth apps).
* Enforce the **IDMZ Bastion pattern** for third-party vendor remote maintenance and identify where **EDR** must never be installed.
* Execute the **Safe-State Principle**, **3-2-1 Backup Recovery**, **Cascade Triage**, and **Out-of-Band DPA Reporting** during a live cyber incident.

---

## Unit 2: Maritime WAN Segregation, BEC & IDMZ Bastion

### 1. Multi-Bearer Maritime WAN & VLAN Segregation
In the Shipboard Communications Rack (VSAT / Starlink / LTE), two controls are mandatory:
1. **Strict VLAN Segregation & Firewall ACLs** separating Crew Wi-Fi, Business IT, and OT networks.
2. **Changing all default modem/router admin passwords** and disabling external WAN web-management access.

```text
[ VSAT / Starlink LEO / 4G LTE ]
               │
        [ MARINE ROUTER ] (Default passwords changed + Web UI locked!)
               │
       [ MARINE FIREWALL ]
       ├── VLAN 10 (Crew Wi-Fi) ──► Internet ONLY (Zero access to Ship LAN)
       ├── VLAN 20 (Business IT) ─► Captain/CE PCs, Ship Email, PMS
       └── VLAN 30 (OT Conduit) ──► Strict One-Way / Filtered Bridge & ECR
```

### 2. Business Email Compromise (BEC) Persistence Traps
If a Master's or Port Agent's email is compromised during bunker or port disbursement payments, **simply resetting the password is not enough**. You must also remove two hidden persistence mechanisms:
1. **Malicious Inbox / Auto-Forwarding Rules** silently copying invoices to an external address.
2. **Unauthorized OAuth Third-Party App Grants** (a "valet key" that keeps reading emails even after a password change).

### 3. Third-Party Vendor Remote Access: IDMZ Bastion
Never allow an engine or radar manufacturer to connect from shore directly into onboard controllers. Route them through an **Industrial DMZ (IDMZ) Jump Host** sandwiched between two firewalls, unlocked only via a signed Master/Chief Engineer Work Permit:

```text
[ Shore OEM Technician ] ──(VPN + MFA)──► [ OUTER FIREWALL ]
                                                  │
                                    [ IDMZ JUMP HOST (Bastion) ]
                                    (Master/CE unlocks ONLY via Work Permit;
                                     Screen recorded; Zero direct routing)
                                                  │
                                          [ INNER FIREWALL ]
                                                  │
                                    [ Bridge ECDIS / Engine PLC ]
```

---

## Unit 3: EDR Rules, Identity & Fleet SaaS Staging

| Deploy EDR (With Offline Rules) | NEVER Deploy EDR (Type-Approved / Real-Time) |
| :--- | :--- |
| • Shipboard IT File Servers | • ECDIS & X/S-Band Radar/ARPA |
| • Captain / Chief Engineer Admin PCs | • VDR & GMDSS Terminals |
| • PMS Workstations & Air-Gapped USB Scan PC | • Main Engine / Cargo PLCs & Governors |

* **Eliminating Shared Bridge/ECR Accounts:** Enforce individual named user accounts on IT/PMS systems, revoke accounts on the exact day of crew sign-off, and keep sealed physical **"Break-Glass"** emergency credentials in the Master's/Chief Engineer's safe.
* **Fleet Cloud SaaS Staging:** Route shore-pushed ECDIS routes or engine setpoints into a **staging folder** requiring human-in-the-loop Master/Chief Engineer manual appraisal before execution.

---

## Unit 4: SDR Jamming Detection & Live Incident Response

### SDR L1-Band Spectrogram (1575.42 MHz)
A small USB **Software-Defined Radio (SDR)** plugged into a bridge laptop visually proves external RF interference versus hardware failure:

```text
Normal Sky Noise:   | .  .   .    .  .   .  . |  (Quiet, uniform low floor)
GNSS Jammer Active: | ███████████████████████ |  (Bright solid vertical bar flooding L1!)
```

### The Safe-State Principle & 3-2-1 Ransomware Recovery
> **The Safe-State Principle:** *"Always stabilize the physical safety of navigation, propulsion, steering, and cargo containment manually before attempting any IT/OT technical troubleshooting or rebooting."*

```text
[ CYBER INCIDENT DETECTED ]
         │
         ▼
  1. SAFE-STATE FIRST: Hand Steering / Radar PI / Local Engine Maneuvering Stand
         │
         ▼
  2. CONTAINMENT: Unplug Infected Ethernet Cable + Press VDR Save (Do NOT Reboot!)
         │
         ▼
  3. CLEAN RESTORE: Close Entry Vector ──► Wipe Host ──► Restore from [ Air-Gapped Safe Backup ]
```

* **Shipboard 3-2-1 Backup Rule:** Maintain **3** copies of critical data, on **2** different media types, with at least **1** copy stored physically offline/air-gapped in the Master's/Chief Engineer's safe. **Never restore into a live network** until the entry vector is closed and the host is wiped clean.
* **Cascade Triage:** **1. Stop** (manual fallback) → **2. Stabilize** (isolate switch segments) → **3. Investigate** (check 24V DC power faults vs. cyber attack).
* **Out-of-Band Reporting:** Never send your First Notification to the DPA over a potentially compromised ship email server—use **satellite voice (Inmarsat/Iridium)** or a clean mobile phone.

---

## Unit 5: Knowledge Check (MMD Oral & Written Drill)

**Question 1: After a ship email account suffers Business Email Compromise (BEC), what two hidden persistence mechanisms must be removed besides changing the password?**
* A) Browser bookmarks and desktop wallpaper
* B) Malicious Inbox auto-forwarding rules and unauthorized OAuth third-party app grants
* C) ECDIS chart permits and AIS MMSI settings

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Attackers routinely leave hidden forwarding rules and OAuth app permissions so they can keep reading emails even after you reset the password.</p>
</details>

---

**Question 2: Which onboard equipment must NEVER have third-party Endpoint Detection & Response (EDR) agents installed?**
* A) Captain's administrative desktop PC
* B) Type-approved ECDIS, Radar, VDR, GMDSS, and real-time PLCs
* C) Shore office accounting laptops

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Installing EDR on type-approved bridge/engine systems invalidates type approval and risks freezing critical displays during navigation.</p>
</details>

---

**Question 3: Why must you never use the ship's primary email server to send your First Notification to the DPA during a live cyberattack?**
* A) Emails take too long to travel over VSAT
* B) If the ship's email server is compromised, attackers can read your containment plan in real time—always use an out-of-band voice/satellite phone channel

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Out-of-band communication ensures your crisis reporting to the DPA and Flag State remains confidential and unmonitored by the attacker.</p>
</details>

---

## Unit 6: Module 4 Quick Recap
* **Segment WAN traffic with strict VLANs** and lock down default modem/router credentials.
* **Never install EDR on type-approved bridge or engine equipment**—use an IDMZ Bastion Jump Host with a signed Work Permit for vendor remote support.
* **Safe-State First:** Stabilize navigation and propulsion manually before touching IT cables, and send initial DPA notifications out-of-band.
* **Next Step:** Proceed to **[Module 5: Audits, MMD Orals & SIRE 2.0 Prep &rarr;](module-5-audits-orals.md)**

