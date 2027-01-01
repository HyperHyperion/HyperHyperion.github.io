# DN: diagnose

{{#include ../notices/messages.md}}

This page describes the messages issued by the Diagnose instruction of the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

#### <span id="HHCDN001I"></span> HHCDN001I Diagnose 0x308 called: System is re-ipled

Meaning
:   The operating system has requested a program-controlled re-IPL by means of the Diagnose X'308' instruction.

Action
:   The system re-IPLs itself.

Issued by
:   diagnose.c, function stop_cpus_and_ipl

#### <span id="HHCDN002I"></span> HHCDN002I Checking cpu *n*

Meaning
:   The program-controlled re-IPL feature is checking whether processor *`n`* has entered the stopped state.

Action
:   None.

Issued by
:   diagnose.c, function stop_cpus_and_ipl

#### <span id="HHCDN003I"></span> HHCDN003I Waiting 1 second for cpu's to stop...

Meaning
:   The program-controlled re-IPL feature has determined that the requested IPL cannot proceed because one or more processors are still running.

Action
:   The system waits 1 second then tries again.

Issued by
:   diagnose.c, function stop_cpus_and_ipl

#### <span id="HHCDN004E"></span> HHCDN004E Error starting thread in diagnose 0x308: *reason*

Meaning
:   The operating system has requested a program-controlled re-IPL by means of the Diagnose X'308' instruction, but the system was unable to start a new thread for the reason indicated.

Action
:   The program-controlled re-IPL fails.

Issued by
:   diagnose.c, function diagnose_call

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsdn.html">html/hercmsdn.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
