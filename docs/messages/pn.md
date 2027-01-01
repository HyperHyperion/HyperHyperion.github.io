# PN: control panel

{{#include ../notices/messages.md}}

This page describes the control panel messages for the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

#### <span id="HHCPN001I"></span> HHCPN001I Control panel thread started: tid=*threadid*, pid=*processid*

Meaning
:   The control panel thread has been started. Its thread id is *`threadid`*, and its process id is *`processid`*.

Issued by
:   panel.c, function panel_display

#### <span id="HHCPN002S"></span> HHCPN002S Cannot obtain keyboard buffer: *error*

Meaning
:   An attempt to obtain memory for the keyboard buffer, used to hold operator input, failed. The error is described by *`error`*.

Action
:   Correct the error and restart Hercules.

Issued by
:   panel.c, function panel_display

#### <span id="HHCPN003S"></span> HHCPN003S Cannot obtain message buffer: *error*

Meaning
:   An attempt to obtain memory for the message buffer, used to hold operator output, failed. The error is described by *`error`*.

Action
:   Correct the error and restart Hercules.

Issued by
:   panel.c, function panel_display

#### <span id="HHCPN004E"></span> HHCPN004E select: *error*

Meaning
:   An error was encountered while waiting for input from the console. The error is described by *`error`*.

Action
:   Correct the error and retry the operation.

Issued by
:   panel.c, function panel_display

#### <span id="HHCPN005E"></span> HHCPN005E keyboard read: *error*

Meaning
:   An error was encountered while attempting to read keyboard input. The error is described by *`error`*.

Action
:   Correct the error and retry the operation.

Issued by
:   panel.c, function panel_display

#### <span id="HHCPN006E"></span> HHCPN006E message pipe read: *error*

Meaning
:   An error was encountered while attempting to read from the pipe used to communicate to the control panel thread from the rest of Hercules. The error is described by *`error`*.

Action
:   Correct the error and retry the operation.

Issued by
:   panel.c, function panel_display

#### <span id="HHCPN007E"></span> HHCPN007E RC file *filename* open failed: *error*

Meaning
:   The RC file containing commands to be executed at Hercules startup, named *`filename`*, could not be opened. The error is described by *`error`*.

Action
:   Correct the error and restart Hercules, if necessary. The commands contained in the file may be issued manually.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN008I"></span> HHCPN008I RC file processing thread started using file *filename*

Meaning
:   Processing of the commands contained in the file named *`filename`* has begun.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN009E"></span> HHCPN009E RC file buffer malloc failed: *error*

Meaning
:   An attempt to obtain storage for the buffer for commands being read from the startup command file failed. The error is described by *`error`*.

Action
:   Correct the error and restart Hercules, if needed. The commands contained in the file may be issued manually.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN010W"></span> HHCPN010W Ignoring invalid RC file pause statement: *argument*

Meaning
:   The argument, *`argument`*, on the pause statement in the startup command file is invalid. It must be a number between 0.001 and 999.0. Processing will continue without any pause.

Action
:   Correct the invalid argument and restart Hercules, if desired.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN011I"></span> HHCPN011I Pausing RC file processing for *delay* seconds...

Meaning
:   Processing of the startup command file is being delayed for *`delay`* seconds because of a `pause` statement in the file.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN012I"></span> HHCPN012I Resuming RC file processing...

Meaning
:   Processing of the startup command file has resumed at the expiration of the delay interval.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN013I"></span> HHCPN013I EOF reached on RC file. Processing complete.

Meaning
:   The end of the startup command file has been reached, and processing of the file is complete.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN014E"></span> HHCPN014E I/O error reading RC file: *error*

Meaning
:   An error was encountered while reading a command from the startup command file. The error is described by *`error`*. Any remaining commands in the file will not be processed.

Action
:   Correct the error and restart Hercules, if desired. Any unprocessed commands may be issued manually.

Issued by
:   panel.c, function process_rc_file

#### <span id="HHCPN052E"></span> HHCPN052E Target CPU *nnnn* type *cputype* does not allow ipl

Meaning
:   An ipl command was issued but the target CPU *`nnnn`* is a processor engine of type *`cputype`* which does not support the initial program load procedure.

Action
:   Use the cpu command to set the target CPU to a processor of type CP, IFL, or ICF, then re-issue the ipl command.

Issued by
:   hsccmd.c, function ipl_cmd2

#### <span id="HHCPN180E"></span> HHCPN180E 'sh' commands are disabled

Meaning
:   The 'sh' (shell) command has been purposely disabled via a SHCMDOPT configuration file statement. Shell commands entered via the Hercules hardware console will not be processed.

Action
:   Remove or modify the SHCMDOPT configuration file statement and restart Hercules.

Issued by
:   hsccmd.c, function sh_cmd

#### <span id="HHCPN181E"></span> HHCPN181E Device number *s:CCUU* not found

Meaning
:   The device number *`CCUU`* on Logical Channel Subsystem *`s`* was not found in the configuration.

Action
:   Reissue the command with an existing device number.

Issued by
:   hsccmd.c, Multiple functions

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmspn.html">html/hercmspn.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
