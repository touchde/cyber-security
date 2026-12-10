# WIRELESS AND RADIO SECURITY — TABLE OF CONTENTS

How Wi-Fi, Bluetooth, RFID, and NFC work, where they are weak, and how to defend them, practised only on the reader's own access point and devices: radio basics, frames, WPA2 and WPA3, a controlled lab, handshakes, WPS, rogue access points, 802.1X, BLE, cards, receive-only SDR, and wireless monitoring.

**Before this course:** Network Penetration Testing.

## Chapter 1: Radio, Spectrum, and Wireless Boundaries

1. Frequency, channels, and bandwidth
2. Modulation and signal strength
3. Antennas
4. Regulation and consent in Cambodia
5. Interference against attack
6. Receive-only observation

## Chapter 2: Wi-Fi Frames and Network Discovery

1. 802.11 frame types
2. SSIDs, BSSIDs, and channels
3. Beacons and probes
4. The association lifecycle
5. Privacy: MAC randomisation
6. Capture metadata

## Chapter 3: WEP, WPA2, WPA3, and Enterprise Wi-Fi

1. Why WEP failed
2. WPA2-Personal and the four-way handshake
3. WPA3 and SAE
4. Transition mode and downgrade risk
5. Protected management frames
6. Personal against Enterprise
7. Encryption against authentication
8. Secure configuration choices

## Chapter 4: Build a Controlled Wireless Lab

1. An owned access point on an isolated SSID
2. A monitor-mode adapter
3. Test clients
4. A channel plan
5. Teardown and reset
6. The lab SSID on its own VLAN

## Chapter 5: Capture and Interpret Your Own Test Traffic

1. Capture prerequisites
2. Management, control, and data frames
3. Filtering by BSSID and channel
4. What encryption hides and what it does not
5. Avoiding third-party collection
6. Capture integrity

## Chapter 6: Handshake Security and Offline Guessing Risk

1. What a handshake contains
2. Why weak passphrases fall to offline guessing
3. Passphrase strength and guessing cost
4. How WPA3 changes this
5. Rotating secrets
6. Validating a capture
7. Monitoring after rotation

## Chapter 7: WPS Design Risks and Safe Validation

1. PIN and push-button modes
2. Why the PIN design is weak
3. Checking WPS on your own router
4. Turning WPS off
5. Enrolment windows
6. Lockout behaviour
7. Alternatives to WPS
8. Audit evidence

## Chapter 8: Rogue Access Point Risks and User Protections

1. Evil twins
2. Captive-portal deception
3. Client auto-join behaviour
4. Certificate validation for enterprise Wi-Fi
5. Wireless intrusion detection
6. User and admin safeguards

## Chapter 9: 802.1X, RADIUS, and Certificate Validation

1. Supplicant, authenticator, and server
2. EAP methods: EAP-TLS, PEAP, EAP-TTLS
3. FreeRADIUS in the lab
4. Server certificate checks on clients
5. Guest isolation
6. Common deployment failures
7. RADIUS accounting

## Chapter 10: Bluetooth Classic and BLE Security

1. Bluetooth Classic and BLE
2. Pairing and bonding
3. Advertising and GATT
4. Privacy addresses
5. LE Secure Connections
6. Inspecting your own devices with nRF Connect
7. Updates as a defence
8. GATT permissions
9. Capturing your own BLE traffic

## Chapter 11: RFID and NFC Threat Models

1. LF, HF, and NFC
2. Tags and readers
3. Identifiers against secrets
4. Why some cards can be copied
5. Choosing secure card technologies
6. Range and reading distance
7. Relay risks
8. Lab cards and emulators
9. Access-control mitigations

## Chapter 12: Receive-Only Software-Defined Radio

1. I/Q samples
2. Sampling rate and bandwidth
3. RTL-SDR and GQRX
4. Receiving ADS-B and weather sensors
5. Why this course never transmits
6. Antennas and local spectrum rules
7. Inspecting synthetic signals
8. Demodulation overview

## Chapter 13: Wireless Monitoring and Incident Response

1. Sensor placement
2. Rogue-device indicators
3. Detecting deauthentication floods
4. BLE inventory
5. Containment and evidence
6. Retention and privacy of captures

## Chapter 14: Practical Project: Audit and Harden Lab Wi-Fi

1. Scope and topology
2. Baseline configuration
3. Observations
4. Secure settings applied
5. Retest and report
6. Findings and evidence
