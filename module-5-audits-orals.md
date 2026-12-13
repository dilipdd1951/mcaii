# Module 5: Audits, MMD Orals & SIRE 2.0 Prep
**Estimated Time:** 30 Minutes | **Track:** Vessel Cyber Readiness (VCR-101) – Audit & Oral Mastery | **Difficulty:** Foundational

---

## Unit 1: Learning Objectives
By the end of this module, you will be able to:
* Score vessel cyber risks by **Safety & Operational Impact** rather than hardware cost.
* Assemble the **5 mandatory documentary artifacts** required to pass IMO MSC.428(98) DOC/SMC audits without non-conformities.
* Distinguish **STCW Table A-VI/6-1** from **Table A-VI/6-2** and explain when **Port State Control (PSC)** can detain a vessel.
* Answer live **SIRE 2.0 / PSC crew interview questions**, explain **TMSA Element 13 Stages 1–4**, and execute the **Drydock Cyber Checklist**.

---

## Unit 2: Risk Scoring, IMO Audit Evidence & STCW VI/6

```text
  [ 1. Asset Inventory & Safety Risk Register ] ──► [ 2. SMS Procedures & Port Locks ]
                       ▲                                           │
                       │                                           ▼
  [ 4. SIRE 2.0 / PSC / DOC Audit & Lessons ] ◄── [ 3. Quarterly Crew Drills & Logs ]
```

* **Safety Risk Register:** Never score vessel risk by hardware replacement price. A $500 NMEA multiplexer or $2,000 PLC has low dollar cost, yet its failure can cause a grounding, collision, or loss of life.
* **5 Documentary Artifacts for IMO MSC.428(98) Audits:**
  1. Approved **SMS Cyber Risk Management Manual**
  2. **Vessel Cyber Asset Inventory & Risk Register**
  3. **AIS Pilot Plug Physical Seal Log**
  4. **USB / Removable Media Scan Log** (air-gapped hygiene station)
  5. **Vendor Remote Access Permits & Quarterly Crew Drill/Training Logs**
* **STCW Regulation VI/6 Competence:**
  * **Table A-VI/6-1:** Basic Security Awareness for **all crew/ratings** (phishing, USB hygiene, reporting).
  * **Table A-VI/6-2:** Designated Security Duties for **SSOs, Watch Officers, and Engineers** (risk assessment, access control, anomaly detection, incident playbooks).
* **Port State Control (PSC) Detention Grounds:** A PSC officer can detain a ship when clear grounds show the vessel is unseaworthy or unsafe to proceed to sea due to unmitigated cyber compromise of required SOLAS navigation/machinery equipment or systemic SMS failure under the ISM Code.

---

## Unit 3: TMSA Element 13 Maturity Stages & Drill Cadence

| Stage | TMSA Element 13 Maturity Level | Key Operational Characteristics |
| :--- | :--- | :--- |
| **Stage 1** | **Baseline / Awareness** | Basic paper policies; crew awareness briefings; antivirus and basic password rules in place, though reactive. |
| **Stage 2** | **Structured Implementation** | Active Cyber Asset Inventory & Risk Register on every ship; Pilot Plug seals & USB scan logs enforced; quarterly drills begin. |
| **Stage 3** | **Proactive Verification & Audits** | Internal cyber audits; vendor remote access strictly via IDMZ/permits; shore-to-ship drills tested; near-misses analyzed. |
| **Stage 4** | **Best Practice / Continuous Improvement** | Full IEC 62443 IT/OT segmentation; continuous passive OT monitoring; fleet-wide threat intel sharing updating SMS automatically. |

### Mandatory Cyber Drill & Training Schedule
* **Every Crew Change (Embarkation):** 15–30 minute cyber hygiene induction (USB rules, phone charging, phishing) before standing first watch.
* **Quarterly (Every 3 Months):** Shipboard practical/tabletop drills rotated across Q1 (GNSS Spoofing), Q2 (ECDIS USB Malware), Q3 (ECR HMI Anomaly), and Q4 (Phishing/Ransomware), logged in the Official/Deck Logbook.
* **Annually (Once a Year):** Company-wide shore-to-ship crisis exercise involving Master, Chief Engineer, CSO, DPA, and Shore SOC.

---

## Unit 4: Drydock Cyber "To-Do" Checklist
Drydock is the highest-risk period for a vessel because dozens of shipyard contractors board with laptops and USB drives:
1. **Before Drydock:** Run a pre-drydock threat hunt; record **SHA-256 baseline hashes** and offline backups of all PLC, governor, and ECDIS configurations; lock unused ports.
2. **During Drydock:** Require signed **Work Permits** for any contractor connecting a laptop/USB; scan all contractor USBs on an air-gapped station; keep crew watch/escort over contractors in the Bridge and ECR; ensure SIS/ESD loops are never bridged onto general automation switches.
3. **Before Sailing (Sea Trials):** Re-verify PLC/governor SHA-256 checksums against pre-drydock baselines; revoke all temporary vendor remote credentials; run functional manual/auto tests of steering, propulsion, and navigation.

---

## Unit 5: Live Inspector Interview Questions (SIRE 2.0 / PSC / MMD Orals)

<div class="callout">
<strong>For Ratings (Deck / Engine / Galley):</strong><br>
• <em>"Can you charge your personal mobile phone using the USB port on the ECDIS or ECR console?"</em> → <strong>No—never; only charge in cabins or messrooms.</strong><br>
• <em>"You find an unlabeled USB flash drive near the gangway or messroom. What do you do?"</em> → <strong>Never plug it into any computer; hand it straight to the OOW or Chief Engineer.</strong>
</div>

<div class="callout">
<strong>For Junior Watch Officers (2nd Mate / MEO Class IV):</strong><br>
• <em>"Your ECDIS GPS position jumps 2 miles inland with no GPS alarm. What do you do?"</em> → <strong>Suspect GNSS spoofing; switch immediately to Radar Parallel Indexing, visual bearings, and echo sounder, call the Master, and log it.</strong><br>
• <em>"The ECR screen shows jacket cooling water at 82°C, but the local thermometer reads 96°C. Which do you trust?"</em> → <strong>Trust the local mechanical gauge; inform the Chief Engineer and switch to local manual control.</strong>
</div>

---

## Unit 6: Knowledge Check (MMD Oral & Written Drill)

**Question 1: Why must a Vessel Cyber Risk Register score risk by Safety & Operational Impact rather than hardware replacement cost?**
* A) Because marine hardware is cheap to replace at sea
* B) Because a low-cost $500 NMEA multiplexer or $2,000 PLC can cause a grounding, collision, or loss of life if compromised

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Maritime cyber risk prioritizes safety of life, propulsion/steering availability, and environmental protection over financial hardware replacement cost.</p>
</details>

---

**Question 2: What three areas do OCIMF SIRE 2.0 inspectors evaluate during a vessel cyber readiness check?**
* A) Crew salaries, catering quality, and paint condition
* B) Hardware (locked ports/sealed Pilot Plugs), Process (SMS logs/permits), and Human Factors (random crew interviews)

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> SIRE 2.0 verifies physical controls, documented SMS procedures, and live crew behavior across all ranks.</p>
</details>

---

## Unit 7: Course Completion & Next Steps
* **Review Key Terms:** Keep the **[Common Man's IT/OT Dictionary](glossary.md)** handy for quick revision before your MMD oral exam.
* **Apply Your Skills:** Practice live NMEA, AIS, GNSS, and Modbus security checks in the **[MCAII Cyber Labs Catalog &rarr;](labs-catalog.md)**
