
# Visual Architecture & Protocol Diagrams (Chapters 1–20)

---

## 1. IMO MSC.428(98) & NIST CSF Safety Management Integration (Chapters 1–5)
<div style="background:#0f172a; padding:20px; border-radius:10px; margin:18px 0;">
<svg viewBox="0 0 760 220" width="100%" xmlns="http://w3.org">
  <rect width="760" height="220" rx="8" fill="#0f172a"/>
  <text x="380" y="26" fill="#38bdf8" font-size="13.5" font-weight="bold" text-anchor="middle" letter-spacing="1.2">IMO MSC.428(98) &amp; ISM CODE CYBER RISK LIFECYCLE</text>

  <line x1="150" y1="95" x2="610" y2="95" stroke="#38bdf8" stroke-width="2" stroke-dasharray="5 3"/>

  <rect x="24" y="54" width="128" height="82" rx="8" fill="#162032" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="88" y="80" fill="#38bdf8" font-size="11.5" font-weight="bold" text-anchor="middle">1. IDENTIFY</text>
  <text x="88" y="100" fill="#f8fafc" font-size="10" text-anchor="middle">OT/IT Asset Inventory</text>
  <text x="88" y="116" fill="#94a3b8" font-size="9.5" text-anchor="middle">&amp; Critical Systems</text>

  <rect x="170" y="54" width="128" height="82" rx="8" fill="#162032" stroke="#34d399" stroke-width="1.5"/>
  <text x="234" y="80" fill="#34d399" font-size="11.5" font-weight="bold" text-anchor="middle">2. PROTECT</text>
  <text x="234" y="100" fill="#f8fafc" font-size="10" text-anchor="middle">VLAN Segmentation,</text>
  <text x="234" y="116" fill="#94a3b8" font-size="9.5" text-anchor="middle">USB &amp; Access Control</text>

  <rect x="316" y="54" width="128" height="82" rx="8" fill="#162032" stroke="#fbbf24" stroke-width="1.5"/>
  <text x="380" y="80" fill="#fbbf24" font-size="11.5" font-weight="bold" text-anchor="middle">3. DETECT</text>
  <text x="380" y="100" fill="#f8fafc" font-size="10" text-anchor="middle">Passive SPAN Logs</text>
  <text x="380" y="116" fill="#94a3b8" font-size="9.5" text-anchor="middle">&amp; Bridge Alarms</text>

  <rect x="462" y="54" width="128" height="82" rx="8" fill="#162032" stroke="#f87171" stroke-width="1.5"/>
  <text x="526" y="80" fill="#f87171" font-size="11.5" font-weight="bold" text-anchor="middle">4. RESPOND</text>
  <text x="526" y="100" fill="#f8fafc" font-size="10" text-anchor="middle">Isolate Infected Host</text>
  <text x="526" y="116" fill="#94a3b8" font-size="9.5" text-anchor="middle">&amp; Alert DPA / Flag</text>

  <rect x="608" y="54" width="128" height="82" rx="8" fill="#162032" stroke="#a78bfa" stroke-width="1.5"/>
  <text x="672" y="80" fill="#a78bfa" font-size="11.5" font-weight="bold" text-anchor="middle">5. RECOVER</text>
  <text x="672" y="100" fill="#f8fafc" font-size="10" text-anchor="middle">Offline Golden Image</text>
  <text x="672" y="116" fill="#94a3b8" font-size="9.5" text-anchor="middle">&amp; Manual Backup</text>

  <rect x="80" y="156" width="600" height="40" rx="6" fill="#1e293b" stroke="#475569" stroke-width="1.2"/>
  <text x="380" y="180" fill="#e2e8f0" font-size="11" font-weight="bold" text-anchor="middle">CONTINUOUS ISM CODE AUDIT LOOP: DOC Verification &bull; Annual SMS Review &bull; Port State Control Readiness</text>
</svg>
</div>

---

