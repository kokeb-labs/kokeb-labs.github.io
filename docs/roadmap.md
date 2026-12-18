---
description: What Kokeb Labs has done, what is in progress and what comes next, with no dates.
---

# Roadmap

This is where things stand, in order. We don't publish dates: a step moves to done when its evidence exists.

<div class="kb-steps" markdown>

1. **Foundations** <span class="kb-badge kb-badge--teal">Done</span>
   The organisations and their settings as code, `ci-tools` v1, `espidf-tools` v1, `driver-template`, the handbook,
   the documentation platform and this portal.
2. **Chip drivers** <span class="kb-badge kb-badge--teal">24 release candidates</span>
   24 public drivers, each at a release candidate with host tests, a fuzzer, MISRA C++:2023 checks, an ESP32 example
   and a documentation site, in the [kokeb-labs-drivers](https://github.com/kokeb-labs-drivers) organisation. The
   [driver request pipeline](contributing.md#request-a-driver) decides which chip comes next.
3. **kb-core and MCU ports** <span class="kb-badge kb-badge--teal">Public release candidates</span>
   [kb-core](https://kokeb-labs-platform.github.io/kb-core/latest/) is public, with its browser configurator, and
   the [ESP32](https://kokeb-labs-drivers.github.io/port-esp32/) and
   [STM32](https://kokeb-labs-drivers.github.io/port-stm32/) ports are public release candidates. APIs may still
   change before 0.1.0. Drivers stay usable without them.
4. **Hardware validation** <span class="kb-badge kb-badge--amber">Next</span>
   Every driver is at level H0 today. A driver moves to H1 when a defined bench rig has run its example with the logs
   kept, and to H2 when a hardware engineer signs off. A release candidate that passes the bench is tagged again, on
   the same commit, as its release. The HIL stations are being built for this step: benches of real boards that
   people and agents share safely.
5. **Open boards** <span class="kb-badge kb-badge--amber">Started</span>
   Open KiCad boards built around the drivers, in the
   [kokeb-labs-boards](https://github.com/kokeb-labs-boards) organisation, each traced from its needs to its
   test results. `board-template`, the parts library and the circuit-block library exist; the first board, a BMP581
   breakout, is at concept stage and nothing has been built or verified yet.
6. **Connected devices** <span class="kb-badge kb-badge--amber">In development</span>
   Pulsar, an embedded Linux for devices that have to be secure and easy to update; Nebula, the fleet cloud; and
   Probe, the agent that joins the two. They are private while they are prepared for release.
7. **Robotics** <span class="kb-badge kb-badge--amber">In development</span>
   Tools to take a robot from CAD to simulation and to drive real and simulated arms, and Eskista, our humanoid robot
   family, in design. Private while licences are settled.
8. **A place to learn** <span class="kb-badge kb-badge--amber">Started</span>
   [Learning paths](learn/index.md), a walk through the whole system and a searchable list of every project and
   documentation site, on this portal.

</div>

## Language standard

Drivers target C++20 today. The standard will move up under the [stated policy](principles.md#language-standard)
when every compiler we ship for supports it and the checks are ready for it, not on a date.

## Follow along

- **Releases:** watch a repository on GitHub (Watch, Custom, Releases).
- **Discussions:** questions and ideas in the [kokeb-labs discussions](https://github.com/kokeb-labs/.github/discussions)
  and the [drivers discussions](https://github.com/kokeb-labs-drivers/.github/discussions).
- **Driver requests** shape step 2: [ask for a chip](contributing.md#request-a-driver).
- **New to Kokeb Labs?** [Start learning](learn/index.md).
