# DI: dasdinit

{{#include ../notices/messages.md}}

This page describes the messages for the Hercules S/370, ESA/390, and z/Architecture emulator utility program `dasdinit`.

### Messages

#### <span id="HHCDI001I"></span> HHCDI001I DASD initialization successfully completed.

Meaning
:   The requested DASD volume has been successfully initialized and is ready for use.

Issued by
:   dasdinit.c, function main

#### <span id="HHCDI002I"></span> HHCDI002I DASD initialization unsuccessful

Meaning
:   Initialization of the requested DASD volume was not successful.

Action
:   Refer to preceding error messages to determine the cause.

Issued by
:   dasdinit.c, function main

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsdi.html">html/hercmsdi.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
