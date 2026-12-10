# IOT AND HARDWARE HACKING — TABLE OF CONTENTS

A course outline for the author’s review. Practical work is bounded to owned or explicitly authorized training labs.

**Before this course:** See the course README and complete its prerequisites. Every lab uses synthetic data and records defensive observations.

## Chapter 1: The IoT Attack Surface

1. device lifecycle
2. trust boundaries and data flows
3. exposed interfaces
4. update and support lifetime
5. threat modeling — inventory and ownership

## Chapter 2: Electronics Basics for Hackers

1. voltage and current
2. digital logic levels
3. UART voltage compatibility
4. ESD and short-circuit safety
5. board power limits — safe bench setup

## Chapter 3: Hardware Lab Tools

1. multimeter and continuity
2. USB-to-serial adapter — logic analyzer sampling
3. probes and ground — adapter driver checks
4. safe tool storage

## Chapter 4: Identifying Components

1. board markings and datasheets
2. MCU and flash packages
3. debug headers — test points — pinout confidence
4. photograph and document baseline

## Chapter 5: UART

1. TX/RX/GND identification — baud-rate observation
2. boot logs and console access
3. authentication exposure
4. firmware recovery risk
5. disable or restrict console

## Chapter 6: JTAG and SWD

1. debug-port purpose — pin discovery limits
2. device lock states
3. authorized connection
4. read-only identification
5. lifecycle/debug fuse controls

## Chapter 7: SPI and I2C Flash

1. bus roles and addressing
2. flash chip identification
3. read-only capture
4. contents and secrets risk — integrity hashes
5. encryption and secure boot

## Chapter 8: Extracting Firmware

1. vendor update packages
2. device backup methods
3. serial recovery
4. chip-off risk
5. chain of custody
6. verify image hash and source

## Chapter 9: Firmware Analysis With binwalk

1. file signatures and entropy
2. filesystem extraction concepts
3. firmware manifests
4. embedded secrets and keys
5. outdated component identification
6. false-positive triage

## Chapter 10: Emulating Firmware

1. architecture and root filesystem
2. QEMU user/system modes
3. network isolation — emulation gaps
4. simulated service behavior — document non-equivalence

## Chapter 11: IoT Protocols: MQTT and CoAP

1. broker and client roles
2. topics and ACLs
3. authentication and TLS
4. retained messages
5. CoAP methods and DTLS
6. local traffic capture

## Chapter 12: Securing IoT Devices

1. secure boot — signed update pipeline
2. unique device identity
3. least-privilege services
4. SBOM and patch policy
5. decommissioning

## Chapter 13: Practical Project: Assess a Lab Router

1. device authorization and scope
2. inventory interfaces
3. inspect firmware safely
4. map network services
5. prioritize findings
6. hardening and retest
