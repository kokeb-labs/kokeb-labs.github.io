---
title: How the system fits together
description: Each Kokeb Labs layer explained in a few sentences, then one reading followed from a sensor to a console.
---

# How the system fits together

Each layer of Kokeb Labs in a few sentences, from the chip up, then one reading followed through all of them.

<!-- figure: chip-to-cloud -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../diagrams/chip-to-cloud.dark.svg">
  <img src="../diagrams/chip-to-cloud.svg"
    alt="Layered map of Kokeb Labs: Nebula in the cloud; on a device, product firmware on kb-core, chip
    drivers and an MCU port, or Pulsar Linux with the Probe agent; boards carry the chips; beside them
    HIL stations, the tooling and process, and the robotics tools.">
</picture>
<!-- /figure -->

The rule that holds the layers together: **each layer knows only the one below it, through a small, written
contract.** A driver knows its chip but not your MCU. A port knows your MCU but not the chip. That is why each layer
can be tested on its own, and why you can use one layer without the others.

## The layers, from the chip up

### Boards and chips

A board carries the chips: sensors, motor controllers, memories, power parts. Kokeb Labs designs open boards in
KiCad and keeps a record for each one, from what it has to do down to the tests that show it does. The first board, a
breakout for the BMP581 pressure sensor, is at concept stage.
[Open boards](../projects.md#open-boards) <span class="kb-badge kb-badge--amber">Concept</span>

### MCU ports

A port is the part that knows your microcontroller. It supplies a few small functions for each bus: start the bus,
move bytes, wait. The ESP32 and STM32 ports supply kb-core's bus and pin contracts, so with kb-core on those MCUs you
write no port code. Without kb-core, or on any other MCU, you write the few functions yourself, and the compiler
checks them.
[ESP32 port](https://kokeb-labs-drivers.github.io/port-esp32/) ·
[STM32 port](https://kokeb-labs-drivers.github.io/port-stm32/) <span class="kb-badge kb-badge--teal">Release candidates</span>

### Chip drivers

A driver is the part that knows one chip: its registers, its timing and its quirks. It never calls a vendor SDK, so
the same driver runs on any MCU and on your laptop, where its tests run against a model of the chip written from the
datasheet. Every call returns a value or an error code.
[24 drivers](../projects.md#chip-drivers) <span class="kb-badge kb-badge--teal">Release candidates</span>

### kb-core

kb-core is the firmware core that joins drivers into a product. It gives every part one error model, wraps the RTOS
(FreeRTOS, ThreadX or none), describes buses and pins as contracts, manages DMA buffers, and runs each driver through
a handler that starts it, schedules it and reports its state. You pick an MCU, an RTOS and drivers, and only what you
pick is built.
[kb-core documentation](https://kokeb-labs-platform.github.io/kb-core/latest/) ·
[Configurator](https://kokeb-labs-platform.github.io/kb-core/latest/app/) <span class="kb-badge kb-badge--teal">Release candidate</span>

### Your firmware

Your application sits on top. It asks kb-core or a driver for a value and decides what to do with it: show it, log
it, act on it or send it on. You can skip kb-core and call drivers directly; both ways are supported.

### Pulsar, Probe and Nebula

Some products also have a Linux computer, for a screen, a network connection or heavier work. **Pulsar** is the
embedded Linux for those computers, built to be secure and easy to update. **Probe** is the small agent on a Pulsar
device that joins it to **Nebula**, the cloud that keeps each device's identity, sends updates and shows the fleet in
a console. All three are private while they are prepared for release.
[Platform organisation](https://github.com/kokeb-labs-platform) <span class="kb-badge kb-badge--amber">Private for now</span>

## Beside the stack

### Tooling and process

Every repository starts from a template and runs the same checks: a build, host tests, a fuzzer, MISRA C++:2023
analysis, a strict documentation build and signed releases. The handbook says what each rule is and which check
enforces it.
[Tooling and process](../projects.md#tooling-and-process) · [How we build](../principles.md)

### HIL stations

HIL means hardware in the loop. A HIL station is a small computer wired to real boards that can power, reset, read
and watch them. People and AI agents lease a board, flash and test firmware on it within that board's limits, and the
station keeps a record of every action. HIL is how a driver moves from H0, tested on a model, to H1, run on a real
board.
[HIL organisation](https://github.com/kokeb-labs-hil) <span class="kb-badge kb-badge--amber">Private for now</span>

### Robotics

The robotics tools take a robot from CAD to a simulation that behaves, get it ready for training, and drive real and
simulated arms from one app. Eskista, the Kokeb Labs humanoid robot family, is in design. Nothing in robotics has been
verified on real hardware yet.
[Robotics organisation](https://github.com/kokeb-labs-robotics) <span class="kb-badge kb-badge--amber">Private for now</span>

## Follow one reading { #follow-one-reading }

One pressure reading, from the sensor to a person looking at a console. Step through it, or pick a layer on the left
to jump to it. Steps 1 to 5 use public projects you can run today; steps 6 to 8 describe projects that are private for
now.

<div class="kb-walk" markdown>

<ol class="kb-stack" id="reading-stack" aria-label="Layers the reading passes through, top to bottom">
  <li data-layer="nebula" data-tone="slate"><span><b>Nebula</b> <small>cloud and console</small></span></li>
  <li data-layer="probe" data-tone="slate"><span><b>Probe</b> <small>device agent</small></span></li>
  <li data-layer="pulsar" data-tone="slate"><span><b>Pulsar</b> <small>Linux computer</small></span></li>
  <li class="kb-stack__gap" aria-hidden="true"><span>link between the two computers</span></li>
  <li data-layer="firmware" data-tone="teal"><span><b>Your firmware</b> <small>application</small></span></li>
  <li data-layer="core" data-tone="brand"><span><b>kb-core</b> <small>handler and RTOS</small></span></li>
  <li data-layer="driver" data-tone="brand"><span><b>driver-bmp581</b> <small>chip driver</small></span></li>
  <li data-layer="port" data-tone="teal"><span><b>ESP32 port</b> <small>I2C bus</small></span></li>
  <li data-layer="board" data-tone="slate"><span><b>BMP581</b> <small>pressure sensor on the board</small></span></li>
</ol>

<div class="kb-tour" data-stack="reading-stack" markdown>

<div class="kb-tour__step" data-layer="board" markdown>
**The sensor measures**

The BMP581 on the board measures air pressure and keeps the result in its own registers, waiting to be read. The
board's wiring decides which bus and which address reach it.
</div>

<div class="kb-tour__step" data-layer="port" markdown>
**The port moves the bytes**

The driver asks the port for one I2C transfer: write the register address, read the bytes back. The ESP32 port runs
that transfer on the ESP32's I2C hardware and returns the bytes, or says the bus failed.
</div>

<div class="kb-tour__step" data-layer="driver" markdown>
**The driver reads the measurement**

driver-bmp581 checks that the transfer worked and returns the measurement: pressure in steps of 1/64 pascal, and
temperature. If something went wrong it returns an error code instead, such as `Bus` for a failed transfer or `NoData`
before the first conversion. It never throws and never allocates memory.
</div>

<div class="kb-tour__step" data-layer="core" markdown>
**kb-core looks after the sensor**

A kb-core handler owns the driver. At boot it started the chip: reset it, checked its ID, wrote the configuration
and read it back. Now it samples on a schedule, keeps the latest reading in pascals for any task to read, and counts
errors, so a sensor that keeps failing is marked faulted instead of being ignored.
</div>

<div class="kb-tour__step" data-layer="firmware" markdown>
**Your firmware decides**

Your application takes the reading and decides what it means: a value to show, a limit to check, a log entry. In a
product with only a microcontroller, the reading's journey ends here.
</div>

<div class="kb-tour__step" data-layer="pulsar" markdown>
**The Linux computer receives it** <span class="kb-badge kb-badge--amber">Private for now</span>

In a product that also has a Linux computer, the microcontroller sends the reading over a link between the two, a
serial line or CAN for example. The computer runs Pulsar, and an application on it collects the reading.
</div>

<div class="kb-tour__step" data-layer="probe" markdown>
**Probe connects the device** <span class="kb-badge kb-badge--amber">Private for now</span>

Probe, the agent on the Pulsar device, joins the device to Nebula. It proves which device it is, reports how the
device is doing, and fetches updates when Nebula has one.
</div>

<div class="kb-tour__step" data-layer="nebula" markdown>
**Nebula shows the fleet** <span class="kb-badge kb-badge--amber">Private for now</span>

Nebula keeps the identity of every device in the fleet and shows them in a console. When a fix is ready, the update
goes back down the same path: from Nebula through Probe to the device.
</div>

</div>

</div>

## What you can use today

| Layer | Public today | Where to start |
| --- | --- | --- |
| Chip drivers | Yes, 24 release candidates | [Driver list](../projects.md#chip-drivers) |
| MCU ports | Yes, ESP32 and STM32 release candidates | [ESP32 port](https://kokeb-labs-drivers.github.io/port-esp32/) |
| kb-core | Yes, release candidate | [kb-core documentation](https://kokeb-labs-platform.github.io/kb-core/latest/) |
| Tooling and process | Yes | [Tooling and process](../projects.md#tooling-and-process) |
| Open boards | Concept stage | [Open boards](../projects.md#open-boards) |
| Pulsar, Probe and Nebula | Private for now | [Platform organisation](https://github.com/kokeb-labs-platform) |
| HIL stations | Private for now | [HIL organisation](https://github.com/kokeb-labs-hil) |
| Robotics tools | Private for now | [Robotics organisation](https://github.com/kokeb-labs-robotics) |

Words on this page, such as port, handler and H0, are explained in the [glossary](glossary.md).
