# Differences from Hyperion

<div class="notice planned">

**This page describes the plan.** See [Port status](status.md) for what works now.

</div>

## What stays the same

- HyperHyperion will read the Hyperion configuration file without changes.
- The console commands will have the same names and operands.
- Disk and tape images will have the same formats. You will be able to use one image with the two emulators.
- The emulated architectures will be S/370, ESA/390 and z/Architecture.

## What changes

| Topic | Hyperion | HyperHyperion |
| --- | --- | --- |
| Language | C | Rust |
| Configuration | One format | [Four formats](configuration-formats.md) |
| Device modules | Loaded when the emulator runs | Compiled into the program |
| Host systems | Windows, Linux, macOS, FreeBSD, Solaris | Linux first, then Windows and macOS |

HyperHyperion will not have the [dynamic loader](../hyperion/dynamic-loader.md) of Hyperion.
