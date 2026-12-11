# MCAII-LAB-08: GNSS Spoofing Simulator (M.V. Bharat Prabha - Mumbai Approach)
import time

nmea_stream = [
    "$GPGGA,041001.00,1854.120,N,07246.510,E,1,09,0.9,14.2,M,-68.5,M,,*4A",
    "$GPGGA,041002.00,1854.125,N,07246.515,E,1,09,0.9,14.2,M,-68.5,M,,*4B",
    # Spoofer injects a sudden 2.5 NM jump inland toward Colaba/Mumbai Harbour with ZERO GPS alarm!
    "$GPGGA,041003.00,1855.890,N,07248.920,E,1,12,0.7,14.2,M,-68.5,M,,*5C",
    "$GPGGA,041004.00,1855.910,N,07248.940,E,1,12,0.7,14.2,M,-68.5,M,,*5D"
]

print("=== MCAII-LAB-08: Bridge NMEA GNSS Feed Monitor (M.V. Bharat Prabha) ===")
prev_lat = None
for sentence in nmea_stream:
    parts = sentence.split(",")
    utc_time = parts[1]
    lat = float(parts[2])
    lon = float(parts[4])
    sats = parts[7]
    print(f"[UTC {utc_time}] Lat: {lat} N | Lon: {lon} E | Sats: {sats} | GPS Alarm: NONE")
    if prev_lat and abs(lat - prev_lat) > 0.5:
        print("  >>> ALERT: Impossible position jump detected without GPS receiver alarm!")
        print("  >>> ACTION: Suspect GNSS Spoofing! Switch to Radar Parallel Index, Visual Bearings & Echo Sounder.")
    prev_lat = lat
    time.sleep(1)
