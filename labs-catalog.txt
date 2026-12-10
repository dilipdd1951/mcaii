# MCAII Open Maritime Cyber Labs (40 Indianized Scenarios)
**100% Free & Open-Source | Powered by Python 3, Wireshark & Standard Linux/Windows Tools**

Every lab below simulates a real shipboard cyber-physical incident aboard Indian-flagged vessels operating in Indian coastal and international waters (MMSI MID `419`). Instead of expensive commercial simulators, all exercises run locally using **free Python (`.py`) scripts** and open-source tools.

---

## Standard 5-Step MCAII Open Lab Workflow
1. **Inspect Topology:** Map the shipboard Purdue Zone & Conduit affected (Bridge IBS, ECR PLC, or VSAT Rack).
2. **Capture & Inspect Evidence:** Run the provided `.py` simulator or open a `.pcap` capture in **Wireshark** / `sha256sum`.
3. **Correlate Anomaly:** Identify whether the indicator is a *baseline mismatch, unauthorized path, spoofing injection, or service degradation*.
4. **Apply Safe-State & Technical Control:** Stabilize the vessel manually first, then apply the open-source/firewall fix.
5. **DPA & MMD Briefing:** Document the root cause and lessons learned for the Master, DPA, and MMD/SIRE 2.0 audit log.

---

## Part I: Foundations & Architecture Labs (Chapters 1–5)
* **MCAII-LAB-01:** *Vessel Purdue Segmentation Audit* — Aboard **M.V. Bharat Prabha** (Mumbai), audit flat bridge/IT subnets using Python `socket` & `ipaddress` checks.
* **MCAII-LAB-02:** *IMO MSC.428(98) & IACS UR E26/E27 Gap Check* — Review newbuild shipyard compliance specs at **Cochin Shipyard**.
* **MCAII-LAB-03:** *NMEA 0183 Plaintext Bus Sniffing* — Capture unencrypted serial/UDP GPS sentences (`$GPGGA`, `$GPRMC`) using Python.
* **MCAII-LAB-04:** *AIS Pilot Plug Exposure Test* — Detect unauthorized NMEA sentence injection via the bridge Pilot Plug at **Kandla Anchorage**.
* **MCAII-LAB-05:** *Maritime Phishing & USB Hygiene Drill* — Inspect a spoofed port-agent attachment targeting **M.T. Sagar Shakti** off **Paradip**.

## Part II: Bridge & Navigation Labs (Chapters 6–12)
* **MCAII-LAB-06:** *GNSS Link Budget & DOP/RAIM Analysis* — Calculate signal attenuation (`-130 dBm`) and HDOP spikes in Python.
* **MCAII-LAB-07:** *GNSS Jamming & Bridge Alarm Cascade* — Simulate L1 carrier jamming in the **Gulf of Kutch** and execute Dead Reckoning fallback.
* **MCAII-LAB-08 (Python Lab Ready):** *GNSS Spoofing Detection (`lab08_gnss_spoofer.py`)* — Detect a silent 2-mile inland position jump off **Mumbai Harbour** by cross-checking NMEA sentences against Radar PI and Echo Sounder depth.
* **MCAII-LAB-09 (Python Lab Ready):** *AIS Phantom Vessel Injection (`lab09_ais_phantom.py`)* — Decode spoofed `!AIVDM` MMSI `419xxxxxx` collision targets in the **Malacca/Andaman approach** and verify against X/S-Band Radar.
* **MCAII-LAB-10:** *ECDIS IHO S-63 & Weekly USB Quarantine* — Verify chart permit signatures and scan weekly ENC USB drives using Python `hashlib` (`SHA-256`).
* **MCAII-LAB-11:** *VDR Forensic Chain-of-Custody Imaging* — Create a write-blocked forensic image and generate `SHA-256` hashes without rebooting the VDR.
* **MCAII-LAB-12:** *GMDSS DSC & NAVTEX Spoof Verification* — Detect unauthenticated VHF Ch. 70 DSC distress spoofing near **Chennai Port**.

## Part III: Engine Room OT & Control Labs (Chapters 13–20)
* **MCAII-LAB-13:** *Engine Control Room (ECR) Asset Discovery* — Passively map Main Engine Governor, Purifier, and Ballast PLCs via switch SPAN capture.
* **MCAII-LAB-14:** *IEC 62443 Zone & Conduit Firewall Rules* — Configure `iptables` / `ufw` rules isolating Propulsion OT from Crew Wi-Fi.
* **MCAII-LAB-15 (Python Lab Ready):** *Modbus TCP Register Spoofing (`lab15_modbus_spoof.py`)* — Detect an attacker writing fake Jacket Cooling Water temperatures (`82°C` vs. physical `96°C`) aboard **M.V. Konkan Star**.
* **MCAII-LAB-16:** *Governor Logic Hash Verification Post-Service* — Compare pre- and post-service PLC configuration `SHA-256` checksums at **Visakhapatnam**.
* **MCAII-LAB-17:** *DNP3 / Modbus Unauthorized Write Detection* — Filter Wireshark captures for unauthorized Function Codes `05, 06, 15, 16`.
* **MCAII-LAB-18:** *Why Active Scanning Breaks Marine PLCs* — Compare safe passive `tcpdump` SPAN capture against risky active port probes.
* **MCAII-LAB-19:** *BPCS vs. SIS / ESD Loop Isolation Audit* — Verify hardwired independence of Main Engine Overspeed and Boiler Flame Trips.
* **MCAII-LAB-20:** *Dual-Homed Admin PC Ransomware Containment* — Isolate a compromised PMS workstation aboard **M.T. Jawaharlal Nehru** without tripping propulsion.

## Parts IV–VI: Connectivity, Incident Response & Audits (Chapters 21–40)
* **MCAII-LAB-21 to 27 (Ship-Shore & Identity):** VSAT/Starlink VLAN segmentation (`VLAN 10/20/30`), BEC auto-forwarding & OAuth token revocation, IDMZ Jump Host setup, ECDIS EDR exclusions, sign-off account revocation, and SaaS route staging.
* **MCAII-LAB-28 to 35 (Detection & Crisis Response):** Shore SOC vs. Ship alert triage, CTI transit bulletins, pre-drydock threat hunts at **Haldia/Cochin**, SDR `1575.42 MHz` jamming waterfall inspection, Safe-State manual fallback, 3-2-1 air-gapped recovery, and out-of-band Iridium voice reporting to the DPA.
* **MCAII-LAB-36 to 40 (Governance & Vetting):** Safety-impact risk scoring, IMO MSC.428(98) DOC audit package assembly, STCW VI/6-1 vs. VI/6-2 competency checks, Flag/MMD notification rules, and SIRE 2.0 / TMSA Element 13 post-incident review.
