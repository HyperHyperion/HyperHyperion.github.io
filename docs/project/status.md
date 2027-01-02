# Port status

<div class="notice works">

**HyperHyperion can run MVS 3.8j.** The system starts, runs batch jobs and TSO users, and stops. You can get the [latest build](https://github.com/HyperHyperion/core/releases/tag/latest) for Linux, but it is not a stable release. Make a copy of your disk images before you use them.

To start, read [Running a machine](https://github.com/HyperHyperion/core/blob/main/docs/RUNNING.md).

</div>

## What works now

| Part | Status |
| --- | --- |
| Processor | Most instructions work in S/370, ESA/390 and z/Architecture. 134 of 160 Hyperion test scripts pass. |
| Channels | Work |
| Card readers, card punches, printers, consoles and 3270 terminals | Work |
| Disks | Work with normal and compressed disk images, and with shadow files |
| Configuration files | Hyperion, TOML, YAML and JSON files work |
| Operator commands and the emulator program | Most commands work. The program has a command line |
| Tapes and network devices | Planned |

## Stages

The port has seven stages. Each stage ends with a test that a guest program can pass.

| Stage | Contents | Complete when | Status |
| --- | --- | --- | --- |
| 1. Foundation | Storage, CPU loop, test runner, a few instructions | The `mhi` test of Hyperion passes | Complete |
| 2. Instructions | General, decimal and floating-point instructions, address translation, interrupts | The Hyperion tests for these instructions pass in all three architectures | Complete, except for some instructions |
| 3. First operating system | Channels, disk, console, card and printer, all configuration formats | MVS 3.8j starts and runs a batch job | Complete |
| 4. z/Architecture system | Control instructions, multiple CPUs, service processor | Linux on Z starts with two CPUs | **In progress** |
| 5. Tape and network | Tape images, CTC, LCS and OSA | Linux on Z uses the network and reads a tape | Planned |
| 6. Advanced facilities | Vector, cryptography, decimal floating point, virtualization, transactions | The remaining instruction tests of Hyperion pass | Planned |
| 7. Tools | Disk and tape utilities, shared disk, HTTP server, scripts | Images pass checks in both directions with the Hyperion tools | Planned |

Many instructions of stages 4 and 6, such as the vector, cryptography and decimal floating-point instructions, also work now.

Linux hosts come first, then Windows and macOS.
