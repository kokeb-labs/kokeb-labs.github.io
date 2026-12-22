---
title: Explore the projects
description: Every Kokeb Labs project in one place, with a search and filters by area, status and bus.
hide:
  - toc
---

# Explore the projects

Every Kokeb Labs project in one place. Search for a chip or a word, or filter by area, by how far along a project is
and, for drivers, by bus.

Projects marked private are listed so you can see the whole system. Their repositories are private while they are
prepared for release, so they have no link yet.

<div class="kb-explorer" data-facets='[{"key":"area","label":"Area","values":[{"value":"drivers","label":"Drivers"},{"value":"platform","label":"Platform"},{"value":"tooling","label":"Tooling"},{"value":"boards","label":"Boards"},{"value":"hil","label":"HIL"},{"value":"robotics","label":"Robotics"}]},{"key":"status","label":"Status","values":[{"value":"public","label":"Public today"},{"value":"concept","label":"Concept"},{"value":"private","label":"Private for now"}]},{"key":"bus","label":"Bus","values":[{"value":"i2c","label":"I2C"},{"value":"spi","label":"SPI"},{"value":"uart","label":"UART"},{"value":"adc","label":"ADC"},{"value":"can","label":"CAN"}]}]' markdown>

<section class="kb-explorer__group" markdown>

