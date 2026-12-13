# Module 2: Bridge & Navigation System Security
**Estimated Time:** 35 Minutes | **Track:** Vessel Cyber Readiness (VCR-101) – Deck & Bridge Core | **Difficulty:** Foundational

---

## Unit 1: Learning Objectives
By the end of this module, you will be able to:
* Explain why GNSS signals are vulnerable at sea and distinguish **Jamming** from **Spoofing**.
* Apply cross-sensor navigation verification during suspected GPS spoofing without relying on AIS.
* Enforce weekly **ECDIS IHO S-63 USB chart hygiene**, **AIS Pilot Plug controls**, and the **4 Mandatory VDR Forensic Actions**.
* Identify security weaknesses in **GMDSS DSC and NAVTEX** broadcasts.

---

## Unit 2: GNSS Link Budget, Jamming vs. Spoofing
Satellite navigation signals travel ~20,200 km from orbit and reach a ship's antenna at roughly **-130 dBm** (weaker than background thermal noise). Because the signal is so faint, a cheap local transmitter can easily overwhelm it.

```text
REAL SATELLITES (-130 dBm) ──► [ Weak Signal ] ──┐
                                                 ▼
JAMMER (Loud Noise)        ──► [ Drowns Out ]  ──► [ GPS RECEIVER ] ──► NO FIX (Loud Bridge Alarms!)
SPOUFER (Fake Signal)      ──► [ Overpowers ]  ──► [ GPS RECEIVER ] ──► FAKE POSITION (ZERO Alarms!)
```

### Jamming vs. Spoofing: Exam Comparison

| Feature | GNSS Jamming | GNSS Spoofing |
| :--- | :--- | :--- |
| **How It Works** | Floods the L1 frequency (1575.42 MHz) with RF noise | Transmits counterfeit satellite signals with false time/position |
| **Bridge Symptoms** | Sudden loss of fix; triggers a **Bridge Alarm Cascade** across ECDIS, Radar/ARPA, AIS, VDR, and GMDSS | Receiver stays locked onto a false position—**often triggers ZERO alarms** |
| **Receiver Tools** | **DOP** (Dilution of Precision) spikes to infinity | **RAIM** (Receiver Autonomous Integrity Monitoring) compares 5+ satellites to flag bad pseudoranges |

<div class="callout">
<strong>Shipboard Reality (Officer's Note):</strong><br>
When GNSS spoofing strikes in a congested strait, your ECDIS may calmly show the vessel sailing 2 miles inland while no GPS alarm sounds. Never trust a single electronic screen—immediately verify position using <strong>Radar Parallel Indexing (PI), visual bearings, and the echo sounder</strong>, heading via <strong>Gyro + Magnetic Compass</strong>, and speed via <strong>Doppler/EM Log + Engine RPM</strong>.
</div>

---

## Unit 3: AIS Pilot Plug & ECDIS Chart Hygiene
* **AIS SOTDMA Vulnerability:** AIS broadcasts vessel MMSI, position, and course over VHF in plain text with **zero cryptographic authentication**. Anyone connected to the **Pilot Plug** (or transmitting via SDR) can inject phantom vessels onto your ECDIS.
  * *COLREGs Exam Rule:* If AIS targets appear on a collision course but X-Band and S-Band radars show open water, treat them as **AIS Phantom Vessels** (COLREGs Rules 5 & 7). Never alter course solely based on unverified AIS data.
* **ECDIS IHO S-63 / S-100 Security:** S-63 encrypts and authenticates chart cells, **but it does not stop malware on a USB stick from infecting the ECDIS Windows OS**.

```text
[ Weekly ENC USB ] ──► [ Air-Gapped Scan PC ] ──► [ Clean ] ──► [ ECDIS ] (Safe S-63 Load)
       │
       └──► [ Plugged Directly Without Scan ] ──► Malware infects ECDIS Windows OS!
```

---

## Unit 4: VDR Forensics & GMDSS Security
* **4 Mandatory VDR Actions After a Suspected Bridge Cyber Incident:**
  1. Press the **VDR Save / Incident button** immediately so volatile ring-buffer data is not overwritten.
  2. **Do NOT power-cycle or reboot** the VDR or bridge workstations.
  3. Physically seal and log all access to the VDR cabinet.
  4. Record **SHA-256 hashes** upon data extraction to preserve forensic chain of custody.
* **GMDSS & DSC Vulnerabilities:** Digital Selective Calling (DSC) and NAVTEX transmit unauthenticated plain-text frames. Always cross-verify unexpected distress/safety alerts via live VHF/MF voice watch and keep GMDSS terminals physically isolated from crew/admin networks.

---

## Unit 5: Knowledge Check (MMD Oral & Written Drill)

**Question 1: Three AIS targets appear ahead on a collision course with valid MMSIs, but both X-Band and S-Band radars show clear open water. What is your mandatory action?**
* A) Alter course to starboard immediately based on AIS CPA/TCPA
* B) Treat them as AIS Phantom Vessels, rely on Radar/ARPA and visual lookout per COLREGs Rules 5 & 7, and log the anomaly
* C) Reboot the ECDIS and AIS transponder

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> AIS lacks cryptographic authentication and is easily spoofed. Under COLREGs Rules 5 and 7, always prioritize physical radar and visual lookout over unverified AIS broadcasts.</p>
</details>

---

**Question 2: Does IHO S-63 chart encryption protect an ECDIS workstation from USB-borne malware?**
* A) Yes, S-63 blocks all viruses on USB drives
* B) No—S-63 only authenticates chart files; malware on the USB can still infect the underlying Windows OS unless scanned first on an air-gapped hygiene station

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Always scan weekly ENC update USBs on a dedicated air-gapped cyber hygiene PC and use ship-controlled, dedicated USB drives.</p>
</details>

---

**Question 3: Immediately after a suspected cyber incident on the bridge, what must you NEVER do to the Voyage Data Recorder (VDR)?**
* A) Press the VDR Incident/Save button
* B) Power-cycle or reboot the VDR
* C) Log the incident time in the Deck Logbook

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Rebooting or power-cycling destroys volatile forensic evidence in memory and risks corrupting active recording segments.</p>
</details>

---

## Unit 6: Module 2 Quick Recap
* **GNSS jamming causes loud alarms; spoofing is silent**—always cross-check position with Radar Parallel Indexing, visual bearings, and echo sounder.
* **Never alter course solely on AIS:** Verify every target on physical radar and visually per COLREGs Rules 5 & 7.
* **Preserve VDR evidence:** Press Save immediately and never reboot bridge equipment during a suspected cyber event.
* **Next Step:** Proceed to **[Module 3: Engine Room & Propulsion OT Defense &rarr;](module-3-engine-ot.md)**

