# Wireless and Radio Security — Lesson Plan

The 14 outline chapters contain 70 distinct topics, grouped into 4 book lessons. Planned on 2026-12-10 for author review.

**Book only:** English `en/book.md` and course lab materials. No slides, scripts, or Khmer at this stage.

**Scope:** Every hands-on exercise is limited to the isolated course lab, synthetic data, and authorized systems. Each lesson pairs observations with detection, mitigation, cleanup, and reporting.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | Radio and Wireless Foundations | 1–3 | 15 |
| 2 | Wi-Fi Security and Controlled Testing | 4–6 | 15 |
| 3 | Bluetooth, RFID, NFC, and SDR | 7–10 | 20 |
| 4 | Monitoring, Defense, and Lab Audit | 11–14 | 20 |

### Lesson 1 — Radio and Wireless Foundations

This lesson covers:
- **Chapter 1: Radio, Spectrum, and Wireless Boundaries** (4 topics): frequency, channels, and bandwidth, modulation and signal strength, regulatory and consent boundaries — interference versus attack, antenna placement — receive-only observation.
- **Chapter 2: Wi-Fi Frames and Network Discovery** (5 topics): 802.11 frame types, SSIDs, BSSIDs, and channels, beacon and probe behavior, association lifecycle, capture metadata — privacy implications.
- **Chapter 3: WEP, WPA2, WPA3, and Enterprise Wi-Fi** (6 topics): shared-key versus enterprise authentication, four-way handshake purpose, SAE and transition mode, encryption versus authentication, downgrade risks, secure configuration choices.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 2 — Wi-Fi Security and Controlled Testing

This lesson covers:
- **Chapter 4: Build a Controlled Wireless Lab** (4 topics): owned access point configuration, isolated SSID and VLAN — test-client provisioning, monitor-mode adapter setup, channel plan — teardown and reset.
- **Chapter 5: Capture and Interpret Your Own Test Traffic** (6 topics): capture prerequisites, management and data frames, filter by BSSID and channel, distinguish encrypted content, capture integrity, avoid third-party collection.
- **Chapter 6: Handshake Security and Offline Guessing Risk** (5 topics): handshake contents and limits, synthetic passphrase strength, offline guess cost, capture validation — WPA3 protections, rotate secrets and monitor.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 3 — Bluetooth, RFID, NFC, and SDR

This lesson covers:
- **Chapter 7: WPS Design Risks and Safe Validation** (4 topics): PIN and push-button modes, enrollment windows — lockout behavior, own-device configuration review, disablement and alternatives — audit evidence.
- **Chapter 8: Rogue Access Point Risks and User Protections** (5 topics): evil-twin concept — certificate validation, captive-portal deception, client auto-join behavior, wireless intrusion detection, user and admin safeguards.
- **Chapter 9: 802.1X, RADIUS, and Certificate Validation** (6 topics): supplicant, authenticator, and server roles, EAP method overview, server certificate checks, RADIUS accounting, guest isolation, deployment failure modes.
- **Chapter 10: Bluetooth Classic and BLE Security** (5 topics): pairing and bonding — advertising and GATT, permissions and privacy addresses, secure connection modes, own-device capture, firmware and OS updates.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 4 — Monitoring, Defense, and Lab Audit

This lesson covers:
- **Chapter 11: RFID and NFC Threat Models** (4 topics): frequency and range — tag and reader roles, identifier versus secret, relay and cloning risks — lab cards and emulators, access-control mitigations.
- **Chapter 12: Receive-Only Software-Defined Radio** (4 topics): I/Q sample concepts — sampling rate and bandwidth, antenna and local spectrum rules, inspect synthetic signals, demodulation overview — avoid transmitting.
- **Chapter 13: Wireless Monitoring and Incident Response** (6 topics): sensor placement, rogue-device indicators, deauthentication detection, BLE inventory, containment choices, evidence retention and privacy.
- **Chapter 14: Practical Project: Audit and Harden Lab Wi-Fi** (6 topics): scope and topology, baseline configuration, controlled observations, findings and evidence, apply secure settings, retest and report.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

## Cross-Course Boundaries

| Topic | Full treatment |
|---|---|
| Foundational networking, operating systems, and scripting | Courses 02–07 |
| Detection, incident response, and remediation operations | Courses 22–30 |
| Course-specific deeper material | See the course README prerequisites and related courses |
