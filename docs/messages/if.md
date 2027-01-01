# IF: hercifc

{{#include ../notices/messages.md}}

This page describes the messages for the Hercules S/370, ESA/390, and z/Architecture emulator utility program `hercifc`.

### Messages

#### <span id="HHCIF001E"></span> HHCIF001E *programname*: Must be called from within Hercules.

Meaning
:   This program can only be called from Hercules itself, and may not be executed from the command line. The program was executed using the name *`programname`*.

Action
:   Don't do that.

Issued by
:   hercifc.c, function main

#### <span id="HHCIF002E"></span> HHCIF002E *programname*: Cannot obtain socket: *error*

Meaning
:   An attempt to obtain a socket for controlling the destination interface failed. The error is described by *`error`*. The program was executed using the name *`programname`*.

Action
:   Correct the error and retry the operation.

Issued by
:   hercifc.c, function main

#### <span id="HHCIF003E"></span> HHCIF003E *programname*: I/O error on read: *error*

Meaning
:   An attempt to read a request from Hercules failed. The error is described by *`error`*. The program was executed using the name *`programname`*.

Action
:   Correct the error and retry the operation.

Issued by
:   hercifc.c, function main

#### <span id="HHCIF004W"></span> HHCIF004W *programname*: Unknown request: *request*.

Meaning
:   The request from Hercules was invalid. The request code was *`request`*. The request has been ignored. The program was executed using the name *`programname`*.

Action
:   Make sure that the `hercifc` program is the same version as the running copy of Hercules. If so, this is an internal error. Report it.

Issued by
:   hercifc.c, function main

#### <span id="HHCIF005E"></span> HHCIF005E *programname*: ioctl error doing *operation* on *interface*: *error*

Meaning
:   An attempt to perform an ioctl operation, *`operation`*, on interface *`interface`* failed. The error is described by *`error`*. The program was executed using the name *`programname`*.

Action
:   Correct the error and retry the operation.

Issued by
:   hercifc.c, function main

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](if.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsif.html">html/hercmsif.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
