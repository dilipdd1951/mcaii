# Common Man's Dictionary: Maritime IT & OT Terms (Chapters 1–40)
**Quick-Reference Glossary for Seafarers & MMD Candidates**

Use the search bar on the top left to look up any technical acronym or term instantly.

| Term | Plain-English Translation | Shipboard / Everyday Analogy |
| :--- | :--- | :--- |
| **OT (Operational Technology)** | Computers and controllers that move or monitor physical machinery. | The Engine Governor, Steering Gear control, and ECDIS—things that move steel and water. |
| **IT (Information Technology)** | Office computers, emails, spreadsheets, and internet connections. | The Captain's desktop PC, ship's email, and crew Wi-Fi. |
| **Purdue Model** | A 5-floor building map separating heavy machinery on the ground floor from office computers on the top floor. | Ground floor = engine sensors; Top floor = satellite internet. Never let visitors walk straight from the roof to the main engine. |
| **NMEA 0183 / IEC 61162-450** | The simple text language navigation sensors use to talk to each other (`0183` = serial wire; `450` = Ethernet). | Passing an open postcard instead of a sealed envelope—anyone plugged into the wire can read or fake the message. |
| **Link Budget / dBm** | How loud a radio signal is when it reaches your antenna after traveling through space. | Hearing a tiny whisper from 20,200 km away (-130 dBm)—easy for a loud local noise (jammer) to drown out. |
| **DOP & RAIM** | **DOP:** How well-spaced GPS satellites are in the sky. **RAIM:** The receiver's built-in "lie detector" comparing 5+ satellites. | DOP is taking 3 compass bearings at 120° apart (good) vs. 10° apart (bad). RAIM spots one broken compass and ignores it. |
| **GNSS Jamming vs. Spoofing** | **Jamming:** Blinding GPS with static noise (no fix). **Spoofing:** Feeding fake GPS signals so it shows the wrong position silently. | Jamming = cutting the telephone wire (loud alarm). Spoofing = an impersonator on the line giving fake directions calmly. |
| **SOTDMA** | The "take-turns-talking" VHF radio schedule AIS transponders use so they don't talk over each other. | Like ships taking turns on VHF Channel 16—except nobody checks the speaker's ID card. |
| **IHO S-63 / S-100** | The digital lock-and-key envelope that keeps electronic sea charts genuine and tamper-free. | A wax-sealed official Admiralty chart folio—proves the chart is genuine, though the USB stick carrying it could still carry viruses. |
| **PLC / RTU** | Rugged industrial mini-computers inside machinery panels that read temperature/pressure and open/close valves. | The tireless watchkeeper inside the switchboard that flips switches automatically when temperature rises. |
| **Modbus / DNP3 / PROFINET** | Simple shop-floor languages PLCs and HMIs use to read gauges or operate valves. | Commands shouted across the engine room without a password—the valve obeys whoever shouts the command. |
| **HMI (Human-Machine Interface)** | The touchscreen or monitor in the Engine Control Room (ECR) or Bridge showing gauges and alarms. | The digital dashboard of your car—if the wire behind it is tricked, the speedometer can show 0 while you're doing 60. |
| **IEC 62443 Zones & Conduits** | **Zones:** Locking different rooms separately. **Conduits:** Putting a guarded security door between two rooms. | Keeping the Bridge, Engine Room, and Crew Mess behind separate locked doors with a guard checking IDs at each doorway. |
| **BPCS vs. SIS / ESD** | **BPCS:** Normal cruise control/automation. **SIS / ESD:** The emergency brake/overspeed trip that saves the ship if control fails. | BPCS is your car's gas pedal; SIS/ESD is the airbag and emergency handbrake—never wire them through the car's radio! |
| **VLAN (Virtual LAN)** | Splitting one physical network switch into invisible, separate lanes so crew traffic never mixes with ship control traffic. | Putting a concrete divider down the middle of a highway so passenger cars and heavy cargo trucks never collide. |
| **IDMZ (Industrial DMZ)** | A secure "waiting room" computer between the internet and the engine room where outside technicians must stop. | The gangway security shack—a shore technician must check in there and cannot walk straight into the Engine Control Room. |
| **BEC (Business Email Compromise)** | Criminals breaking into or faking an email account to trick someone into wiring money to a fake bank account. | A fake bunker supplier invoice with altered bank details sent right before sailing. |
| **EDR (Endpoint Detection & Response)** | An automated security guard installed on a computer that watches for virus behavior and blocks it. | Good for office PCs, bad for ECDIS/PLCs because the guard might freeze the screen during a tight channel transit. |
| **C2 Beaconing** | A hidden virus inside a ship computer quietly "phoning home" to a hacker's server every few minutes for orders. | A spy on board sending a secret Morse flash from a porthole every 10 minutes. |
| **SPAN / Mirror Port** | A "listen-only" copy port on a network switch that lets you inspect traffic without disturbing the equipment. | Listening on an extension phone quietly without making a sound or interrupting the call. |
| **SHA-256 Hash / Checksum** | A unique digital fingerprint of a file or PLC program—if even one comma changes, the fingerprint changes completely. | Weighing a sealed gold bar to the microgram before and after a technician touches it to prove nothing was swapped. |
| **SDR (Software-Defined Radio)** | A small USB radio receiver plugged into a laptop that displays live radio waves visually on a waterfall screen. | Night-vision goggles for radio waves—lets you see a GPS jammer flooding the 1575.42 MHz airwaves. |
| **Out-of-Band Communication** | Using a completely separate phone or radio channel when your main computer/email system is hacked. | Calling the DPA on an Inmarsat/Iridium satellite voice phone because the ship's email server is compromised. |
