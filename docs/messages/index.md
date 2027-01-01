# System messages

{{#include ../notices/messages.md}}

This page describes the system messages for the Hercules S/370, ESA/390, and z/Architecture emulator.

### Message format

All Hercules-issued messages are of the form: `HHC`*`mmnnns text`* where:

`HHC`
:   is the message prefix for Hercules. All Hercules messages will have this prefix.

*`mm`*
:   specifies the function that issued the message, from the following list:

    [`CA`](ca.md)
    :   Communication Adapter emulation

    [`CF`](cf.md)
    :   Configuration file processing

    [`CP`](cp.md)
    :   CPU emulation

    [`CT`](ct.md)
    :   Channel-to-channel adapter emulation

    [`CU`](cu.md)
    :   CCKD utility

    [`DA`](da.md)
    :   DASD emulation (both CKD and FBA)

    [`DC`](dc.md)
    :   `dasdcopy`

    [`DG`](dg.md)
    :   `dyngui.dll`

    [`DI`](di.md)
    :   `dasdinit`

    [`DL`](dl.md)
    :   `dasdload`

    [`DS`](ds.md)
    :   `dasdisup`

    [`DT`](dt.md)
    :   `dasdcat`

    [`DU`](du.md)
    :   DASD utilities common functions

    [`HD`](hd.md)
    :   Hercules Dynamic Loader

    [`HE`](he.md)
    :   `hetinit`

    [`HG`](hg.md)
    :   `hetget`

    [`HM`](hm.md)
    :   `hetmap`

    [`HT`](ht.md)
    :   HTTP server

    [`HU`](hu.md)
    :   `hetupd`

    [`IF`](if.md)
    :   `hercifc` (Network interface configuration handler)

    [`IN`](in.md)
    :   Hercules initialization

    [`LC`](lc.md)
    :   LCS emulation

    [`LG`](lg.md)
    :   System Log functions

    [`PN`](pn.md)
    :   Hercules control panel command messages

    [`PR`](pr.md)
    :   Printer emulation

    [`PU`](pu.md)
    :   Card punch emulation

    [`RD`](rd.md)
    :   Card reader emulation

    [`SD`](sd.md)
    :   Socket devices common functions

    [`TA`](ta.md)
    :   Tape device emulation

    [`TC`](tc.md)
    :   `tapecopy`

    [`TE`](te.md)
    :   1052 and 3270 terminal emulation

    [`TM`](tm.md)
    :   `tapemap`

    [`TS`](ts.md)
    :   `tapesplt`

    [`TT`](tt.md)
    :   TOD Clock and Timer Services

    [`TU`](tu.md)
    :   TUN/TAP driver support

    [`VM`](vm.md)
    :   VM/CP emulation facility

*`nnn`*
:   Specific message number, assigned more or less sequentially.

*`s`*
:   Message severity:

    `S`
    :   Severe error. Causes immediate termination of Hercules.

    `E`
    :   Error. The function being requested did not execute correctly, but Hercules should continue running.

    `W`
    :   Warning. Not necessarily an error, but something to take note of and possibly correct.

    `I`
    :   Information. General messages that do not require any further action.

    `A`
    :   Action. You need to do something.

*`text`*
:   Message text.

You may look up any message by following the link from the function identifier in the above list.

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](../guide/install-and-operate.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsg.html">html/hercmsg.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
