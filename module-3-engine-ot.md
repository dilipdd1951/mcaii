# Module 3: Engine Room & Propulsion OT Defense
**Estimated Time:** 35 Minutes | **Track:** Vessel Cyber Readiness (VCR-101) – Engine & OT Core | **Difficulty:** Foundational

---

## Unit 1: Learning Objectives
By the end of this module, you will be able to:
* Divide engine-room systems into **IEC 62443 Zones and Conduits** per IACS UR E26/E27.
* Detect **Modbus TCP register spoofing** using **Physical Multi-Source Validation**.
* Verify PLC/Governor firmware integrity after third-party port service using **SHA-256 hashes**.
* Explain why **active IT vulnerability scanning** is forbidden at sea and why **SIS / Emergency Shutdown (ESD)** must remain independent from BPCS.

---

## Unit 2: IEC 62443 Zones & Conduits
Under **IACS UR E26** (whole-vessel cyber resilience) and **IEC 62443**, shipboard networks cannot be flat:
* **Zone:** A group of shipboard assets sharing identical safety and security requirements (e.g., Propulsion & Steering OT Zone, Cargo Control Zone, Crew Wi-Fi Zone).
* **Conduit:** The strictly controlled, firewalled communication pathway regulating traffic between two Zones.

---

## Unit 3: Modbus Spoofing & Physical Multi-Source Validation
Industrial protocols like **Modbus TCP (Port 502)**, **DNP3**, and **PROFINET** were built for speed and reliability—not security. Modbus executes commands without passwords or encryption.

### Critical Modbus TCP Function Codes (Exam Shortcut)
* **Read-Only Codes (Normal Polling):** `01` (Read Coils), `03` (Read Holding Registers), `04` (Read Input Registers)
* **Write / Modification Codes (High Risk!):** `05` (Write Single Coil), `06` (Write Single Register), `15` (Write Multiple Coils), `16` (Write Multiple Registers)

```text
[ Physical Temp Probe (96°C) ] ──► [ Engine PLC ] ──► [ Modbus TCP ] ──► [ ECR HMI Screen ]
                                                            ▲
                                      [ Attacker Spoofs Register: Shows "82°C" ]
                                                            │
   * Engineer Defense: Walk round & read ──► [ Local Mechanical Thermometer (96°C) ] !
```

<div class="callout">
<strong>Shipboard Reality (Officer's Note):</strong><br>
If the Engine Control Room (ECR) HMI displays Main Engine jacket cooling water at a normal 82°C while the local engine-side mechanical thermometer reads 96°C, <strong>always trust the local physical gauge</strong>. Inform the Chief Engineer and Bridge immediately, reduce load if required, and switch to local manual control.
</div>

### Post-Service PLC & Governor Verification
After any shore technician services a Main Engine Governor or PLC in port:
1. Compare post-service configuration **SHA-256 checksums/hashes** against the approved sea-trial baseline.
2. Confirm the PLC physical key-switch is returned from `PROGRAM` back to **`RUN`**.
3. Run functional load/overspeed checks before departure.

---

## Unit 4: Passive Monitoring vs. Active Scanning & ESD Independence
* **Why Active Scanning Crashes Marine PLCs:** Legacy marine PLCs and serial-to-Ethernet converters have fragile network buffers. Running an active IT scanner (such as Nmap or Nessus) on a live ECR network can freeze controllers and cause a propulsion trip or electrical blackout. Always use a **passive SPAN / Mirror port** on the switch to inspect traffic silently.
* **Mandatory BPCS vs. SIS / ESD Independence:**

```text
[ Normal IAS / Automation Switch (BPCS) ] ◄──X── NO CONNECTION ALLOWED! ──X──► [ Emergency Shutdown (SIS/ESD) ]
  (Normal Speed/Temp Control)                                                    (Hardwired Overspeed / Flame Trip)
```

* **Vessel Cyber Containment Sequence:** Unlike shore IT where you immediately power off servers, at sea you **never shut down propulsion, steering, or power first**. Place machinery in **Safe-State local manual control**, then disconnect only the IT-to-OT bridge cable.

---

## Unit 5: Knowledge Check (MMD Oral & Written Drill)

**Question 1: The ECR HMI shows Main Engine jacket cooling water at 82°C, while the local mechanical thermometer on the engine reads 96°C. What is your immediate action?**
* A) Trust the ECR computer screen because it is digital
* B) Trust the local mechanical gauge, inform the Chief Engineer and Bridge, and switch to local manual control
* C) Run an active Nmap port scan on the ECR switch

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Physical Multi-Source Validation is mandatory in OT security—always trust local mechanical gauges over potentially spoofed HMI displays.</p>
</details>

---

**Question 2: Why is running an active vulnerability scanner (e.g., Nmap/Nessus) on a live Engine Control Room network forbidden at sea?**
* A) It uses too much VSAT satellite bandwidth
* B) Legacy marine PLCs have fragile network stacks that can crash or freeze, causing a propulsion trip or blackout
* C) It deletes the ECDIS chart permits

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Always use a passive SPAN/Mirror port to monitor OT network traffic without injecting active probe packets.</p>
</details>

---

**Question 3: Can a Safety-Instrumented System (SIS / Emergency Shutdown — ESD) share an Ethernet switch with the general Integrated Automation System (BPCS)?**
* A) Yes, if protected by a Windows firewall
* B) Never—SIS/ESD loops must remain physically and logically independent so a network fault or cyberattack cannot disable emergency shutdowns

<details>
<summary><strong>Show Answer</strong></summary>
<p><strong>Correct Answer: B.</strong> Under IACS UR E26/E27 and IEC 62443, safety shutdown loops (overspeed, boiler flame safeguard, cargo high-high ESD) must stay completely independent from normal automation.</p>
</details>

---

## Unit 6: Module 3 Quick Recap
* **Segment with IEC 62443 Zones & Conduits:** Keep propulsion, cargo, business IT, and crew Wi-Fi strictly isolated.
* **Physical Multi-Source Validation:** Always verify suspicious ECR HMI readings against local mechanical gauges.
* **Passive monitoring only:** Never run active vulnerability scans on live marine PLCs, and keep SIS/ESD loops completely separate from BPCS networks.
* **Next Step:** Proceed to **[Module 4: Satellite Comms, VLANs & Incident Response &rarr;](module-4-connectivity-ir.md)**

