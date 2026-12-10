# WIRELESS AND RADIO SECURITY — TABLE OF CONTENTS

A course outline for the author’s review. Practical work is bounded to owned or explicitly authorized training labs.

**Before this course:** See the course README and complete its prerequisites. Every lab uses synthetic data and records defensive observations.

## Chapter 1: Radio, Spectrum, and Wireless Boundaries

1. frequency, channels, and bandwidth
2. modulation and signal strength
3. regulatory and consent boundaries — interference versus attack
4. antenna placement — receive-only observation

## Chapter 2: Wi-Fi Frames and Network Discovery

1. 802.11 frame types
2. SSIDs, BSSIDs, and channels
3. beacon and probe behavior
4. association lifecycle
5. capture metadata — privacy implications

## Chapter 3: WEP, WPA2, WPA3, and Enterprise Wi-Fi

1. shared-key versus enterprise authentication
2. four-way handshake purpose
3. SAE and transition mode
4. encryption versus authentication
5. downgrade risks
6. secure configuration choices

## Chapter 4: Build a Controlled Wireless Lab

1. owned access point configuration
2. isolated SSID and VLAN — test-client provisioning
3. monitor-mode adapter setup
4. channel plan — teardown and reset

## Chapter 5: Capture and Interpret Your Own Test Traffic

1. capture prerequisites
2. management and data frames
3. filter by BSSID and channel
4. distinguish encrypted content
5. capture integrity
6. avoid third-party collection

## Chapter 6: Handshake Security and Offline Guessing Risk

1. handshake contents and limits
2. synthetic passphrase strength
3. offline guess cost
4. capture validation — WPA3 protections
5. rotate secrets and monitor

## Chapter 7: WPS Design Risks and Safe Validation

1. PIN and push-button modes
2. enrollment windows — lockout behavior
3. own-device configuration review
4. disablement and alternatives — audit evidence

## Chapter 8: Rogue Access Point Risks and User Protections

1. evil-twin concept — certificate validation
2. captive-portal deception
3. client auto-join behavior
4. wireless intrusion detection
5. user and admin safeguards

## Chapter 9: 802.1X, RADIUS, and Certificate Validation

1. supplicant, authenticator, and server roles
2. EAP method overview
3. server certificate checks
4. RADIUS accounting
5. guest isolation
6. deployment failure modes

## Chapter 10: Bluetooth Classic and BLE Security

1. pairing and bonding — advertising and GATT
2. permissions and privacy addresses
3. secure connection modes
4. own-device capture
5. firmware and OS updates

## Chapter 11: RFID and NFC Threat Models

1. frequency and range — tag and reader roles
2. identifier versus secret
3. relay and cloning risks — lab cards and emulators
4. access-control mitigations

## Chapter 12: Receive-Only Software-Defined Radio

1. I/Q sample concepts — sampling rate and bandwidth
2. antenna and local spectrum rules
3. inspect synthetic signals
4. demodulation overview — avoid transmitting

## Chapter 13: Wireless Monitoring and Incident Response

1. sensor placement
2. rogue-device indicators
3. deauthentication detection
4. BLE inventory
5. containment choices
6. evidence retention and privacy

## Chapter 14: Practical Project: Audit and Harden Lab Wi-Fi

1. scope and topology
2. baseline configuration
3. controlled observations
4. findings and evidence
5. apply secure settings
6. retest and report
