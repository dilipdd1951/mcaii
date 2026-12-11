# MCAII-LAB-09: AIS Phantom Vessel & Spoof Detector (Indian Waters - MID 419)
import hashlib

ais_targets = [
    {"mmsi": "419001234", "name": "M.V. KONKAN STAR", "cpa_nm": 2.4, "radar_echo": True},
    {"mmsi": "419999888", "name": "UNKNOWN_PHANTOM_1", "cpa_nm": 0.1, "radar_echo": False},
    {"mmsi": "419999889", "name": "UNKNOWN_PHANTOM_2", "cpa_nm": 0.0, "radar_echo": False},
]

print("=== MCAII-LAB-09: Bridge AIS vs. X/S-Band Radar Cross-Check ===")
for t in ais_targets:
    print(f"AIS Target: {t['name']} (MMSI: {t['mmsi']}) | AIS CPA: {t['cpa_nm']} NM | Radar Echo: {t['radar_echo']}")
    if t["cpa_nm"] < 0.5 and not t["radar_echo"]:
        print("  >>> WARNING: AIS reports imminent collision, but X/S-Band Radar shows OPEN WATER!")
        print("  >>> ACTION: Treat as AIS Spoofing (COLREGs Rules 5 & 7). Do NOT alter course based on AIS alone; secure Pilot Plug.")
