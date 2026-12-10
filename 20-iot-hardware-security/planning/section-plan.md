# IoT and Hardware Hacking — Lesson Plan

The 13 outline chapters contain 66 distinct topics, grouped into 4 book lessons. Planned on 2026-12-10 for author review.

**Book only:** English `en/book.md` and course lab materials. No slides, scripts, or Khmer at this stage.

**Scope:** Every hands-on exercise is limited to the isolated course lab, synthetic data, and authorized systems. Each lesson pairs observations with detection, mitigation, cleanup, and reporting.

## Lessons

| # | Lesson | Outline chapters | Topics |
|---:|---|---|---:|
| 1 | IoT Scope and Safe Bench Practice | 1–3 | 14 |
| 2 | Hardware Interfaces and Debug Controls | 4–6 | 14 |
| 3 | Firmware and Protocol Analysis | 7–10 | 21 |
| 4 | Device Hardening and Lab Assessment | 11–13 | 17 |

### Lesson 1 — IoT Scope and Safe Bench Practice

This lesson covers:
- **Chapter 1: The IoT Attack Surface** (5 topics): device lifecycle, trust boundaries and data flows, exposed interfaces, update and support lifetime, threat modeling — inventory and ownership.
- **Chapter 2: Electronics Basics for Hackers** (5 topics): voltage and current, digital logic levels, UART voltage compatibility, ESD and short-circuit safety, board power limits — safe bench setup.
- **Chapter 3: Hardware Lab Tools** (4 topics): multimeter and continuity, USB-to-serial adapter — logic analyzer sampling, probes and ground — adapter driver checks, safe tool storage.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 2 — Hardware Interfaces and Debug Controls

This lesson covers:
- **Chapter 4: Identifying Components** (4 topics): board markings and datasheets, MCU and flash packages, debug headers — test points — pinout confidence, photograph and document baseline.
- **Chapter 5: UART** (5 topics): TX/RX/GND identification — baud-rate observation, boot logs and console access, authentication exposure, firmware recovery risk, disable or restrict console.
- **Chapter 6: JTAG and SWD** (5 topics): debug-port purpose — pin discovery limits, device lock states, authorized connection, read-only identification, lifecycle/debug fuse controls.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 3 — Firmware and Protocol Analysis

This lesson covers:
- **Chapter 7: SPI and I2C Flash** (5 topics): bus roles and addressing, flash chip identification, read-only capture, contents and secrets risk — integrity hashes, encryption and secure boot.
- **Chapter 8: Extracting Firmware** (6 topics): vendor update packages, device backup methods, serial recovery, chip-off risk, chain of custody, verify image hash and source.
- **Chapter 9: Firmware Analysis With binwalk** (6 topics): file signatures and entropy, filesystem extraction concepts, firmware manifests, embedded secrets and keys, outdated component identification, false-positive triage.
- **Chapter 10: Emulating Firmware** (4 topics): architecture and root filesystem, QEMU user/system modes, network isolation — emulation gaps, simulated service behavior — document non-equivalence.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

### Lesson 4 — Device Hardening and Lab Assessment

This lesson covers:
- **Chapter 11: IoT Protocols: MQTT and CoAP** (6 topics): broker and client roles, topics and ACLs, authentication and TLS, retained messages, CoAP methods and DTLS, local traffic capture.
- **Chapter 12: Securing IoT Devices** (5 topics): secure boot — signed update pipeline, unique device identity, least-privilege services, SBOM and patch policy, decommissioning.
- **Chapter 13: Practical Project: Assess a Lab Router** (6 topics): device authorization and scope, inventory interfaces, inspect firmware safely, map network services, prioritize findings, hardening and retest.

Practice: perform only the corresponding bounded lab exercise, retain reproducible evidence, explain its significance, apply or propose a control, and clean up. The lesson stands alone; it repeats any prerequisite concepts it needs.

## Cross-Course Boundaries

| Topic | Full treatment |
|---|---|
| Foundational networking, operating systems, and scripting | Courses 02–07 |
| Detection, incident response, and remediation operations | Courses 22–30 |
| Course-specific deeper material | See the course README prerequisites and related courses |
