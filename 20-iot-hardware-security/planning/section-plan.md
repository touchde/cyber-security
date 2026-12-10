# IoT and Hardware Hacking — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 91 topics, merged into 5 lessons.

**Book only:** each lesson is an English `en/book.md` with its `examples/`; no slides, video scripts, or Khmer (the author's rule).

**Who it is for:** someone who finished Binary Exploitation (18). The learner leaves able to threat model a device; work safely at a bench; identify components; use UART, JTAG/SWD, and SPI flash on their own hardware; extract, analyse, and emulate firmware; inspect MQTT and CoAP; and recommend secure boot, signed updates, unique credentials, and SBOMs.

**Decisions (2026-12-10):**

- **Owned hardware only:** an ESP32 development board, a cheap router or IP camera bought for the course, a USB-to-serial adapter, a SOIC clip and CH341A programmer, and a logic analyser (the author supplies or approves each).
- **Firmware:** from the reader's own devices and vendors' public update files; OpenWrt images as a reference.
- **Tools:** a multimeter, PulseView/sigrok, `screen`/`picocom`, OpenOCD, `flashrom`, binwalk, QEMU, Mosquitto in `cs-iot-*` on 59200–59209, and Wireshark.
- **Safety:** electrical safety rules in every hardware lesson.
- **No storyline and no characters:** each lesson stands alone; examples use the made-up organisations in `EXAMPLE-DATA.md`.

**Topics that other courses teach in full** get one short topic or mention here and a pointer by name:

| Topic                  | Taught in full in                              |
| ---------------------- | ---------------------------------------------- |
| Assembly and Ghidra    | Reverse Engineering (17)                       |
| Memory corruption      | Binary Exploitation (18)                       |
| Wireless and BLE       | Wireless and Radio Security (15)               |
| OT and PLCs            | OT and Industrial Control System Security (37) |
| Supply chain and SBOMs | Secure Development and DevSecOps (32)          |

## Lessons

| #   | Lesson                                       | Outline chapters | Topics |
| --- | -------------------------------------------- | ---------------- | ------ |
| 1   | Attack Surface and Electronics               | 1, 2             | 15     |
| 2   | Tools, Components, and UART                  | 3, 4, 5          | 20     |
| 3   | JTAG, SWD, and Flash                         | 6, 7             | 15     |
| 4   | Firmware Extraction, Analysis, and Emulation | 8, 9, 10         | 22     |
| 5   | Protocols, Securing Devices, and a Project   | 11, 12, 13       | 19     |

### Lesson 1 — Attack Surface and Electronics (chapters 1, 2)

Book sections: 1 What counts as IoT; 2 Device, cloud, and app: trust boundaries and data flows; 3 Exposed interfaces: radio, network, debug ports, USB; 4 Update and support lifetimes; 5 Threat modelling a device; 6 OWASP IoT Top 10 and ETSI EN 303 645; 7 Device lifecycle; 8 Inventory and ownership; 9 Voltage, current, and resistance; 10 Digital logic levels: 3.3 V and 5 V; 11 Reading a schematic; 12 ESD and short-circuit safety; 13 A safe bench; 14 UART voltage compatibility; 15 Board power limits.

Steps (bench and Mac): device types and the device lifecycle; a threat model for an IP camera with its app and cloud; interfaces listed; support lifetimes; inventory and ownership; OWASP IoT Top 10 and ETSI EN 303 645; voltage and logic levels measured; UART voltage compatibility and board power limits; a schematic read; ESD and a safe bench.

### Lesson 2 — Tools, Components, and UART (chapters 3, 4, 5)

Book sections: 1 Multimeter and continuity; 2 USB-to-serial adapters; 3 Logic analysers and sampling; 4 Probes, clips, and grounding; 5 Soldering basics; 6 Adapter driver checks; 7 Safe tool storage; 8 Board markings and datasheets; 9 Microcontrollers and SoCs; 10 Flash chips and packages; 11 Debug headers and test points; 12 Photographing and documenting a board; 13 Pinout confidence; 14 How UART works; 15 Finding TX, RX, and GND; 16 Finding the baud rate; 17 Boot logs and console access; 18 Disabling or restricting the console; 19 Authentication exposure on consoles; 20 Firmware recovery risk.

Steps: multimeter, serial adapter with driver checks, logic analyser, probes, soldering, and tool storage; the router's board photographed, chips identified from datasheets, headers and test points found, and pinout confidence noted; UART explained; TX, RX, and GND found with a multimeter; baud rate measured with the logic analyser; the boot log read with `picocom`; console authentication and recovery risks; console restriction as the fix.

### Lesson 3 — JTAG, SWD, and Flash (chapters 6, 7)

Book sections: 1 What debug ports are for; 2 Finding JTAG and SWD pins; 3 OpenOCD; 4 Lock states and readout protection; 5 Debug fuses and lifecycle controls; 6 Pin discovery limits; 7 Authorised connection; 8 Read-only identification; 9 SPI and I2C buses; 10 Identifying a flash chip; 11 Reading flash with a clip and flashrom; 12 Secrets stored in flash; 13 Encryption and secure boot as defences; 14 Read-only capture; 15 Integrity hashes.

Steps: JTAG and SWD purpose and pin-discovery limits; an authorised, read-only OpenOCD connection identifying the ESP32; readout protection and fuses; SPI and I2C; the router's flash identified and read with a SOIC clip and `flashrom` as a read-only capture; integrity hashes; secrets in flash; encryption and secure boot.

### Lesson 4 — Firmware Extraction, Analysis, and Emulation (chapters 8, 9, 10)

Book sections: 1 Vendor update packages; 2 Backups from the device; 3 Serial and bootloader recovery; 4 Chip-off and its risks; 5 Verifying image hashes; 6 Chain of custody; 7 Verifying the image source; 8 Signatures and entropy; 9 Extracting file systems; 10 Configuration and startup scripts; 11 Embedded secrets and keys; 12 Outdated components and SBOMs; 13 Comparing firmware versions; 14 Firmware manifests; 15 False-positive triage; 16 Architecture and root file system; 17 QEMU user and system modes; 18 Firmadyne-style full emulation; 19 Network isolation; 20 Emulation gaps; 21 Simulated service behaviour; 22 Documenting non-equivalence.

Steps: a vendor update file and a device backup; bootloader recovery; chip-off risks; chain of custody; hashes and image source verified; binwalk on the router's image: signatures, entropy, file systems, manifests, startup scripts, a planted test key, old components, false positives, and two versions compared; an OpenWrt image emulated with QEMU in user and system mode, isolated, with simulated services, gaps, and non-equivalence documented.

### Lesson 5 — Protocols, Securing Devices, and a Project (chapters 11, 12, 13)

Book sections: 1 MQTT brokers, clients, and topics; 2 MQTT authentication, ACLs, and TLS; 3 Retained messages and wildcards; 4 CoAP methods and DTLS; 5 Capturing IoT traffic in the lab; 6 Zigbee and BLE in short; 7 Secure boot; 8 Signed updates; 9 Unique device identity and credentials; 10 Least-privilege services; 11 SBOMs and patch policy; 12 Secure decommissioning; 13 Labelling schemes and regulation; 14 Authorisation and scope; 15 Inventory of interfaces; 16 Firmware review; 17 Network services; 18 Prioritised findings; 19 Hardening and retest.

Steps: Mosquitto in Docker; MQTT topics, ACLs, TLS, retained messages, and wildcards; CoAP with DTLS; IoT traffic captured; Zigbee and BLE named; secure boot, signed updates, unique credentials, least privilege, SBOMs, decommissioning, and labelling; the project: the lab router assessed, findings prioritised, hardened, and retested.

## Promises Between Lessons

| Made in | Promise            | Kept in                          |
| ------- | ------------------ | -------------------------------- |
| 18      | Memory corruption  | 4                                |
| 4       | Firmware reversing | Reverse Engineering (17)         |
| 5       | BLE                | Wireless and Radio Security (15) |