### Chip drivers

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-ads7952/">driver-ads7952</a></p>
<p>TI ADS7950/51/52/53 12-bit 4/8/12/16-channel SPI ADCs</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Analog-to-digital converters. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-ads9324/">driver-ads9324</a></p>
<p>TI ADS9324 16-channel, 16-bit, 1 MSPS simultaneous-sampling SAR ADC with integrated PGA and SPI interface</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Analog-to-digital converters. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-as5047u/">driver-as5047u</a></p>
<p>Ams OSRAM AS5047U 14-bit magnetic rotary position sensor (SPI)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Position and motion sensing. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c bus:spi bus:uart">
<p><a href="https://kokeb-labs-drivers.github.io/driver-bno08x/">driver-bno08x</a></p>
<p>Hillcrest Labs / CEVA BNO08x family of 9-axis orientation sensors over SHTP, with I2C, SPI and UART-RVC transports</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Position and motion sensing. Bus: I2C, SPI, UART.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi bus:uart">
<p><a href="https://kokeb-labs-drivers.github.io/driver-tmc5160/">driver-tmc5160</a></p>
<p>Trinamic TMC5160 and TMC5160A stepper motor controller and driver with SPI and UART interfaces</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Motor and servo control. Bus: SPI, UART.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi bus:uart">
<p><a href="https://kokeb-labs-drivers.github.io/driver-tmc9660/">driver-tmc9660</a></p>
<p>TMC9660 servo controller and gate driver (bootloader, parameter mode and register mode over SPI or UART)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Motor and servo control. Bus: SPI, UART.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:uart">
<p><a href="https://kokeb-labs-drivers.github.io/driver-dynamixel/">driver-dynamixel</a></p>
<p>ROBOTIS DYNAMIXEL servos, protocols 1.0 and 2.0, over a half-duplex UART</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Motor and servo control. Bus: UART.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:can">
<p><a href="https://kokeb-labs-drivers.github.io/driver-canopen-client/">driver-canopen-client</a></p>
<p>CANopen client driver: NMT master, SDO, heartbeat, EMCY, PDO and a CiA 402 drive state machine over a CAN frame port</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Fieldbus and communication. Bus: CANopen.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c">
<p><a href="https://kokeb-labs-drivers.github.io/driver-se05x/">driver-se05x</a></p>
<p>NXP EdgeLock SE05x secure elements (SE050, SE051, SE052) over I2C with T=1: keys, signatures, ECDH, attestation, secure storage, certificates and SCP03, with an easy hardware root-of-trust facade</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Security. Bus: I2C.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-max22200/">driver-max22200</a></p>
<p>Analog Devices MAX22200 octal solenoid and motor driver (SPI)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Solenoid, valve and power. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-tle92466ed/">driver-tle92466ed</a></p>
<p>Infineon TLE92466ED six-channel low-side solenoid driver (SPI)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Solenoid, valve and power. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c">
<p><a href="https://kokeb-labs-drivers.github.io/driver-pf1550/">driver-pf1550</a></p>
<p>NXP PF1550 power management IC: single-cell Li-ion linear charger, three buck regulators and three LDOs, on I2C</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Solenoid, valve and power. Bus: I2C.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c">
<p><a href="https://kokeb-labs-drivers.github.io/driver-pcal9555/">driver-pcal9555</a></p>
<p>NXP PCA9555 and PCAL9555A 16-bit I2C GPIO expanders</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> GPIO, PWM and LEDs. Bus: I2C.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c">
<p><a href="https://kokeb-labs-drivers.github.io/driver-pca9685/">driver-pca9685</a></p>
<p>NXP PCA9685 16-channel 12-bit PWM controller (I2C)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> GPIO, PWM and LEDs. Bus: I2C.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:other">
<p><a href="https://kokeb-labs-drivers.github.io/driver-ws2812-rmt/">driver-ws2812-rmt</a></p>
<p>Single-wire addressable RGB and RGBW LEDs (WS2812, SK6812 and compatible) over a timed bit stream, with an ESP32 RMT port</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> GPIO, PWM and LEDs. Bus: PIO (ESP32 only).</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-at25040b/">driver-at25040b</a></p>
<p>Microchip AT25010B/020B/040B SPI serial EEPROMs</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Memory. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-isf15acp4/">driver-isf15acp4</a></p>
<p>NKK SmartDisplay OLED pushbuttons and displays (ISF15ACP4, ISC15ANP4, ISC01P) over SPI</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Display and buttons. Bus: SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c bus:spi">
<p><a href="https://kokeb-labs-drivers.github.io/driver-bmp581/">driver-bmp581</a></p>
<p>Bosch BMP581 barometric pressure and temperature sensor (I2C, SPI)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: I2C, SPI.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:adc">
<p><a href="https://kokeb-labs-drivers.github.io/driver-mcp9700/">driver-mcp9700</a></p>
<p>Microchip MCP9700, MCP9700A, MCP9701 and MCP9701A analog temperature sensors (ADC)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: ADC.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:adc">
<p><a href="https://kokeb-labs-drivers.github.io/driver-ntc-thermistor/">driver-ntc-thermistor</a></p>
<p>NTC thermistors on an ADC, any part: B-parameter, Steinhart-Hart and lookup tables</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: ADC.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c">
<p><a href="https://kokeb-labs-drivers.github.io/driver-sfm-flow-meter/">driver-sfm-flow-meter</a></p>
<p>Sensirion SFM family of I2C mass flow meters (SFM3000 to SFM6000D)</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: I2C.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:uart">
<p><a href="https://kokeb-labs-drivers.github.io/driver-alicat-basis2/">driver-alicat-basis2</a></p>
<p>Alicat BASIS 2 gas mass flow meters and controllers (B and BC series) over serial, with the ASCII protocol and Modbus RTU</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: UART, Modbus.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:uart">
<p><a href="https://kokeb-labs-drivers.github.io/driver-fdo2/">driver-fdo2</a></p>
<p>PyroScience FDO2 optical oxygen sensor modules on UART</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: UART.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public bus:i2c">
<p><a href="https://kokeb-labs-drivers.github.io/driver-tmp117/">driver-tmp117</a></p>
<p>Texas Instruments TMP117 high-accuracy digital temperature sensor (I2C) with alert output and EEPROM</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span> Temperature, pressure, flow and gas sensors. Bus: I2C.</p>
</div>
<div class="kb-explorer__item" data-tags="area:drivers status:public">
<p><a href="https://github.com/kokeb-labs-drivers/driver-requests">driver-requests</a></p>
<p>Ask for a driver, a port or a new MCU target, or report a datasheet erratum.</p>
<p><span class="kb-badge kb-badge--teal">Ready</span></p>
</div>
</div>

</section>

<section class="kb-explorer__group" markdown>

### MCU ports

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:platform status:public">
<p><a href="https://kokeb-labs-drivers.github.io/port-esp32/">port-esp32</a></p>
<p>kb-core&#x27;s bus, pin, timer and CAN contracts for ESP32 chips on ESP-IDF, so drivers run on an ESP32 with no port code of your own.</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:platform status:public">
<p><a href="https://kokeb-labs-drivers.github.io/port-stm32/">port-stm32</a></p>
<p>kb-core&#x27;s contracts for STM32 families, with notes on interrupts, waits and DMA.</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span></p>
</div>
</div>

</section>

<section class="kb-explorer__group" markdown>

