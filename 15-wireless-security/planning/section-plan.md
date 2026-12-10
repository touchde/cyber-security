# Wireless and Radio Security — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 98 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Network Penetration Testing (13). The learner leaves able to explain radio and 802.11 basics; compare WEP, WPA2, WPA3, and Enterprise; build an isolated wireless lab with their own access point; capture and read their own traffic; explain why weak passphrases and WPS fail; defend against rogue access points; deploy 802.1X with certificate validation; review BLE and card security; receive signals with SDR; and monitor wireless networks.

**Decisions (2026-12-10):**

- **Owned equipment only:** a cheap access point bought for the course on its own SSID, a USB Wi-Fi adapter with monitor mode, an RTL-SDR (receive-only), and the reader's own phones and cards; the author approves the hardware list.
- **Never other people's networks or devices:** every capture filters to the lab BSSID; the course never transmits on SDR.
- **Tools:** Wireshark, the aircrack-ng suite for capture and lab validation, hostapd, FreeRADIUS, nRF Connect, a Proxmark-free approach to cards (concepts and reader apps), and GQRX.
- **Law:** Cambodian telecom rules in short, dated.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                  | Taught in full in                              |
| ---------------------- | ---------------------------------------------- |
| Wi-Fi basics           | Networking for Security (04)                   |
| Network testing        | Network Penetration Testing (13)               |
| IoT radios             | IoT and Hardware Hacking (21)                  |
| Network access control | Network Defense and Security Architecture (23) |

## Lessons

| #   | Lesson                                         | Outline chapters | Topics |
| --- | ---------------------------------------------- | ---------------- | ------ |
| 1   | Radio, Frames, and Wi-Fi Security              | 1, 2, 3          | 20     |
| 2   | A Lab, Captures, and Handshakes                | 4, 5, 6          | 19     |
| 3   | WPS, Rogue Access Points, and Enterprise Wi-Fi | 7, 8, 9          | 21     |
| 4   | Bluetooth and Cards                            | 10, 11           | 18     |
| 5   | SDR, Monitoring, and a Project                 | 12, 13, 14       | 20     |

### Lesson 1 — Radio, Frames, and Wi-Fi Security (chapters 1, 2, 3)

Book sections: 1 Frequency, channels, and bandwidth; 2 Modulation and signal strength; 3 Antennas; 4 Regulation and consent in Cambodia; 5 Interference against attack; 6 Receive-only observation; 7 802.11 frame types; 8 SSIDs, BSSIDs, and channels; 9 Beacons and probes; 10 The association lifecycle; 11 Privacy: MAC randomisation; 12 Capture metadata; 13 Why WEP failed; 14 WPA2-Personal and the four-way handshake; 15 WPA3 and SAE; 16 Transition mode and downgrade risk; 17 Protected management frames; 18 Personal against Enterprise; 19 Encryption against authentication; 20 Secure configuration choices.

Steps (Mac, Kali VM with the USB adapter passed through): frequencies, channels, modulation, and antennas; regulation and receive-only observation; frames, SSIDs, BSSIDs, beacons, probes, and association seen in a capture of the lab AP; capture metadata and MAC randomisation; WEP's failure explained; the WPA2 handshake, SAE, transition mode, and PMF compared; encryption against authentication; secure configuration choices.

### Lesson 2 — A Lab, Captures, and Handshakes (chapters 4, 5, 6)

Book sections: 1 An owned access point on an isolated SSID; 2 A monitor-mode adapter; 3 Test clients; 4 A channel plan; 5 Teardown and reset; 6 The lab SSID on its own VLAN; 7 Capture prerequisites; 8 Management, control, and data frames; 9 Filtering by BSSID and channel; 10 What encryption hides and what it does not; 11 Avoiding third-party collection; 12 Capture integrity; 13 What a handshake contains; 14 Why weak passphrases fall to offline guessing; 15 Passphrase strength and guessing cost; 16 How WPA3 changes this; 17 Rotating secrets; 18 Validating a capture; 19 Monitoring after rotation.

