# DG: external GUI

{{#include ../notices/messages.md}}

This page describes the DYNGUI.DLL messages for the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

> |                                                                                    |
> |------------------------------------------------------------------------------------|
> | [` HHCDG001I dyngui.dll - `*`name`*` - version `*`vers`*` initiated `](#HHCDG001I) |
> | [` HHCDG002I dyngui.dll terminated `](#HHCDG002I)                                  |
> | [` HHCDG003S select failed on input stream: `*`errmsg`*` `](#HHCDG003S)            |
> | [` HHCDG004S read failed on input stream: `*`errmsg`*` `](#HHCDG004S)              |
> | [` HHCDG005E Device query buffer overflow! (device=`*`xxxx`*`) `](#HHCDG005E)      |
> | [` HHCDG006S malloc pszInputBuff failed: `*`errmsg`*` `](#HHCDG006S)               |
> | [` HHCDG007S malloc pszCommandBuff failed: `*`errmsg`*` `](#HHCDG007S)             |

------------------------------------------------------------------------

#### <span id="HHCDG001I"></span> **HHCDG001I dyngui.dll -** *name* **- version** *vers* **initiated**

Meaning
:   The dyngui loadable module was successfully loaded and initiated.

Action
:   None. This message is informational only.

  

#### <span id="HHCDG002I"></span> **HHCDG002I dyngui.dll terminated**

Meaning
:   The dyngui loadable module was successfully terminated.

Action
:   None. This message is informational only.

  

#### <span id="HHCDG003S"></span> **HHCDG003S select failed on input stream:** *errmsg* 

Meaning
:   The socket select function call failed on the input stream. *`errmsg`*  describes the exact error.

Action
:   None; this is a fatal error; the system is immediately terminated.

  

#### <span id="HHCDG004S"></span> **HHCDG004S read failed on input stream:** *errmsg* 

Meaning
:   An unrecoverable i/o error occurred while reading from the input stream. *`errmsg`*  describes the exact error.

Action
:   None; this is a fatal error; the system is immediately terminated.

  

#### <span id="HHCDG005E"></span> **HHCDG005E Device query buffer overflow! (device=***xxxx***)**

Meaning
:   The device query buffer is not large enough to hold all of the information returned by the device handler. *`xxxx`*  is the device whose information was being queried at the time the error occurred.

Action
:   The system attempts to continue functioning, but unpredictable results may occur (i.e. the system could crash). You should report this error to the Hercules developers immediately so that they can build you a new dyngui.dll with a larger device query buffer. Since the dyngui.dll is an unloadable module however, you will need to restart Hercules in order to begin using the newly fixed version of dyngui.dll.

  

#### <span id="HHCDG006S"></span> **HHCDG006S malloc pszInputBuff failed:** *errmsg* 

Meaning
:   There was not enough virtual memory on the host system to satisfy the malloc request for the input stream buffer. *`errmsg`*  describes the exact error.

Action
:   None; this is a fatal error; the system is immediately terminated. You should increase the size of your host system's virtual memory allocation so that there is enough for Hercules to run, or else decrease the amount of memory that Hercules needs in order to run (e.g. decrease your `MAINSIZE` value).

  

#### <span id="HHCDG007S"></span> **HHCDG007S malloc pszCommandBuff failed:** *errmsg* 

Meaning
:   There was not enough virtual memory on the host system to satisfy the malloc request for the command processing buffer. *`errmsg`*  describes the exact error.

Action
:   None; this is a fatal error; the system is immediately terminated. You should increase the size of your host system's virtual memory allocation so that there is enough for Hercules to run, or else decrease the amount of memory that Hercules needs in order to run (e.g. decrease your `MAINSIZE` value).

  

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsdg.html">html/hercmsdg.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
