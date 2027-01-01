# PU: card punch

{{#include ../notices/messages.md}}

This page describes the card punch emulation messages for the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

#### <span id="HHCPU001E"></span> HHCPU001E File name missing or invalid

Meaning
:   The file name specified for punched output is invalid, or no file name is given.

Action
:   Correct the error and retry the operation.

Issued by
:   cardpch.c, function cardpch_init_handler

#### <span id="HHCPU002E"></span> HHCPU002E Invalid argument: *argument*

Meaning
:   An invalid argument, *`argument`*, was specified for the card punch. Valid arguments are `ascii`, `ebcdic`, and `crlf`.

Action
:   Correct the invalid argument and retry the operation.

Issued by
:   cardpch.c, function cardpch_init_handler

#### <span id="HHCPU003E"></span> HHCPU003E Error opening file *filename*: *error*

Meaning
:   The file named *`filename`* could not be opened for output of card punch data. The error is described by *`error`*.

Action
:   Correct the error and retry the operation.

Issued by
:   cardpch.c, function cardpch_execute_ccw

#### <span id="HHCPU004E"></span> HHCPU004E Error writing to *filename*: *error*

Meaning
:   The file named *`filename`* encountered an error while writing card punch data. The error is described by *`error`*.

Action
:   Correct the error and retry the operation.

Issued by
:   cardpch.c, function write_buffer

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmspu.html">html/hercmspu.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
