# Wireless and Radio Security — Lesson Plan

How the 14 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 14 chapters with 73 topics, merged into 5 lessons.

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
| IoT radios             | IoT and Hardware Hacking (20)                  |
| Network access control | Network Defense and Security Architecture (22) |

## Lessons

| #   | Lesson                                   | Outline chapters | Topics |
| --- | ---------------------------------------- | ---------------- | ------ |
| 1   | Radio, Frames, and Wi-Fi Security        | 1, 2, 3          | 16     |
| 2   | A Lab, Captures, Handshakes, and WPS     | 4, 5, 6, 7       | 19     |
| 3   | Rogue Access Points and Enterprise Wi-Fi | 8, 9             | 11     |
| 4   | Bluetooth, Cards, and SDR                | 10, 11, 12       | 17     |
| 5   | Monitoring and a Project                 | 13, 14           | 10     |

### Lesson 1 — Radio, Frames, and Wi-Fi Security (chapters 1, 2, 3)

Book sections: 1 Frequency, channels, and bandwidth; 2 Modulation and signal strength; 3 Antennas; 4 Regulation and consent in Cambodia; 5 Interference against attack; 6 802.11 frame types; 7 SSIDs, BSSIDs, and channels; 8 Beacons and probes; 9 The association lifecycle; 10 Privacy: MAC randomisation; 11 Why WEP failed; 12 WPA2-Personal and the four-way handshake; 13 WPA3 and SAE; 14 Transition mode and downgrade risk; 15 Protected management frames; 16 Personal against Enterprise.

Steps (Mac, Kali VM with the USB adapter passed through): frequencies, channels, modulation, and antennas; regulation; frames, SSIDs, BSSIDs, beacons, probes, and association seen in a capture of the lab AP; MAC randomisation; WEP's failure explained; the WPA2 handshake, SAE, transition mode, and PMF compared.

### Lesson 2 — A Lab, Captures, Handshakes, and WPS (chapters 4, 5, 6, 7)

Book sections: 1 An owned access point on an isolated SSID; 2 A monitor-mode adapter; 3 Test clients; 4 A channel plan; 5 Teardown and reset; 6 Capture prerequisites; 7 Management, control, and data frames; 8 Filtering by BSSID and channel; 9 What encryption hides and what it does not; 10 Avoiding third-party collection; 11 What a handshake contains; 12 Why weak passphrases fall to offline guessing; 13 Passphrase strength and guessing cost; 14 How WPA3 changes this; 15 Rotating secrets; 16 PIN and push-button modes; 17 Why the PIN design is weak; 18 Checking WPS on your own router; 19 Turning WPS off.

Steps: the lab AP on an isolated SSID, the adapter in monitor mode, a test client, and a channel plan; frames captured and filtered to the lab BSSID; what encryption hides; the lab handshake captured and checked against a deliberately weak made-up passphrase to show why length matters, then fixed with a long passphrase and WPA3; WPS checked on the lab router and turned off.

### Lesson 3 — Rogue Access Points and Enterprise Wi-Fi (chapters 8, 9)

Book sections: 1 Evil twins; 2 Captive-portal deception; 3 Client auto-join behaviour; 4 Certificate validation for enterprise Wi-Fi; 5 Wireless intrusion detection; 6 Supplicant, authenticator, and server; 7 EAP methods: EAP-TLS, PEAP, EAP-TTLS; 8 FreeRADIUS in the lab; 9 Server certificate checks on clients; 10 Guest isolation; 11 Common deployment failures.

Steps: evil twins and captive portals explained with how clients auto-join; certificate validation; wireless intrusion detection; 802.1X with hostapd and FreeRADIUS using EAP-TLS and PEAP; client certificate checks; guest isolation; common failures.

### Lesson 4 — Bluetooth, Cards, and SDR (chapters 10, 11, 12)

Book sections: 1 Bluetooth Classic and BLE; 2 Pairing and bonding; 3 Advertising and GATT; 4 Privacy addresses; 5 LE Secure Connections; 6 Inspecting your own devices with nRF Connect; 7 Updates as a defence; 8 LF, HF, and NFC; 9 Tags and readers; 10 Identifiers against secrets; 11 Why some cards can be copied; 12 Choosing secure card technologies; 13 I/Q samples; 14 Sampling rate and bandwidth; 15 RTL-SDR and GQRX; 16 Receiving ADS-B and weather sensors; 17 Why this course never transmits.

Steps: Bluetooth Classic and BLE; pairing modes; the reader's own devices inspected in nRF Connect; privacy addresses and LE Secure Connections; LF, HF, and NFC; identifiers against secrets; choosing secure card technologies; an RTL-SDR receiving ADS-B and a weather sensor in GQRX.

### Lesson 5 — Monitoring and a Project (chapters 13, 14)

Book sections: 1 Sensor placement; 2 Rogue-device indicators; 3 Detecting deauthentication floods; 4 BLE inventory; 5 Containment and evidence; 6 Scope and topology; 7 Baseline configuration; 8 Observations; 9 Secure settings applied; 10 Retest and report.

Steps: sensor placement; rogue-device and deauthentication detection in captures; a BLE inventory; containment and evidence; the project: the lab Wi-Fi audited, hardened, retested, and reported.

## Promises Between Lessons

| Made in | Promise                | Kept in                                        |
| ------- | ---------------------- | ---------------------------------------------- |
| 04      | Wi-Fi in short         | 1                                              |
| 3       | Network access control | Network Defense and Security Architecture (22) |
| 4       | IoT radios             | IoT and Hardware Hacking (20)                  |
