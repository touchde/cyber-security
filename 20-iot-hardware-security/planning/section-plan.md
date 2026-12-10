# IoT and Hardware Hacking — Lesson Plan

How the 13 outline chapters become lessons, so every topic has a place. Planned on 2026-12-10 for the author's review: the draft's 0 lessons became 13 chapters with 71 topics, merged into 4 lessons.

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

| #   | Lesson                                             | Outline chapters | Topics |
| --- | -------------------------------------------------- | ---------------- | ------ |
| 1   | Attack Surface, Electronics, Tools, and Components | 1, 2, 3, 4       | 21     |
| 2   | Debug Interfaces and Flash                         | 5, 6, 7          | 15     |
| 3   | Firmware Extraction, Analysis, and Emulation       | 8, 9, 10         | 16     |
| 4   | Protocols, Securing Devices, and a Project         | 11, 12, 13       | 19     |

### Lesson 1 — Attack Surface, Electronics, Tools, and Components (chapters 1, 2, 3, 4)

Book sections: 1 What counts as IoT; 2 Device, cloud, and app: trust boundaries and data flows; 3 Exposed interfaces: radio, network, debug ports, USB; 4 Update and support lifetimes; 5 Threat modelling a device; 6 OWASP IoT Top 10 and ETSI EN 303 645; 7 Voltage, current, and resistance; 8 Digital logic levels: 3.3 V and 5 V; 9 Reading a schematic; 10 ESD and short-circuit safety; 11 A safe bench; 12 Multimeter and continuity; 13 USB-to-serial adapters; 14 Logic analysers and sampling; 15 Probes, clips, and grounding; 16 Soldering basics; 17 Board markings and datasheets; 18 Microcontrollers and SoCs; 19 Flash chips and packages; 20 Debug headers and test points; 21 Photographing and documenting a board.

Steps (bench and Mac): device types; a threat model for an IP camera with its app and cloud; interfaces listed; support lifetimes; OWASP IoT Top 10 and ETSI EN 303 645; voltage and logic levels measured; a schematic read; ESD and a safe bench; multimeter, serial adapter, logic analyser, probes, and soldering; the router's board photographed, chips identified from datasheets, and headers and test points found.

### Lesson 2 — Debug Interfaces and Flash (chapters 5, 6, 7)

Book sections: 1 How UART works; 2 Finding TX, RX, and GND; 3 Finding the baud rate; 4 Boot logs and console access; 5 Disabling or restricting the console; 6 What debug ports are for; 7 Finding JTAG and SWD pins; 8 OpenOCD; 9 Lock states and readout protection; 10 Debug fuses and lifecycle controls; 11 SPI and I2C buses; 12 Identifying a flash chip; 13 Reading flash with a clip and flashrom; 14 Secrets stored in flash; 15 Encryption and secure boot as defences.

Steps: UART explained; TX, RX, and GND found with a multimeter; baud rate measured with the logic analyser; the boot log read with `picocom`; console restriction as the fix; JTAG and SWD pins; OpenOCD identifying the ESP32; readout protection and fuses; SPI and I2C; the router's flash identified and read with a SOIC clip and `flashrom`; secrets in flash; encryption and secure boot.

### Lesson 3 — Firmware Extraction, Analysis, and Emulation (chapters 8, 9, 10)

Book sections: 1 Vendor update packages; 2 Backups from the device; 3 Serial and bootloader recovery; 4 Chip-off and its risks; 5 Verifying image hashes; 6 Signatures and entropy; 7 Extracting file systems; 8 Configuration and startup scripts; 9 Embedded secrets and keys; 10 Outdated components and SBOMs; 11 Comparing firmware versions; 12 Architecture and root file system; 13 QEMU user and system modes; 14 Firmadyne-style full emulation; 15 Network isolation; 16 Emulation gaps.

Steps: a vendor update file and a device backup; bootloader recovery; chip-off risks; hashes verified; binwalk on the router's image: signatures, entropy, file systems, startup scripts, a planted test key, old components, and two versions compared; an OpenWrt image emulated with QEMU in user and system mode, isolated, with its gaps noted.

### Lesson 4 — Protocols, Securing Devices, and a Project (chapters 11, 12, 13)

Book sections: 1 MQTT brokers, clients, and topics; 2 MQTT authentication, ACLs, and TLS; 3 Retained messages and wildcards; 4 CoAP methods and DTLS; 5 Capturing IoT traffic in the lab; 6 Zigbee and BLE in short; 7 Secure boot; 8 Signed updates; 9 Unique device identity and credentials; 10 Least-privilege services; 11 SBOMs and patch policy; 12 Secure decommissioning; 13 Labelling schemes and regulation; 14 Authorisation and scope; 15 Inventory of interfaces; 16 Firmware review; 17 Network services; 18 Prioritised findings; 19 Hardening and retest.

Steps: Mosquitto in Docker; MQTT topics, ACLs, TLS, retained messages, and wildcards; CoAP with DTLS; IoT traffic captured; Zigbee and BLE named; secure boot, signed updates, unique credentials, least privilege, SBOMs, decommissioning, and labelling; the project: the lab router assessed, findings prioritised, hardened, and retested.

## Promises Between Lessons

| Made in | Promise            | Kept in                          |
| ------- | ------------------ | -------------------------------- |
| 18      | Memory corruption  | 3                                |
| 2       | Firmware reversing | Reverse Engineering (17)         |
| 4       | BLE                | Wireless and Radio Security (15) |
