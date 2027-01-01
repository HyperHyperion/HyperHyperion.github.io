# Port status

<div class="notice works">

**HyperHyperion cannot run an operating system yet.** There is no emulator program to start or download. The parts that work are libraries and a tool that runs the Hyperion test scripts.

</div>

## What works now

| Part | Status |
| --- | --- |
| Processor | Most instructions work in S/370, ESA/390 and z/Architecture. 134 of 160 Hyperion test scripts pass. |
| Channels | Work |
| Card readers, card punches, printers, consoles and 3270 terminals | Work |
| Disks | In progress |
| Configuration files, console commands and the emulator program | Planned |
| Tapes and network devices | Planned |

## Stages

The port has seven stages. Each stage ends with a test that a guest program can pass.

| Stage | Contents | Complete when | Status |
| --- | --- | --- | --- |
| 1. Foundation | Storage, CPU loop, test runner, a few instructions | The `mhi` test of Hyperion passes | Complete |
| 2. Instructions | General, decimal and floating-point instructions, address translation, interrupts | The Hyperion tests for these instructions pass in all three architectures | Complete, except for some instructions |
| 3. First operating system | Channels, disk, console, card and printer, all configuration formats | MVS 3.8j starts and runs a batch job | **In progress** |
| 4. z/Architecture system | Control instructions, multiple CPUs, service processor | Linux on Z starts with two CPUs | Planned |
| 5. Tape and network | Tape images, CTC, LCS and OSA | Linux on Z uses the network and reads a tape | Planned |
| 6. Advanced facilities | Vector, cryptography, decimal floating point, virtualization, transactions | The remaining instruction tests of Hyperion pass | Planned |
| 7. Tools | Disk and tape utilities, shared disk, HTTP server, scripts | Images pass checks in both directions with the Hyperion tools | Planned |

Many instructions of stages 4 and 6, such as the vector, cryptography and decimal floating-point instructions, also work now.

Linux hosts come first, then Windows and macOS.
