# MCAII-LAB-15 & 16: Engine Room Modbus Spoofing & PLC Hash Check (M.V. Konkan Star)
import hashlib

# Simulated PLC Register vs Physical Engine-Side Gauge
hmi_displayed_temp_c = 82.0   # Spoofed via Modbus Function Code 06 (Write Single Register)
local_thermometer_c = 96.5    # Actual physical reading on Main Engine

print("=== MCAII-LAB-15: ECR Physical Multi-Source Validation ===")
print(f"ECR HMI Screen Reading : {hmi_displayed_temp_c}°C")
print(f"Local Mechanical Gauge : {local_thermometer_c}°C")

if abs(local_thermometer_c - hmi_displayed_temp_c) > 5.0:
    print("  >>> CRITICAL MISMATCH: Probable Modbus Register Spoofing or Transducer Fault!")
    print("  >>> ACTION: Trust local mechanical gauge (96.5°C). Inform Chief Engineer & Bridge; switch to local manual control.")

# Lab 16: Post-Service Governor Firmware SHA-256 Baseline Check
approved_baseline_logic = b"ME_GOVERNOR_V4.2_MAX_RPM_105_OVERSPEED_115"
post_service_logic = b"ME_GOVERNOR_V4.2_MAX_RPM_105_OVERSPEED_135"  # Unauthorized overspeed change!

h1 = hashlib.sha256(approved_baseline_logic).hexdigest()
h2 = hashlib.sha256(post_service_logic).hexdigest()

print("\n=== MCAII-LAB-16: Post-Service PLC/Governor SHA-256 Verification ===")
print(f"Sea-Trial Baseline Hash : {h1[:24]}...")
print(f"Post-Service Hash       : {h2[:24]}...")
if h1 != h2:
    print("  >>> HASH MISMATCH: Unauthorized PLC/Governor logic change detected! Do NOT sail until restored.")
