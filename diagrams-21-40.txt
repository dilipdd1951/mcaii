
# Visual Architecture & Protocol Diagrams (Chapters 21–40)

---

## 1. Shipboard Purdue IT/OT Segmentation & Zero-Trust Boundaries (Chapters 21–24)
<div style="background:#0f172a; padding:20px; border-radius:10px; margin:18px 0;">
<svg viewBox="0 0 760 320" width="100%" xmlns="http://w3.org">
  <rect width="760" height="320" rx="8" fill="#0f172a"/>
  <text x="380" y="28" fill="#38bdf8" font-size="14" font-weight="bold" text-anchor="middle" letter-spacing="1.2">SHIPBOARD PURDUE MODEL &amp; ZERO-TRUST BOUNDARIES</text>
  
  <rect x="60" y="48" width="640" height="44" rx="6" fill="#1e293b" stroke="#60a5fa" stroke-width="1.5"/>
  <text x="380" y="75" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">LEVEL 4–5: Shore Fleet Operations, VSAT / Starlink LEO &amp; Crew Wi-Fi (VLAN 10)</text>
  
  <rect x="120" y="108" width="520" height="40" rx="6" fill="#312e81" stroke="#fbbf24" stroke-width="1.8"/>
  <text x="380" y="133" fill="#fbbf24" font-size="13" font-weight="bold" text-anchor="middle">LEVEL 3.5 (IDMZ): Bastion Jump Host, Offline AV Staging &amp; Vendor VPN</text>
  
  <rect x="60" y="166" width="300" height="60" rx="6" fill="#162032" stroke="#34d399" stroke-width="1.5"/>
  <text x="210" y="191" fill="#34d399" font-size="12" font-weight="bold" text-anchor="middle">LEVEL 2–3: BRIDGE NAVIGATION OT</text>
  <text x="210" y="211" fill="#cbd5e1" font-size="11" text-anchor="middle">ECDIS &bull; Radar &bull; VDR &bull; Integrated Bridge</text>

  <rect x="400" y="166" width="300" height="60" rx="6" fill="#162032" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="550" y="191" fill="#38bdf8" font-size="12" font-weight="bold" text-anchor="middle">LEVEL 2–3: ENGINE CONTROL &amp; CARGO</text>
  <text x="550" y="211" fill="#cbd5e1" font-size="11" text-anchor="middle">IAS Consoles &bull; Power Mgmt &bull; Ballast HMI</text>

  <rect x="60" y="244" width="640" height="52" rx="6" fill="#1e1b4b" stroke="#f87171" stroke-width="1.5"/>
  <text x="380" y="267" fill="#fca5a5" font-size="12" font-weight="bold" text-anchor="middle">LEVEL 0–1: FIELD SENSORS, ACTUATORS &amp; PLCs (AIR-GAPPED / HARDENED)</text>
  <text x="380" y="285" fill="#e2e8f0" font-size="11" text-anchor="middle">GNSS Receivers &bull; AIS Transponders &bull; Gyro &bull; Main Engine Governors &bull; Steering Gear</text>
</svg>
</div>

---