Steps: the lab AP on an isolated SSID and its own VLAN, the adapter in monitor mode, a test client, and a channel plan; frames captured and filtered to the lab BSSID; what encryption hides; capture integrity; the lab handshake captured, validated, and checked against a deliberately weak made-up passphrase to show why length matters, then fixed with a long passphrase and WPA3; rotation and monitoring.

### Lesson 3 — WPS, Rogue Access Points, and Enterprise Wi-Fi (chapters 7, 8, 9)

Book sections: 1 PIN and push-button modes; 2 Why the PIN design is weak; 3 Checking WPS on your own router; 4 Turning WPS off; 5 Enrolment windows; 6 Lockout behaviour; 7 Alternatives to WPS; 8 Audit evidence; 9 Evil twins; 10 Captive-portal deception; 11 Client auto-join behaviour; 12 Certificate validation for enterprise Wi-Fi; 13 Wireless intrusion detection; 14 User and admin safeguards; 15 Supplicant, authenticator, and server; 16 EAP methods: EAP-TLS, PEAP, EAP-TTLS; 17 FreeRADIUS in the lab; 18 Server certificate checks on clients; 19 Guest isolation; 20 Common deployment failures; 21 RADIUS accounting.

Steps: WPS modes, enrolment windows, and lockout behaviour checked on the lab router, then WPS turned off and alternatives chosen; evil twins and captive portals explained with how clients auto-join; certificate validation; wireless intrusion detection; user and admin safeguards; 802.1X with hostapd and FreeRADIUS using EAP-TLS and PEAP; RADIUS accounting; client certificate checks; guest isolation; common failures.

### Lesson 4 — Bluetooth and Cards (chapters 10, 11)

Book sections: 1 Bluetooth Classic and BLE; 2 Pairing and bonding; 3 Advertising and GATT; 4 Privacy addresses; 5 LE Secure Connections; 6 Inspecting your own devices with nRF Connect; 7 Updates as a defence; 8 GATT permissions; 9 Capturing your own BLE traffic; 10 LF, HF, and NFC; 11 Tags and readers; 12 Identifiers against secrets; 13 Why some cards can be copied; 14 Choosing secure card technologies; 15 Range and reading distance; 16 Relay risks; 17 Lab cards and emulators; 18 Access-control mitigations.

Steps: Bluetooth Classic and BLE; pairing modes; GATT permissions; the reader's own devices inspected in nRF Connect and their BLE traffic captured; privacy addresses and LE Secure Connections; LF, HF, and NFC with their reading ranges; identifiers against secrets; why some cards can be copied and relay risks; lab cards; access-control mitigations and secure card choices.

### Lesson 5 — SDR, Monitoring, and a Project (chapters 12, 13, 14)

Book sections: 1 I/Q samples; 2 Sampling rate and bandwidth; 3 RTL-SDR and GQRX; 4 Receiving ADS-B and weather sensors; 5 Why this course never transmits; 6 Antennas and local spectrum rules; 7 Inspecting synthetic signals; 8 Demodulation overview; 9 Sensor placement; 10 Rogue-device indicators; 11 Detecting deauthentication floods; 12 BLE inventory; 13 Containment and evidence; 14 Retention and privacy of captures; 15 Scope and topology; 16 Baseline configuration; 17 Observations; 18 Secure settings applied; 19 Retest and report; 20 Findings and evidence.

Steps: I/Q samples, sampling rate, antennas, and local spectrum rules; an RTL-SDR receiving ADS-B and a weather sensor in GQRX; synthetic signals and demodulation; sensor placement; rogue-device and deauthentication detection in captures; a BLE inventory; containment, evidence, retention, and privacy; the project: the lab Wi-Fi audited, hardened, retested, and reported.

## Promises Between Lessons

| Made in | Promise                | Kept in                                        |
| ------- | ---------------------- | ---------------------------------------------- |
| 04      | Wi-Fi in short         | 1                                              |
| 3       | Network access control | Network Defense and Security Architecture (23) |
| 4       | IoT radios             | IoT and Hardware Hacking (21)                  |
