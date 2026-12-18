---
title: Glossary
description: The words used across Kokeb Labs sites, each explained in a sentence or two, with a filter.
---

# Glossary

The words used across the Kokeb Labs sites, each explained in a sentence or two. Type a word to filter the list.

<div class="kb-filter" data-label="Filter the glossary" data-placeholder="a word, such as port" markdown>

Assurance level
:   How much checking and evidence a repository commits to: standard, high or safety. Each level includes the one
    below it. Drivers are built at high. See [how we build](../principles.md#assurance-levels).

Board
:   A printed circuit board that carries the chips. Kokeb Labs boards are designed in KiCad and keep a record from
    what they need to do down to their test results.

Bus
:   The wires a microcontroller uses to talk to a chip. The common ones here are I2C, SPI and UART; an ADC reads a
    voltage, and CAN joins devices on a shared cable.

CANopen
:   A protocol that runs on a CAN bus, used by motor drives and industrial devices. `driver-canopen-client` speaks it.

CI gate
:   The one required check on every pull request. It passes only when every other check for that repository has
    passed.

Concept
:   The earliest stage of a board or library: the record and its checks exist, but nothing has been built or
    verified.

Configurator
:   The kb-core page that runs in your browser: pick an MCU, an RTOS and chip drivers, and download a pinned project.
    It also works offline. [Open the configurator](https://kokeb-labs-platform.github.io/kb-core/latest/app/).

DMA
:   Direct memory access: hardware that moves data between a bus and memory without the processor copying each byte.
    kb-core manages DMA buffers so drivers can use it safely.

Driver
:   The code that knows one chip: its registers, timing and conversions. A Kokeb Labs driver never calls a vendor SDK,
    so it runs on any MCU.

Eskista
:   The Kokeb Labs humanoid robot family. It is in design.

Fuzzing
:   A test that feeds a driver corrupted and random chip replies to make sure it fails safely instead of crashing.

H0, H1 and H2
:   Hardware validation levels. H0: tested only against a model of the chip. H1: run on a defined bench with the logs
    kept. H2: signed off by a hardware engineer. Every driver is at H0 today. See
    [hardware validation levels](../principles.md#hardware-validation-levels).

Handbook
:   The book of rules every repository follows, each with an ID, a level and the check that verifies it.
    [Read the handbook](https://kokeb-labs.github.io/handbook/).

Handler
:   The kb-core part that owns one driver in a running product: it starts the chip, reads it on a schedule, shares
    the latest value and marks it faulted if it keeps failing.

HIL
:   Hardware in the loop: testing firmware on real boards instead of a model. A HIL station is the small computer that
    powers, resets and watches those boards.

Host test
:   A test that runs on a laptop or a CI server instead of a microcontroller, against a model of the chip.

kb-core
:   The firmware core Kokeb Labs microcontroller products are built on: error model, RTOS wrappers, bus contracts,
    DMA buffers and handlers. [Read the kb-core documentation](https://kokeb-labs-platform.github.io/kb-core/latest/).

Lease
:   On a HIL station, the right to use one board alone until you release it or it expires.

MCU
:   Microcontroller unit: the small processor on a board that runs the firmware, such as an ESP32 or an STM32.

MISRA C++:2023
:   A set of C++ rules for software where a bug can hurt. Every Kokeb Labs pull request is checked against it.

Model of the chip
:   Code that behaves like the real chip, written from its datasheet, so a driver can be tested without hardware.

Nebula
:   The Kokeb Labs fleet cloud: device identity, updates and a console. Private for now.

Port
:   The code that knows your MCU. It gives a driver a few small functions for its bus: start the bus, move bytes,
    wait. The ESP32 and STM32 ports are ready-made.

Port contract
:   The list of functions a port must supply. The compiler checks it, so a missing or wrong function is a build
    error instead of a crash on the bench.

Probe
:   The small agent that joins a Pulsar device to Nebula. Private for now.

Pulsar
:   The Kokeb Labs embedded Linux for devices that have to be secure and easy to update. Private for now.

Release candidate
:   A version tagged before its release, such as `v0.1.0-rc.1`. It has passed every check, and it becomes the release
    once it has been checked on real hardware.

Result
:   What every driver call returns: the value, or an error code that says what went wrong. Drivers never throw
    exceptions.

RTOS
:   Real-time operating system: a small scheduler that runs several tasks on a microcontroller. kb-core works with
    FreeRTOS, ThreadX or no RTOS.

SBOM
:   Software bill of materials: the list of everything a release contains, shipped with every release.

SDK
:   The software kit a chip vendor supplies for its MCUs. Ports use it; drivers never do.

Station
:   See HIL.

Template
:   A repository you copy to start a new one. `driver-template` and `board-template` give you a working repository in
    one command.

</div>
