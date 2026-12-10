# IOT AND HARDWARE HACKING — TABLE OF CONTENTS

Opening up devices the reader owns: the IoT attack surface, electronics and bench safety, tools, identifying components, UART, JTAG and SWD, SPI and I2C flash, extracting and analysing firmware, emulation, MQTT and CoAP, and how to build secure IoT products.

**Before this course:** Binary Exploitation.

## Chapter 1: The IoT Attack Surface

1. What counts as IoT
2. Device, cloud, and app: trust boundaries and data flows
3. Exposed interfaces: radio, network, debug ports, USB
4. Update and support lifetimes
5. Threat modelling a device
6. OWASP IoT Top 10 and ETSI EN 303 645
7. Device lifecycle
8. Inventory and ownership

## Chapter 2: Electronics Basics for Hackers

1. Voltage, current, and resistance
2. Digital logic levels: 3.3 V and 5 V
3. Reading a schematic
4. ESD and short-circuit safety
5. A safe bench
6. UART voltage compatibility
7. Board power limits

## Chapter 3: Hardware Lab Tools

1. Multimeter and continuity
2. USB-to-serial adapters
3. Logic analysers and sampling
4. Probes, clips, and grounding
5. Soldering basics
6. Adapter driver checks
7. Safe tool storage

## Chapter 4: Identifying Components

1. Board markings and datasheets
2. Microcontrollers and SoCs
3. Flash chips and packages
4. Debug headers and test points
5. Photographing and documenting a board
6. Pinout confidence

## Chapter 5: UART

1. How UART works
2. Finding TX, RX, and GND
3. Finding the baud rate
4. Boot logs and console access
5. Disabling or restricting the console
6. Authentication exposure on consoles
7. Firmware recovery risk

## Chapter 6: JTAG and SWD

1. What debug ports are for
2. Finding JTAG and SWD pins
3. OpenOCD
4. Lock states and readout protection
5. Debug fuses and lifecycle controls
6. Pin discovery limits
7. Authorised connection
8. Read-only identification

## Chapter 7: SPI and I2C Flash

1. SPI and I2C buses
2. Identifying a flash chip
3. Reading flash with a clip and flashrom
4. Secrets stored in flash
5. Encryption and secure boot as defences
6. Read-only capture
7. Integrity hashes

## Chapter 8: Extracting Firmware

1. Vendor update packages
2. Backups from the device
3. Serial and bootloader recovery
4. Chip-off and its risks
5. Verifying image hashes
6. Chain of custody
7. Verifying the image source

## Chapter 9: Firmware Analysis With binwalk

1. Signatures and entropy
2. Extracting file systems
3. Configuration and startup scripts
4. Embedded secrets and keys
5. Outdated components and SBOMs
6. Comparing firmware versions
7. Firmware manifests
8. False-positive triage

## Chapter 10: Emulating Firmware

1. Architecture and root file system
2. QEMU user and system modes
3. Firmadyne-style full emulation
4. Network isolation
5. Emulation gaps
6. Simulated service behaviour
7. Documenting non-equivalence

## Chapter 11: IoT Protocols: MQTT and CoAP

1. MQTT brokers, clients, and topics
2. MQTT authentication, ACLs, and TLS
3. Retained messages and wildcards
4. CoAP methods and DTLS
5. Capturing IoT traffic in the lab
6. Zigbee and BLE in short

## Chapter 12: Securing IoT Devices

1. Secure boot
2. Signed updates
3. Unique device identity and credentials
4. Least-privilege services
5. SBOMs and patch policy
6. Secure decommissioning
7. Labelling schemes and regulation

## Chapter 13: Practical Project: Assess a Lab Router

1. Authorisation and scope
2. Inventory of interfaces
3. Firmware review
4. Network services
5. Prioritised findings
6. Hardening and retest
