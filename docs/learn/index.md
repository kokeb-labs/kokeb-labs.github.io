---
title: Learn
description: Where to start learning Kokeb Labs, with a reading path for each kind of reader.
---

# Learn

Start here to learn how Kokeb Labs fits together, then follow the path that matches what you want to do.

## The system in one picture

Kokeb Labs builds the layers between a chip on a board and the people who look after a fleet of devices. Each layer
is its own project, and each one works without the layers above it.

<!-- figure: chip-to-cloud -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../diagrams/chip-to-cloud.dark.svg">
  <img src="../diagrams/chip-to-cloud.svg"
    alt="Layered map of Kokeb Labs: Nebula in the cloud; on a device, product firmware on kb-core, chip
    drivers and an MCU port, or Pulsar Linux with the Probe agent; boards carry the chips; beside them
    HIL stations, the tooling and process, and the robotics tools.">
</picture>
<!-- /figure -->

- **On a microcontroller**, your firmware talks to the chips through Kokeb Labs drivers. kb-core joins drivers to an
  RTOS and to the buses of your MCU, and an MCU port supplies those buses.
- **On a Linux computer**, Pulsar is the operating system, and Probe connects the device to Nebula, the cloud that
  keeps track of a fleet and sends it updates.
- **Underneath** are the open boards and the chips on them. **Beside** the stack are the tools and the rules every
  repository follows, the robotics tools, and the HIL stations where firmware runs on real boards.

[Walk through the layers](system.md){ .md-button .md-button--primary }
[Explore every project](explore.md){ .md-button }

## Pick a path

Each path is a short reading list in order. Every step says what you get from it.

=== "New here"

    You want to know what Kokeb Labs is and whether it is useful to you.

    <div class="kb-steps" markdown>

    1. **Read the home page.** [Home](../index.md) says what Kokeb Labs builds and why the drivers work on any MCU.
    2. **Walk the layers.** [How the system fits together](system.md) explains each layer in a few sentences, then
       follows one reading from a sensor to a console.
    3. **See what exists today.** [Explore the projects](explore.md) lets you filter every project by area and by
       how far along it is.
    4. **Learn the words.** The [glossary](glossary.md) explains the terms used across every site, such as port,
       handler, release candidate and H0.

    </div>

=== "Firmware"

    You write firmware for a microcontroller and want to talk to a chip.

    <div class="kb-steps" markdown>

    1. **Find your chip.** The [driver list](../projects.md#chip-drivers) has 24 drivers grouped by what they do.
    2. **Read one driver's quickstart.** Every driver site has the same pages. The
       [TMC9660 quickstart](https://kokeb-labs-drivers.github.io/driver-tmc9660/latest/quickstart/) is a good
       first one: it builds, runs a host example and explains the result.
    3. **Understand the port.** The [port contract](https://kokeb-labs-drivers.github.io/driver-tmc9660/latest/contract/)
       is the short list of functions you write for your bus. The [porting guide](https://kokeb-labs-drivers.github.io/driver-tmc9660/latest/porting/)
       walks through it for a new MCU.
    4. **Use a ready port.** The [ESP32 port](https://kokeb-labs-drivers.github.io/port-esp32/) and the
       [STM32 port](https://kokeb-labs-drivers.github.io/port-stm32/) supply the buses for kb-core, so with kb-core
       on those MCUs you write no port code at all.
    5. **Build a project with kb-core.** The [kb-core documentation](https://kokeb-labs-platform.github.io/kb-core/latest/)
       explains its parts, and the [configurator](https://kokeb-labs-platform.github.io/kb-core/latest/app/) builds
       a pinned starter project in your browser.

    </div>

=== "Hardware"

    You design boards or want to build on an open one.

    <div class="kb-steps" markdown>

    1. **See the boards.** [Open boards](../projects.md#open-boards) lists the first board, the parts library and the
       circuit-block library, and says how far each one is.
    2. **Read how a board is recorded.** [board-template](https://github.com/kokeb-labs/board-template) shows the
       record every board keeps: its needs, requirements, risks and the tests that verify them.
    3. **Match chips to drivers.** Each driver site has a hardware page with the pinout, wiring and bus frames, for
       example the [BMP581 hardware page](https://kokeb-labs-drivers.github.io/driver-bmp581/latest/hardware/).
    4. **Learn how boards get tested.** [HIL stations](system.md#hil-stations) explains how real boards are shared
       safely for testing.

    </div>

=== "Devices and fleets"

    You want to know how a connected device runs and how a fleet is looked after.

    <div class="kb-steps" markdown>

    1. **Read the platform layers.** [Pulsar, Probe and Nebula](system.md#pulsar-probe-and-nebula) explains what each
       one does and how they connect.
    2. **Follow a reading to the console.** The [walk-through](system.md#follow-one-reading) follows one measurement
       from the sensor to the screen that shows it.
    3. **Know what is public.** Pulsar, Probe and Nebula are private while they are prepared for release. The
       [platform organisation](https://github.com/kokeb-labs-platform) is where they will appear.

    </div>

=== "Robotics"

    You want to design, simulate or drive robots.

    <div class="kb-steps" markdown>

    1. **Read what the robotics tools do.** [Robotics](system.md#robotics) explains the path from a CAD model to a
       simulation and to a real arm.
    2. **Find the motion drivers.** The [motor and servo drivers](../projects.md#chip-drivers), such as DYNAMIXEL,
       TMC5160 and TMC9660, are public today.
    3. **Follow the work.** The [robotics organisation](https://github.com/kokeb-labs-robotics) is private while
       licences are settled, and its profile shows what is in progress.

    </div>

=== "Quality and regulated work"

    You need to know how the software is checked before you rely on it.

    <div class="kb-steps" markdown>

    1. **Read how we build.** [How we build](../principles.md) covers the checks on every pull request and the
       hardware validation levels.
    2. **Read how rules work.** The handbook's [how rules work](https://kokeb-labs.github.io/handbook/how-rules-work/)
       explains a rule's ID, level and the check that verifies it.
    3. **Read the assurance levels.** [Assurance levels](https://kokeb-labs.github.io/handbook/assurance-levels/)
       say what evidence each level needs.
    4. **Using a component in a medical device.** [IEC 62304](https://kokeb-labs.github.io/handbook/iec-62304/)
       explains what a manufacturer still has to do. A Kokeb Labs component is not a certified product.

    </div>

=== "Contributing"

    You want to ask for a driver or write one.

    <div class="kb-steps" markdown>

    1. **Ask for a chip.** [Request a driver](../contributing.md#request-a-driver) explains what a request needs.
    2. **Start a driver.** [driver-template](https://github.com/kokeb-labs/driver-template/blob/main/docs/template.md)
       makes a working driver repository in one command.
    3. **Use the shared checks.** The [ci-tools quickstart](https://kokeb-labs.github.io/ci-tools/latest/quickstart/)
       adds the same CI and documentation to your repository.
    4. **Follow the rules.** The [handbook](https://kokeb-labs.github.io/handbook/) lists every rule a
       pull request is checked against.

    </div>

## Every documentation site

Each project keeps its own documentation. [Documentation sites](docs.md) lists all of them with a filter, so you can
find the one for your chip or tool.