## 2. GNSS Spoofing Detection & Bridge Navigation Fallback Flow (Chapters 26–30)
<div style="background:#0f172a; padding:20px; border-radius:10px; margin:18px 0;">
<svg viewBox="0 0 760 220" width="100%" xmlns="http://w3.org">
  <rect width="760" height="220" rx="8" fill="#0f172a"/>
  <text x="380" y="26" fill="#38bdf8" font-size="13.5" font-weight="bold" text-anchor="middle" letter-spacing="1.2">GNSS SPOOFING ANOMALY &amp; BRIDGE RESILIENCE WORKFLOW</text>
  
  <rect x="28" y="54" width="205" height="132" rx="8" fill="#1e1b4b" stroke="#f87171" stroke-width="1.6"/>
  <text x="130" y="80" fill="#fca5a5" font-size="12" font-weight="bold" text-anchor="middle">1. RF THREAT INJECTION</text>
  <text x="130" y="104" fill="#f8fafc" font-size="11" text-anchor="middle">False L1/L5 Meaconing Signal</text>
  <text x="130" y="124" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Sudden C/N0 power spike</text>
  <text x="130" y="142" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Clock drift / HDOP jump</text>
  <text x="130" y="160" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Position drift into shoal water</text>

  <line x1="233" y1="120" x2="275" y2="120" stroke="#fbbf24" stroke-width="2" stroke-dasharray="4 3"/>

  <rect x="275" y="54" width="210" height="132" rx="8" fill="#162032" stroke="#fbbf24" stroke-width="1.6"/>
  <text x="380" y="80" fill="#fbbf24" font-size="12" font-weight="bold" text-anchor="middle">2. MULTI-SENSOR CROSS-CHECK</text>
  <text x="380" y="104" fill="#f8fafc" font-size="11" text-anchor="middle">NMEA 0183 / IEC 61162-450</text>
  <text x="380" y="124" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Compare GNSS vs. Gyro + Log</text>
  <text x="380" y="142" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Radar Parallel Indexing (PI)</text>
  <text x="380" y="160" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Multi-constellation RAIM alert</text>

  <line x1="485" y1="120" x2="527" y2="120" stroke="#34d399" stroke-width="2" stroke-dasharray="4 3"/>

  <rect x="527" y="54" width="205" height="132" rx="8" fill="#162032" stroke="#34d399" stroke-width="1.6"/>
  <text x="630" y="80" fill="#34d399" font-size="12" font-weight="bold" text-anchor="middle">3. OOW FALLBACK ACTION</text>
  <text x="630" y="104" fill="#f8fafc" font-size="11" text-anchor="middle">Isolate Corrupted Feed</text>
  <text x="630" y="124" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Switch ECDIS to DR / EP mode</text>
  <text x="630" y="142" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Visual &amp; Radar fixing</text>
  <text x="630" y="160" fill="#cbd5e1" font-size="10.5" text-anchor="middle">&bull; Log VDR &amp; alert DPA / NAVAREA</text>
</svg>
</div>

---

## 3. Low-Bandwidth Edge AI & Ship-to-Shore SOC Pipeline (Chapters 33–40)
<div style="background:#0f172a; padding:20px; border-radius:10px; margin:18px 0;">
<svg viewBox="0 0 760 190" width="100%" xmlns="http://w3.org">
  <rect width="760" height="190" rx="8" fill="#0f172a"/>
  <text x="380" y="26" fill="#38bdf8" font-size="13.5" font-weight="bold" text-anchor="middle" letter-spacing="1.2">SHIPBOARD EDGE AI TELEMETRY &amp; SATELLITE SOC COMPRESSION</text>
  
  <rect x="30" y="52" width="205" height="106" rx="8" fill="#162032" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="132" y="78" fill="#38bdf8" font-size="11.5" font-weight="bold" text-anchor="middle">PASSIVE SPAN TAP</text>
  <text x="132" y="100" fill="#f8fafc" font-size="11" text-anchor="middle">Hardware Data Diode</text>
  <text x="132" y="120" fill="#94a3b8" font-size="10" text-anchor="middle">Zero packet injection onto</text>
  <text x="132" y="135" fill="#94a3b8" font-size="10" text-anchor="middle">Bridge or Engine OT buses</text>

  <line x1="235" y1="105" x2="278" y2="105" stroke="#38bdf8" stroke-width="2"/>

  <rect x="278" y="52" width="205" height="106" rx="8" fill="#162032" stroke="#a78bfa" stroke-width="1.5"/>
  <text x="380" y="78" fill="#a78bfa" font-size="11.5" font-weight="bold" text-anchor="middle">ONBOARD EDGE AI NODE</text>
  <text x="380" y="100" fill="#f8fafc" font-size="11" text-anchor="middle">Local Anomaly Scoring</text>
  <text x="380" y="120" fill="#94a3b8" font-size="10" text-anchor="middle">99% log reduction; works</text>
  <text x="380" y="135" fill="#94a3b8" font-size="10" text-anchor="middle">offline during SATCOM blackout</text>

  <line x1="483" y1="105" x2="525" y2="105" stroke="#34d399" stroke-width="2"/>

  <rect x="525" y="52" width="205" height="106" rx="8" fill="#162032" stroke="#34d399" stroke-width="1.5"/>
  <text x="627" y="78" fill="#34d399" font-size="11.5" font-weight="bold" text-anchor="middle">SHORE FLEET SOC</text>
  <text x="627" y="100" fill="#f8fafc" font-size="11" text-anchor="middle">STIX/TAXII JSON Alerts</text>
  <text x="627" y="120" fill="#94a3b8" font-size="10" text-anchor="middle">&lt; 5 KB alert bursts over</text>
  <text x="627" y="135" fill="#94a3b8" font-size="10" text-anchor="middle">VSAT / Starlink / Iridium</text>
</svg>
</div>
