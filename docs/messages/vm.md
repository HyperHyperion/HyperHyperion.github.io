# VM: VM/CP emulation

{{#include ../notices/messages.md}}

This page describes the VM/CP emulation messages for the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

#### <span id="HHCVM001I"></span> HHCVM001I \**panel_command*\* panel command issued by guest

Explanation
:   The guest operating system has issued a DIAGNOSE 8 instruction to perform the *panel_command* panel command to be carried out by the hercules panel command processor

System Action
:   The hercules panel command processor carries out the command, if possible.

Operator Action
:   None

Programmer Action
:   No action is requested if this behaviour is expected. If this behaviour poses a security concern, the *DIAG8CMD* configuration statement should either be omitted or specified with the *disabled* argument.

Module
:   vm.c

#### <span id="HHCVM002I"></span> HHCVM002I \**panel_command* command complete

Explanation
:   The *panel_command* panel command has been carried out by the panel command processor. Note that this message only appears if the guest issued diagnose 8 instruction specified that it didn't request the command response to be placed in a supplied buffer.

System Action
:   The system continues

Operator Action
:   None. This is an informational message

Programmer Action
:   None. This is an informational message

Module
:   vm.c

#### <span id="HHCVM003I"></span> HHCVM003I Host command processing disabled by configuration statement

Explanation
:   The guest operating system attempted using the DIAGNOSE 8 Instruction to carry out a panel command, but the system configuration disabled this feature (with the *DIAG8CMD* configuration statement)

System Action
:   The panel command is ignored.

Operator Action
:   None.

Programmer Action
:   If it is deemed necessary for the guest operating system to issue DIAGNOSE 8 commands to issue panel commands, the *DIAG8CMD* with the *enable* argument should be specified in the configuration file.

Module
:   vm.c

#### <span id="HHCCA004E"></span> HHCVM004E Host command processing not included in engine build

Explanation
:   The hercules engine has been built WITHOUT Diagnose 8 panel command facility support

System Action
:   The panel command is not issued. The system continues.

Operator Action
:   None

Programmer Action
:   If it is desired that DIAGNOSE 8 Instruction be carried out as panel commands, the facility should be included in the build process. Additionally, the *DIAG8CMD* configuration statement should be specified with the *enable* parameter.

Module
:   vm.c

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsvm.html">html/hercmsvm.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
