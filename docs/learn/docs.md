---
title: Documentation sites
description: Every Kokeb Labs documentation site in one table, with a filter by name and by area.
---

# Documentation sites

Every project keeps its own documentation site. This table lists all 32 of them; type a chip, a tool or a word
to filter it.

Every driver site has the same pages, so once you know one you know them all: a quickstart, installation, the
platforms it runs on, the chip's hardware and bus, the port contract, an API guide and reference, examples,
troubleshooting and testing. The driver sites and kb-core keep a version of the documentation for each release; pick
it from the version menu at the top of the site.

<div class="kb-filter" data-column="Area" data-label="Filter the sites" data-placeholder="a chip, a tool, a word" markdown>

| Site | What it covers | Area |
| --- | --- | --- |
| [Kokeb Labs portal](https://kokeb-labs.github.io/) | This site: what Kokeb Labs is, the projects, how we build and the roadmap | Start here |
| [Handbook](https://kokeb-labs.github.io/handbook/) | Every rule with the check that verifies it, assurance levels, evidence and IEC 62304 use | Tooling |
| [ci-tools](https://kokeb-labs.github.io/ci-tools/) | The shared workflows, the documentation platform and its figure kit | Tooling |
| [espidf-tools](https://kokeb-labs.github.io/espidf-tools/) | Building, flashing and monitoring multi-app ESP-IDF projects | Tooling |
| [kb-core](https://kokeb-labs-platform.github.io/kb-core/latest/) | The firmware core: parts, handlers, port SDK, assurance and design records | Platform |
| [kb-core configurator](https://kokeb-labs-platform.github.io/kb-core/latest/app/) | Pick an MCU, an RTOS and drivers, and download a pinned project | Platform |
| [port-esp32](https://kokeb-labs-drivers.github.io/port-esp32/) | kb-core contracts on ESP32 chips: peripherals, DMA, thread safety and targets | Platform |
| [port-stm32](https://kokeb-labs-drivers.github.io/port-stm32/) | kb-core contracts on STM32 families: peripherals, DMA, interrupts and waits | Platform |
| [driver-ads7952](https://kokeb-labs-drivers.github.io/driver-ads7952/) | TI ADS7950/51/52/53 12-bit 4/8/12/16-channel SPI ADCs. Bus: SPI | Drivers |
| [driver-ads9324](https://kokeb-labs-drivers.github.io/driver-ads9324/) | TI ADS9324 16-channel, 16-bit, 1 MSPS simultaneous-sampling SAR ADC with integrated PGA and SPI interface. Bus: SPI | Drivers |
| [driver-as5047u](https://kokeb-labs-drivers.github.io/driver-as5047u/) | Ams OSRAM AS5047U 14-bit magnetic rotary position sensor (SPI). Bus: SPI | Drivers |
| [driver-bno08x](https://kokeb-labs-drivers.github.io/driver-bno08x/) | Hillcrest Labs / CEVA BNO08x family of 9-axis orientation sensors over SHTP, with I2C, SPI and UART-RVC transports. Bus: I2C, SPI, UART | Drivers |
| [driver-tmc5160](https://kokeb-labs-drivers.github.io/driver-tmc5160/) | Trinamic TMC5160 and TMC5160A stepper motor controller and driver with SPI and UART interfaces. Bus: SPI, UART | Drivers |
| [driver-tmc9660](https://kokeb-labs-drivers.github.io/driver-tmc9660/) | TMC9660 servo controller and gate driver (bootloader, parameter mode and register mode over SPI or UART). Bus: SPI, UART | Drivers |
| [driver-dynamixel](https://kokeb-labs-drivers.github.io/driver-dynamixel/) | ROBOTIS DYNAMIXEL servos, protocols 1.0 and 2.0, over a half-duplex UART. Bus: UART | Drivers |
| [driver-canopen-client](https://kokeb-labs-drivers.github.io/driver-canopen-client/) | CANopen client driver: NMT master, SDO, heartbeat, EMCY, PDO and a CiA 402 drive state machine over a CAN frame port. Bus: CANopen | Drivers |
| [driver-se05x](https://kokeb-labs-drivers.github.io/driver-se05x/) | NXP EdgeLock SE05x secure elements (SE050, SE051, SE052) over I2C with T=1: keys, signatures, ECDH, attestation, secure storage, certificates and SCP03, with an easy hardware root-of-trust facade. Bus: I2C | Drivers |
| [driver-max22200](https://kokeb-labs-drivers.github.io/driver-max22200/) | Analog Devices MAX22200 octal solenoid and motor driver (SPI). Bus: SPI | Drivers |
| [driver-tle92466ed](https://kokeb-labs-drivers.github.io/driver-tle92466ed/) | Infineon TLE92466ED six-channel low-side solenoid driver (SPI). Bus: SPI | Drivers |
| [driver-pf1550](https://kokeb-labs-drivers.github.io/driver-pf1550/) | NXP PF1550 power management IC: single-cell Li-ion linear charger, three buck regulators and three LDOs, on I2C. Bus: I2C | Drivers |
| [driver-pcal9555](https://kokeb-labs-drivers.github.io/driver-pcal9555/) | NXP PCA9555 and PCAL9555A 16-bit I2C GPIO expanders. Bus: I2C | Drivers |
| [driver-pca9685](https://kokeb-labs-drivers.github.io/driver-pca9685/) | NXP PCA9685 16-channel 12-bit PWM controller (I2C). Bus: I2C | Drivers |
| [driver-ws2812-rmt](https://kokeb-labs-drivers.github.io/driver-ws2812-rmt/) | Single-wire addressable RGB and RGBW LEDs (WS2812, SK6812 and compatible) over a timed bit stream, with an ESP32 RMT port. Bus: PIO (ESP32 only) | Drivers |
| [driver-at25040b](https://kokeb-labs-drivers.github.io/driver-at25040b/) | Microchip AT25010B/020B/040B SPI serial EEPROMs. Bus: SPI | Drivers |
| [driver-isf15acp4](https://kokeb-labs-drivers.github.io/driver-isf15acp4/) | NKK SmartDisplay OLED pushbuttons and displays (ISF15ACP4, ISC15ANP4, ISC01P) over SPI. Bus: SPI | Drivers |
| [driver-bmp581](https://kokeb-labs-drivers.github.io/driver-bmp581/) | Bosch BMP581 barometric pressure and temperature sensor (I2C, SPI). Bus: I2C, SPI | Drivers |
| [driver-mcp9700](https://kokeb-labs-drivers.github.io/driver-mcp9700/) | Microchip MCP9700, MCP9700A, MCP9701 and MCP9701A analog temperature sensors (ADC). Bus: ADC | Drivers |
| [driver-ntc-thermistor](https://kokeb-labs-drivers.github.io/driver-ntc-thermistor/) | NTC thermistors on an ADC, any part: B-parameter, Steinhart-Hart and lookup tables. Bus: ADC | Drivers |
| [driver-sfm-flow-meter](https://kokeb-labs-drivers.github.io/driver-sfm-flow-meter/) | Sensirion SFM family of I2C mass flow meters (SFM3000 to SFM6000D). Bus: I2C | Drivers |
| [driver-alicat-basis2](https://kokeb-labs-drivers.github.io/driver-alicat-basis2/) | Alicat BASIS 2 gas mass flow meters and controllers (B and BC series) over serial, with the ASCII protocol and Modbus RTU. Bus: UART, Modbus | Drivers |
| [driver-fdo2](https://kokeb-labs-drivers.github.io/driver-fdo2/) | PyroScience FDO2 optical oxygen sensor modules on UART. Bus: UART | Drivers |
| [driver-tmp117](https://kokeb-labs-drivers.github.io/driver-tmp117/) | Texas Instruments TMP117 high-accuracy digital temperature sensor (I2C) with alert output and EEPROM. Bus: I2C | Drivers |

</div>

Repositories without a documentation site, such as the templates and the boards, explain themselves in their README.
[Explore the projects](explore.md) lists every one.