### Platform

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:platform status:public">
<p><a href="https://kokeb-labs-platform.github.io/kb-core/latest/">kb-core</a></p>
<p>The firmware core: error model, RTOS wrappers, bus and pin contracts, DMA buffers and a handler for every driver. Includes a configurator that runs in the browser.</p>
<p><span class="kb-badge kb-badge--teal">Release candidate</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:platform status:private">
<p>Pulsar</p>
<p>An embedded Linux for devices that have to be secure and easy to update.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:platform status:private">
<p>Probe</p>
<p>The small agent that joins a Pulsar device to Nebula. On its way.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:platform status:private">
<p>Nebula</p>
<p>The fleet cloud: device identity, updates and a console to see it all.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
</div>

</section>

<section class="kb-explorer__group" markdown>

### Tooling and process

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:tooling status:public">
<p><a href="https://github.com/kokeb-labs/driver-template">driver-template</a></p>
<p>Start a chip driver or library in one command, with tests, a fuzzer, examples, documentation and CI ready.</p>
<p><span class="kb-badge kb-badge--teal">Ready</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:tooling status:public">
<p><a href="https://kokeb-labs.github.io/ci-tools/">ci-tools</a></p>
<p>The shared CI and documentation platform: C++ checks, MISRA analysis, firmware builds, docs sites and releases.</p>
<p><span class="kb-badge kb-badge--teal">Ready</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:tooling status:public">
<p><a href="https://kokeb-labs.github.io/handbook/">handbook</a></p>
<p>Every rule for code, tests, docs, Git, CI and coding agents, with the check that verifies it.</p>
<p><span class="kb-badge kb-badge--teal">Ready</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:tooling status:public">
<p><a href="https://kokeb-labs.github.io/espidf-tools/">espidf-tools</a></p>
<p>Build, flash and monitor every app of a multi-app ESP-IDF project, the same way locally and in CI.</p>
<p><span class="kb-badge kb-badge--teal">Ready</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:tooling area:boards status:public">
<p><a href="https://github.com/kokeb-labs/board-template">board-template</a></p>
<p>Start a board with its record, requirements trace and checks ready.</p>
<p><span class="kb-badge kb-badge--amber">Version 0</span></p>
</div>
</div>

</section>

<section class="kb-explorer__group" markdown>

### Open boards

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:boards status:concept">
<p><a href="https://github.com/kokeb-labs-boards/board-bmp581-breakout">board-bmp581-breakout</a></p>
<p>The first open board: a breakout for the BMP581 pressure sensor, built around driver-bmp581.</p>
<p><span class="kb-badge kb-badge--amber">Concept</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:boards status:concept">
<p><a href="https://github.com/kokeb-labs-boards/kokeb-libs">kokeb-libs</a></p>
<p>KiCad symbols, footprints and 3D models, each with a review status and a datasheet reference.</p>
<p><span class="kb-badge kb-badge--amber">Concept</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:boards status:concept">
<p><a href="https://github.com/kokeb-labs-boards/kokeb-blocks">kokeb-blocks</a></p>
<p>Reusable circuit blocks that boards are assembled from: power, interfaces and sensor front ends.</p>
<p><span class="kb-badge kb-badge--amber">Concept</span></p>
</div>
</div>

</section>

<section class="kb-explorer__group" markdown>

### HIL stations

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:hil status:private">
<p>Stations</p>
<p>The software that runs a bench of real boards, for people and agents alike.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:hil status:private">
<p>HIL Deck</p>
<p>The app for people: every station and board at a glance, on the desktop or in a browser.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:hil status:private">
<p>Depot</p>
<p>The reviewed catalogue of tools a station may use.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:hil status:private">
<p>Pusher</p>
<p>A small helper that presses a board&#x27;s buttons on command.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
</div>

</section>

<section class="kb-explorer__group" markdown>

### Robotics

<div class="kb-explorer__list">
<div class="kb-explorer__item" data-tags="area:robotics status:private">
<p>Studios</p>
<p>Desktop apps to prepare robots for simulation and drive them, real or simulated.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:robotics status:private">
<p>CAD to simulation</p>
<p>Turn a robot designed in CAD into a model a simulator can run.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:robotics status:private">
<p>Eskista</p>
<p>The Kokeb Labs humanoid robot family, in design.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
<div class="kb-explorer__item" data-tags="area:robotics status:private">
<p>Robot assets</p>
<p>Versioned robot models that the apps share.</p>
<p><span class="kb-badge kb-badge--amber">Private for now</span></p>
</div>
</div>

</section>

</div>

Words used here, such as release candidate and port, are explained in the [glossary](glossary.md).