## 2. Shipboard IT vs. OT Convergence & Threat Vectors (Chapters 6–12)
<div style="background:#0f172a; padding:20px; border-radius:10px; margin:18px 0;">
<svg viewBox="0 0 760 250" width="100%" xmlns="http://w3.org">
  <rect width="760" height="250" rx="8" fill="#0f172a"/>
  <text x="380" y="26" fill="#38bdf8" font-size="13.5" font-weight="bold" text-anchor="middle" letter-spacing="1.2">SHIPBOARD IT vs. OT CONVERGENCE &amp; EXPOSURE VECTORS</text>

  <rect x="30" y="50" width="320" height="170" rx="8" fill="#162032" stroke="#60a5fa" stroke-width="1.6"/>
  <text x="190" y="76" fill="#60a5fa" font-size="12.5" font-weight="bold" text-anchor="middle">INFORMATION TECHNOLOGY (IT)</text>
  <text x="190" y="100" fill="#f8fafc" font-size="11" text-anchor="middle">&bull; Master / Chief Eng. Admin PCs</text>
  <text x="190" y="120" fill="#f8fafc" font-size="11" text-anchor="middle">&bull; Crew Welfare Wi-Fi &amp; BYOD</text>
  <text x="190" y="140" fill="#f8fafc" font-size="11" text-anchor="middle">&bull; Cargo Manifest &amp; Port Email</text>
  <rect x="54" y="160" width="272" height="42" rx="5" fill="#0f172a"/>
  <text x="190" y="178" fill="#94a3b8" font-size="10" text-anchor="middle">Priority: Data Confidentiality &amp; Integrity</text>
  <text x="190" y="193" fill="#fbbf24" font-size="10" text-anchor="middle">Vectors: Phishing, Ransomware, Rogue APs</text>

  <line x1="350" y1="135" x2="410" y2="135" stroke="#f87171" stroke-width="2.5" stroke-dasharray="4 3"/>
  <text x="380" y="124" fill="#f87171" font-size="10" font-weight="bold" text-anchor="middle">PIVOT</text>

  <rect x="410" y="50" width="320" height="170" rx="8" fill="#162032" stroke="#34d399" stroke-width="1.6"/>
  <text x="570" y="76" fill="#34d399" font-size="12.5" font-weight="bold" text-anchor="middle">OPERATIONAL TECHNOLOGY (OT)</text>
  <text x="570" y="100" fill="#f8fafc" font-size="11" text-anchor="middle">&bull; ECDIS, Radar, AIS &amp; Gyrocompass</text>
  <text x="570" y="120" fill="#f8fafc" font-size="11" text-anchor="middle">&bull; Propulsion PLCs &amp; Steering Gear</text>
  <text x="570" y="140" fill="#f8fafc" font-size="11" text-anchor="middle">&bull; Ballast Water &amp; Cargo Valves</text>
  <rect x="434" y="160" width="272" height="42" rx="5" fill="#0f172a"/>
  <text x="570" y="178" fill="#94a3b8" font-size="10" text-anchor="middle">Priority: Physical Safety &amp; 24/7 Availability</text>
  <text x="570" y="193" fill="#f87171" font-size="10" text-anchor="middle">Vectors: Unpatched WinOS, USBs, OEM Modems</text>
</svg>
</div>

---

## 3. ECDIS Chart-Update Kiosk & Removable Media Quarantine (Chapters 13–20)
<div style="background:#0f172a; padding:20px; border-radius:10px; margin:18px 0;">
<svg viewBox="0 0 760 190" width="100%" xmlns="http://w3.org">
  <rect width="760" height="190" rx="8" fill="#0f172a"/>
  <text x="380" y="26" fill="#38bdf8" font-size="13.5" font-weight="bold" text-anchor="middle" letter-spacing="1.2">SECURE ENC / AVCS CHART UPDATE &amp; USB SANITIZATION WORKFLOW</text>

  <rect x="28" y="54" width="205" height="104" rx="8" fill="#162032" stroke="#60a5fa" stroke-width="1.5"/>
  <text x="130" y="78" fill="#60a5fa" font-size="11" font-weight="bold" text-anchor="middle">1. SHORE / VSAT DOWNLOAD</text>
  <text x="130" y="100" fill="#f8fafc" font-size="10.5" text-anchor="middle">Ship Office Admin PC</text>
  <text x="130" y="118" fill="#94a3b8" font-size="9.5" text-anchor="middle">Verify S-63 Digital Signature</text>
  <text x="130" y="134" fill="#94a3b8" font-size="9.5" text-anchor="middle">&amp; SHA-256 Checksum</text>

  <line x1="233" y1="106" x2="278" y2="106" stroke="#fbbf24" stroke-width="2"/>

  <rect x="278" y="54" width="205" height="104" rx="8" fill="#162032" stroke="#fbbf24" stroke-width="1.5"/>
  <text x="380" y="78" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">2. QUARANTINE SCANNER</text>
  <text x="380" y="100" fill="#f8fafc" font-size="10.5" text-anchor="middle">Air-Gapped Bridge Kiosk</text>
  <text x="380" y="118" fill="#94a3b8" font-size="9.5" text-anchor="middle">Multi-Engine AV Scan on</text>
  <text x="380" y="134" fill="#94a3b8" font-size="9.5" text-anchor="middle">Dedicated Bridge-Only USB</text>

  <line x1="483" y1="106" x2="528" y2="106" stroke="#34d399" stroke-width="2"/>

  <rect x="528" y="54" width="205" height="104" rx="8" fill="#162032" stroke="#34d399" stroke-width="1.5"/>
  <text x="630" y="78" fill="#34d399" font-size="11" font-weight="bold" text-anchor="middle">3. PRIMARY / BACKUP ECDIS</text>
  <text x="630" y="100" fill="#f8fafc" font-size="10.5" text-anchor="middle">Hardware-Locked USB Port</text>
  <text x="630" y="118" fill="#94a3b8" font-size="9.5" text-anchor="middle">Import ENC Update &amp; Log</text>
  <text x="630" y="134" fill="#94a3b8" font-size="9.5" text-anchor="middle">in Bridge USB Register</text>
</svg>
</div>
