"""The whole Kokeb Labs system on one page: from a chip on a board up to the fleet cloud, with what surrounds it.

Reads: Top to bottom, from the cloud down to the hardware. Solid arrows run or call something; dashed arrows carry
data. In the cloud, Nebula looks after a fleet of devices. A device can hold two kinds of computer. On a
microcontroller, your product firmware calls kb-core, kb-core calls the chip drivers, and a driver reaches its chip
only through the hooks of an MCU port. On a Linux computer, Pulsar is the operating system and Probe, the small
device agent, runs on it and exchanges updates and reports with Nebula. Both kinds of computer sit on boards, and
the chips are on those boards. On the right, beside this path: the tooling and process start, check and release
every repository, the robotics tools design, simulate and drive robots, and HIL stations test firmware on real
boards. Dashed cards are private while they mature, or early.
"""

from kokeb_mkdocs_theme.figkit import Fig


def build(_data):
    f = Fig(
        "chip-to-cloud",
        "Kokeb Labs from the chip to the cloud",
        alt="Layered map of Kokeb Labs: Nebula in the cloud; on a device, product firmware on kb-core, chip drivers "
        "and an MCU port, or Pulsar Linux with the Probe agent; boards carry the chips; beside them HIL stations, "
        "the tooling and process, and the robotics tools.",
        width=1200,
        kicker="Kokeb Labs",
        subtitle="Read from the top. Solid arrows run or call, dashed arrows carry data.",
        profile="overview",
        palette=2,
        legend=[("brand", "Kokeb Labs"), ("teal", "yours to write"), ("slate", "hardware"), ("~solid", "runs or calls"),
                ("~dashed", "carries data")],
    )
    W = f.body_w
    side, gap = 300, 40
    M = W - side - gap
    nx = M + gap
    row = 60
    col_gap = 32
    lw = (M - col_gap) * 0.56
    rw = M - col_gap - lw
    rx = lw + col_gap

    # The cloud, above the Linux computer that talks to it.
    cin = f.region_inner_top(0)
    neb = f.card(rx + 16, cin, rw - 32, "Nebula", ["the fleet cloud: device identity, updates, a console"],
                 tone="brand", dashed=True, tag="private")
    f.region(rx, 0, rw, neb.b + 16, "In the cloud", tone="slate")

    # The device: two kinds of computer.
    din = f.region_inner_top(0)
    fw = f.card(16, din, lw - 32, "Your product firmware", ["the application of one device"], tone="teal",
                accent=True)
    core = f.card(16, fw.b + row, lw - 32, "kb-core", ["errors, RTOS, bus contracts, DMA, handlers; public release "
                                                      "candidate"], tone="brand", accent=True)
    drv = f.card(16, core.b + row, lw - 32, "Chip drivers", ["one C++20 library per chip, no SDK calls"],
                 tone="brand", accent=True)
    port = f.card(16, drv.b + row, lw - 32, "MCU port", ["bus, pin and timer hooks for ESP32, STM32 or yours"],
                  tone="teal", accent=True)
    lin_top = neb.b + 16 + row
    lin = f.region_inner_top(lin_top)
    probe = f.card(rx + 16, lin, rw - 32, "Probe", ["the device agent; on its way"], tone="brand", dashed=True,
                   tag="early")
    pulsar = f.card(rx + 16, probe.b + row, rw - 32, "Pulsar", ["embedded Linux: signed boot, A/B updates"],
                    tone="brand", dashed=True, tag="private")
    bottom = max(port.b, pulsar.b) + 16
    f.region(0, 0, lw, bottom, "Microcontroller", tone="slate")
    f.region(rx, lin_top, rw, bottom - lin_top, "Linux computer", tone="slate")

    # The hardware.
    hw_y = bottom + row
    board = f.card(0, hw_y, M, "Boards and chips", ["Kokeb boards, or yours: the MCU, the Linux module and the "
                                                    "chips they talk to"], tone="slate", accent=True)

    f.connect(fw, core, "bottom", "top", label="calls")
    f.connect(core, drv, "bottom", "top", label="calls")
    f.connect(drv, port, "bottom", "top", label="through its hooks")
    f.connect(port, board, "bottom", "top", at=0.5, bt=(lw / 2) / M, label="bus transfers")
    f.connect(probe, pulsar, "bottom", "top", label="runs on")
    f.connect(pulsar, board, "bottom", "top", at=0.5, bt=(rx + rw / 2) / M, label="runs on")
    f.connect(probe, neb, "top", "bottom", at=0.72, bt=0.72, dashed=True, label="reports, receives updates")

    # Beside the path.
    tools = f.card(nx, 0, side, "Tooling and process",
                   ["templates start a repository, ci-tools checks and releases it, the handbook holds the rules"],
                   tone="brand", accent=True)
    robo = f.card(nx, tools.b + 24, side, "Robotics tools", ["design, simulate and drive robots"], tone="brand",
                  dashed=True, tag="private")
    hil = f.card(nx, robo.b + 24, side, "HIL stations", ["flash and test firmware on real boards, for people and "
                                                         "agents"], tone="brand", dashed=True, tag="private")
    by = board.y + board.h / 2
    f.edge([(nx + side / 2, hil.b + 4), (nx + side / 2, by), (M + 4, by)], label="test on")
    return f
