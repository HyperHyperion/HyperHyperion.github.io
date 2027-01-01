# TT: clock and timers

{{#include ../notices/messages.md}}

This page describes the TOD Clock and Timer Services messages for the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

#### <span id="HHCTT001W"></span> HHCTT001W Timer thread set priority *priority* failed: *error*

Meaning
:   An attempt to change the priority of the timer thread to *`priority`* failed. The error is described by *`error`*. The thread priority has not been changed. Hercules overall performance may be impaired as a result.

Action
:   If performance problems are noted, correct the error and restart Hercules.

Issued by
:   timer.c, function timer_update_thread

#### <span id="HHCTT002I"></span> HHCTT002I Timer thread started: tid=*threadid*, pid=*processid*, priority=*priority*

Meaning
:   The thread for timing functions has been started. Its thread id is *`threadid`*, its process id is *`processid`* and the thread priority is *`priority`*.

Issued by
:   timer.c, function timer_update_thread

#### <span id="HHCTT003I"></span> HHCTT003I Timer thread ended

Meaning
:   The thread for timing functions has ended.

Issued by
:   timer.c, function timer_update_thread

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmstt.html">html/hercmstt.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
