# Module 1: Shipboard IT/OT & Regulatory Mandates
**Estimated Time:** 35 Minutes | **Track:** Vessel Cyber Readiness (VCR-101) – MMD & Global Track | **Difficulty:** Foundational

---

## Unit 1: Learning Objectives
By the end of this module, you will be able to:
* Distinguish between **Information Technology (IT)** and **Operational Technology (OT)** aboard a modern vessel.
* Identify the physical and digital bridges where shore-based networks meet shipboard navigation and engine equipment.
* Understand why traditional "air-gapped" vessel assumptions no longer protect modern ships.
* Explain how **IMO Resolution MSC.428(98)**, **IACS UR E26/E27**, and **DG Shipping / MMD** rules apply to daily watchkeeping.

---

## Unit 2: Shipboard IT vs. OT Explained Simply
Modern merchant vessels operate two distinct digital environments that increasingly overlap:

| Feature | Information Technology (IT) | Operational Technology (OT) |
| :--- | :--- | :--- |
| **Primary Purpose** | Data, communication, and administration | Physical control, navigation, and machinery |
| **Shipboard Examples** | Captain's email PC, crew Wi-Fi, cargo manifest software, planned maintenance logs | ECDIS, X/S-Band Radar, GPS/GNSS, AIS, GMDSS consoles, Main Engine Automation |
| **Top Priority** | **Confidentiality** (protecting crew/company data) | **Availability & Safety** (keeping the ship steering and engines running) |
| **Typical Lifespan** | 3–5 years (regular Windows/software updates) | 15–25 years (often runs older embedded OS versions) |

<div class="callout">
<strong>Shipboard Reality (Officer's Note):</strong><br>
Many officers assume that because the ECDIS or Engine Control Room (ECR) console is not connected to the crew Wi-Fi, it is completely "air-gapped" and safe. In reality, every time a navigating officer plugs a USB drive into the bridge PC to download weekly ENC chart updates and transfers that USB to the ECDIS, a temporary bridge is created between IT and OT.
</div>

---

## Unit 3: How Ships Connect to Shore
Modern vessels rely on continuous satellite and radio links that expose onboard networks to external traffic:
* **VSAT & LEO Satellites (Starlink Maritime / OneWeb):** High-speed broadband used for both crew welfare and remote engine telemetry. If network segmentation (VLANs) is poorly configured, malware on a crew device can scan bridge or cargo subnets.
* **GMDSS & Inmarsat Terminals:** Core safety and distress communications (Navtex, SafetyNET, Inmarsat-C). Older terminals often rely on serial-to-Ethernet converters with default factory passwords.
* **Third-Party Vendor Maintenance:** Service engineers boarding in port frequently connect laptops directly to radar, VDR, or cargo computers for diagnostics.

---

## Unit 4: Core Maritime Cyber Regulations
Every officer should be ready to explain these four public regulatory pillars during **MMD oral exams** and **Port State Control (PSC)** inspections:
* **IMO Resolution MSC.428(98):** Requires shipping companies to address cyber risks within their **ISM Code Safety Management System (SMS)** during annual Document of Compliance (DOC) and Safety Management Certificate (SMC) audits.
* **IACS UR E26 & E27 (Mandatory from July 2024):** Establishes mandatory cyber resilience requirements for newbuild vessels—**UR E26** covers whole-ship network integration and segmentation, while **UR E27** governs third-party onboard equipment and vendor systems.
* **BIMCO Guidelines on Cyber Security Onboard Ships:** The global industry benchmark for shipboard risk assessment, USB control, network segregation, and incident recovery.
* **DG Shipping & MMD Expectations:** Indian Flag and MMD examiners evaluate whether candidates know where their vessel's **Cyber Incident Response Plan (CIRP)** is kept, how to isolate compromised bridge/engine consoles, and how to revert safely to manual watchkeeping.

---

## Unit 5: Knowledge Check (Self-Assessment)
Test your understanding before moving to Module 2. Click on **Show Answer** to verify your choice.

**Question 1: On a merchant vessel, what is the highest security priority for Operational Technology (OT) systems such as ECDIS and steering gear controls?**
* A) Data encryption and password complexity
* B) System availability, safety, and continuous operation
* C) Blocking crew social media access

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Unlike office IT systems where data confidentiality comes first, shipboard OT systems control physical machinery and safe navigation—availability and safety are always the #1 priority.</p>
</details>

---

**Question 2: Which everyday shipboard routine most commonly bridges the gap between an "air-gapped" ECDIS and the internet?**
* A) Adjusting radar gain and sea clutter controls
* B) Transferring weekly Electronic Navigational Chart (ENC) updates via USB flash drive
* C) Transmitting a routine DSC distress test

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Removable media (USB drives) used for chart updates or port documents is one of the primary ways malware enters isolated bridge equipment.</p>
</details>

---

## Unit 6: Module 1 Quick Recap
* **IT manages information** (emails, crew internet, cargo paperwork); **OT controls physical ship operations** (navigation, propulsion, ballast).
* **Air-gaps are a myth:** USB drives, vendor laptops, and satellite telemetry links connect shipboard OT to the outside world.
* **Regulatory anchor:** Cyber risk management is mandatory under **IMO Resolution MSC.428(98)** inside your vessel's ISM Safety Management System.
* **Next Step:** Proceed to **[Module 2: Bridge & Navigation System Security &rarr;](module-2-navigation.md)**

