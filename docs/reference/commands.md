# Console commands

{{#include ../notices/stage-3.md}}

This page lists the console commands with the help text that Hyperion shows for `help command`.

## `!message`

SCP priority command

```text
To enter a system control program (i.e. guest operating system)
priority command on the Hercules console, simply prefix the command
with an '!' exclamation point.
```

## `#`

Silent comment

## `$locate`

Display sysblk, regs or hostinfo

Shortest form: `$loc`

## `$runtest`

Start the test if test mode is active

```text
Issue 'restart' command and then wait for all processors to load a
disabled wait PSW. This is a scripting only command and is only valid
when test mode is active. Test mode can only be activated by specifying
the '-t' command line switch when Hercules is started. Runtest supports
a single optional argument being the expected test duration in seconds.
If not specified then a default value is used. If the test runs longer
than the expected time an error message is issued and the test aborts.
```

## `$test`

Your custom command (\*DANGEROUS!\*)

```text
Performs whatever test function *YOU* specifically coded it to do.

                  * * * *  WARNING!  * * * *

DO NOT RUN THIS COMMAND UNLESS *YOU* SPECIFICALLY CODED THE FUNCTION
THAT THIS COMMAND INVOKES! Unless you wrote it yourself you probably
don't know it does. It could perform any function at all from crashing
Hercules to launching a nuclear strike. You have been warned!
```

## `$zapcmd`

Enable/disable command (\*CAREFUL!\*)

Shortest form: `$zap`

```text
Format:

    $zapcmd  cmdname  CFG|NOCFG|CMD|NOCMD

For normal non-Debug production release builds, use the sequence:

    msglvl   VERBOSE      (optional)
    msglvl   DEBUG        (optional)
    cmdlvl   DEBUG        (*required!*) (because not DEBUG build,
    $zapcmd  cmdname  CMD                and $zapcmd is SYSDEBUG)

In other words, the $zapcmd is itself a 'debug' level command, and
thus in order to use it, the debug cmdlvl must be set first (which
is the default for Debug builds but not normal production builds).
Note: it is possible to disable the $zapcmd itself so BE CAREFUL!
```

## `*`

Loud comment

## `.reply`

SCP reply

```text
To reply to a system control program (i.e. guest operating system)
prompt that gets issued to the Hercules console, simply prefix the
reply with a '.' period.
```

## `?`

alias for help

## `\reply`

SCP suppressed reply

```text
To reply to a system control program (i.e. guest operating system)
prompt that gets issued to the Hercules console without echoing it
to the console (such as when entering a password), simply prefix the
reply with a '\' backslash.
```

## `abs`

Display or alter absolute storage

```text
Format: "abs addr[.len]" or "abs addr[-addr2]" to display up to 64K
of absolute storage, or "abs addr=value" to alter up to 32 bytes of
absolute storage, where 'value' is either a string of up to 32 pairs of
hex digits, or a string of up to 32 characters enclosed within single or
double quotes.
```

## `aea`

Display AEA tables

## `aia`

Display AIA fields

## `alrf`

Command deprecated. Use facility command instead

## `ar`

Display access registers

## `archlvl`

Set or Query current Architecture Mode

```text
Format: ARCHLVL  S/370 | ESA/390 | z/ARCH

Entering the command without arguments displays the current architecture
mode. Entering the command with an argument sets the architecture mode.
To enable/disable/query facilities please use the new FACILITY command.
```

## `archmode`

Deprecated. Use the archlvl command instead

## `asn_and_lx_reuse`

Command deprecated. Use facility command instead

## `attach`

Configure device

```text
Format: "attach devn type [arg...]
```

## `auto_scsi_mount`

Command deprecated - Use "SCSIMOUNT"

```text
This command is deprecated. Use "scsimount" instead.
```

## `autoinit`

Display/Set auto-create-empty-tape-file option

```text
Format: "AUTOINIT  [ ON | OFF ]"

The AUTOINIT option controls whether emulated tape drive device files
will be automatically created or not when it is discovered they do not
yet exist.

When AUTOINIT is ON (the default), a devinit command specifying a file
that does not yet exist causes the tape driver to automatically create
an unlabeled tape volume consisting of just two tapemarks whenever it
discovered the specified file does not exist.

When AUTOINIT is OFF, a devinit command instead fails with an expected
"file not found" error if the specified tape file does not exist.

Entering the command without any arguments displays the current setting.
```

## `automount`

Display/Update allowable tape automount directories

```text
Format: "automount  { add <dir> | del <dir> | list }"

Adds or deletes entries from the list of allowable/unallowable tape
automount directories, or lists all currently defined list entries,
if any.

The format of the <dir> directory operand for add/del operations is
identical to that as described in the documentation for the AUTOMOUNT
configuration file statement (i.e. prefix with '+' or '-' as needed).

The automount feature is appropriately enabled or disabled for all
tape devices as needed depending on the updated empty/non-empty list
state.
```

## `b`

Set breakpoint

```text
Format:

     "b addr-addr   [asid]"
     "b addr:addr   [asid]"
     "b addr.length [asid]"

Sets the instruction address or address range where you wish to halt
execution.  This command is synonymous with the "s+" command.
```

## `b+`

(Synonym for 'b')

## `b-`

Delete breakpoint

## `b?`

Query breakpoint

## `bear`

Display or set BEAR register

```text
Format: "bear [address]" where 'address' is value the BEAR register
should be set to. Enter the command without any operand to just display
the current value of the BEAR register.
```

## `cachestats`

Cache stats command

## `cckd`

Compressed CKD command

```text
The cckd command is used to display current cckd processing options
or statistics or to set new cckd processing options:

 cckd  help         Display cckd help
 cckd  stats        Display current cckd statistics
 cckd  opts         Display current cckd options
 cckd  opt=val,...  Set cckd option. Multiple options may be specified.
                    Each option must be separated from the next with a
                    single comma and no intervening blanks. The list of
                    supported cckd options are:

  comp=n        Override compression                  (-1,0,1,2)
  compparm=n    Override compression parm             (-1 ... 9)
  debug=n       Enable CCW tracing debug messages       (0 or 1)
  dhint=n       Set Dasd Hardener interval (sec)     (0 ... 999)
  dhstart=n     Start Dasd Hardener                     (0 or 1)
  dtax=n        Dump trace table at exit                (0 or 1)
  freepend=n    Set free pending cycles               (-1 ... 4)
  fsync=n       Enable fsync                            (0 or 1)
  gcint=n       Set garbage collector interval (sec)  ( 0 .. 60)
  gcmsgs=n      Display garbage collector messages      (0 or 1)
  gcparm=n      Set garbage collector parameter       (-8 ... 8)
  gcstart=n     Start garbage collector                 (0 or 1)
  linuxnull=n   Check for null linux tracks             (0 or 1)
  nosfd=n       Disable stats report at close           (0 or 1)
  nostress=n    Disable stress writes                   (0 or 1)
  ra=n          Set number readahead threads          ( 1 ... 9)
  raq=n         Set readahead queue size              ( 0 .. 16)
  rat=n         Set number tracks to read ahead       ( 0 .. 16)
  trace=n       Set trace table size              (0 ... 200000)
  wr=n          Set number writer threads             ( 1 ... 9)

Refer to the Hercules CCKD documentation web page for more information.
```

## `cctape`

Display a printer's current cctape

```text
Format: "cctape <devnum>"
```

## `cf`

Configure current CPU online or offline

```text
Configure current CPU online or offline:  Format->  "cf [on|off]"
Where the 'current' CPU is defined as whatever CPU was defined as
the panel command target cpu via the "cpu" panel command. (Refer
to the 'cpu' command for further information) Entering 'cf' by itself
simply displays the current online/offline status of the current cpu.
Otherwise the current cpu is configured online or offline as
specified.
Use 'cfall' to configure/display all CPUs online/offline state.
```

## `cfall`

Configure all CPU's online or offline

## `clocks`

Display tod clkc and cpu timer

## `cmdlvl`

Display/Set current command group

```text
Format: cmdlevel [{+/-}{ALL|MAINT|PROG|OPER|DEVEL|DEBUG}...]
```

## `cmdsep`

Display/Set command line separator

```text
A command line separator character allows multiple commands
to be entered on a single line.

Format: CMDSEP  [OFF | c ]
        c       a single character used to separate commands.
        OFF     disables command separation.
```

## `cmpscpad`

Set/display the CMPSC zero padding value.

```text
The CMPSCPAD command defines the zero padding storage alignment boundary
for the CMPSC-Enhancement Facility. It must be a power of 2 value ranging
anywhere from  to . Enter the command with no arguments to display the
current value.
```

## `cnslport`

Set console port

## `codepage`

Set/display code page conversion table

```text
Format: 'codepage [cp]'
        'codepage maint cmd [operands]' - see cp_updt command for
                                          help
If no operand is specified, the current codepage is displayed.
If 'cp' is specified, then code page is set to the specified page
if the page is valid.
```

## `conkpalv`

Display/alter console TCP keepalive settings

```text
Format: "conkpalv (idle,intv,count)" where 'idle', 'intv' and 'count'
are the new values for the TCP keepalive settings for console
connections:

   Begin probing after connection has been idle for 'idle' seconds
   wait for a maximum of 'intv' seconds for a probe response
   Close the connection once 'count' consecutive probes have failed

The format must be exactly as shown, with each value separated from
the next by a single comma, no intervening spaces between them, and
surrounded within parenthesis. Enter the command without any operands
to display the current values.
```

## `cp_updt`

Create/Modify user character conversion table

```text
Format: 'cp_updt cmd [operands]'

  altER e|g2h|a|h2g (pos, val, pos, val,...)
                              - alter the user eBCDIC/g2h or aSCII/h2g
                                table value at hex POSition to hex
                                VALue 16 pairs of hex digits may be
                                specified within the parens

  dsp|disPLAY e|g2h|a|h2g     - display user eBCDIC|aSCII table

  expORT e|g2h|a|h2g filename - export contents of user table to file

  impORT e|g2h|a|h2g filename - import file contents into user table

  refERENCE [cp]              - copy codepage to user tables
                                if cp is not specified, a list of
                                valid codepage tables is generated

  reset                       - reset the internal user tables to
                                binary zero

  test                        - verify that user tables are
                                transparent, i.e. the value at
                                position n in g2h used as an index
                                into h2g will return a value equal n
                                ( g2h<=>h2g, h2g<=>g2h )

 *e|g2h represent ebcdic; a|h2g represent ascii
 **lower case part of the cmd name represent the minimum abbreviation
   for the command

To activate the user table, enter the command 'codepage user'

Note: ebcdic refers to guest to host translation
      ascii refers to host to guest translation
      These terms are used for historical purposes and do not
      represent the literal term.
```

## `cpu`

Define target cpu for panel display and commands

```text
Format: "cpu [xx [cmd]]" where 'xx' is the hexadecimal cpu address 
of the cpu in your multiprocessor configuration you wish all panel
commands to apply to.  If command text follows the cpu address, the
command executes on cpu xx and the target cpu is not changed.

For example, entering 'cpu 1F' followed by "gpr" will change the
target cpu for the panel display and commands and then display the
general purpose registers for cpu 31 of your configuration, whereas
"cpu 14 gpr" executes the 'gpr' command on cpu 20, but does not
change the target cpu for subsequent panel displays and commands.

Entering the command with no arguments displays the current value.
```

## `cpuidfmt`

Set format BASIC/0/1 STIDP generation

## `cpumodel`

Set CPU model number

## `cpuprio`

(deprecated)

```text
This command is no longer supported and and will be removed in the future.
```

## `cpuserial`

Set CPU serial number

## `cpuverid`

Set CPU verion number

```text
Format: "cpuverid xx [force]" where 'xx' is the 2 hexadecimal digit
CPU version code stored by the STIDP instruction.

The default cpuverid version code at startup is 'FD', and that value will
be stored by the STIDP instruction -- even for z/Arch -- unless and UNTIL
you set it to a different value via the 'cpuverid' command/statement.

If you try using the cpuverid command/statement to set a non-zero cpuverid
value when the architecture mode is currently set to z/Arch, the version
code stored by the STIDP instruction will STILL be stored as '00' anyway,
UNLESS ... the 'FORCE' option is used. For z/Arch, the 'FORCE' option is
the ONLY way to cause the cpuverid command to force the STIDP instruction
to store a non-zero version code. (But as explained, at startup, the value
stored will STILL be 'FD' even for z/Arch since that is the default. This
means if you want your STIDP version code to be '00' for z/Arch, then you
MUST use a 'cpuverid' command/statement in your configuration file!)
```

## `cr`

Display or alter control registers

```text
Format: "cr [nn=xxxxxxxxxxxxxxxx]" where 'nn' is the optional
control register number (0 to 15) and 'xxxxxxxxxxxxxxxx' is the
control register value in hex (1-8 hex digits for 32-bit registers
or 1-16 hex digits for 64-bit registers). Enter "cr" by itself to
display the control registers without altering them.
```

## `cscript`

Cancels a running script thread

```text
Format: "cscript  ['*' | 'ALL' | id]".  This command cancels a running
script or all scripts. If '*' or 'ALL' is given then all running scripts
are canceled. If no arguments are given only the first running script is
cancelled. Otherwise the specific script 'id' is canceled. The 'script'
command may be used to display a list of all currently running scripts.
```

## `ctc`

Enable/Disable CTC debugging

```text
Format:  "ctc  debug  [ on | off | startup  [ <devnum> | ALL ]]".

Enables/disables debug packet tracing for the specified CTCI/LCS/PTP/CTCE
device group(s) identified by <devnum> or for all CTCI/LCS/PTP/CTCE device
groups if <devnum> is not specified or specified as 'ALL'.

Note: only CTCE devices support 'startup' debugging.

Use the command "ctc debug" (without any other operands) to list the
current CTC debugging state for all CTC devices.
```

## `define`

Rename device

```text
Format: "define olddevn newdevn"
```

## `defsym`

Define symbol

```text
Format: "defsym symbol [value]". Defines symbol 'symbol' to contain
value 'value'. The symbol can then be the object of a substitution for
later panel commands. If 'value' contains blanks or spaces, then it
must be enclosed within quotes or apostrophes. For more detailed
information regarding symbol substitution refer to the 'DEFSYM'
configuration file statement in Hercules documentation.
Enter "defsym" by itself to display the values of all defined
symbols.
```

## `delsym`

Delete a symbol

```text
Format: "delsym symbol". Deletes symbol 'symbol'.
```

## `detach`

Remove device

```text
Format: "detach devn [FORCE]"
Where 'devn' is the device address of the device to be removed from
the hardware configuration. Use the 'FORCE' option to forcibly remove
devices which are still in use (are currently 'busy' performing I/O).
Note that using the FORCE option is inherently DANGEROUS and can easily
cause Hercules to CRASH!
```

## `devinit`

Reinitialize device

```text
Format: "devinit devn [arg...]"
If no arguments are given then the same arguments are used
as were used the last time the device was created/initialized.
```

## `devlist`

List device, device class, or all devices

```text
Format: "devlist [devn | devc]"
    devn       is a single device address
    devc       is a single device class. Device classes are CHAN, CON,
               CTCA, DASD, DSP, FCP, LINE, OSA, PCH, PRT, RDR, and TAPE.

If no arguments are given then all devices will be listed.
```

## `devprio`

(deprecated)

```text
This command is no longer supported and and will be removed in the future.
```

## `devtmax`

Display or set max device threads

```text
Specifies the maximum number of device threads allowed.

Specify -1 to cause 'one time only' temporary threads to be created
to service each I/O request to a device. Once the I/O request is
complete, the thread exits. Subsequent I/O to the same device will
cause another worker thread to be created again.

Specify 0 to cause an unlimited number of 'semi-permanent' threads
to be created on an 'as-needed' basis. With this option, a thread
is created to service an I/O request for a device if one doesn't
already exist, but once the I/O is complete, the thread enters an
idle state waiting for new work. If a new I/O request for the device
arrives before the timeout period expires, the existing thread will
be reused. The timeout value is currently hard coded at 5 minutes.
Note that this option can cause one thread (or possibly more) to be
created for each device defined in your configuration. Specifying 0
means there is no limit to the number of threads that can be created.

Specify a value from 1 to nnn  to set an upper limit to the number of
threads that can be created to service any I/O request to any device.
Like the 0 option, each thread, once done servicing an I/O request,
enters an idle state. If a new request arrives before the timeout
period expires, the thread is reused. If all threads are busy when a
new I/O request arrives however, a new thread is created only if the
specified maximum has not yet been reached. If the specified maximum
number of threads has already been reached, then the I/O request is
placed in a queue and will be serviced by the first available thread
(i.e. by whichever thread becomes idle first). This option was created
to address a threading issue (possibly related to the cygwin Pthreads
implementation) on Windows systems.

The default for Windows is 8. The default for all other systems is 0.
```

## `diag8cmd`

Set DIAG 8 instruction options

```text
Format:  "diag8cmd  [DISABLE|ENABLE]  [ECHO|NOECHO]".

When ENABLE is specified the Hercules Diagnose 8 instruction interface
is enabled, allowing guests to directly issue Hercules commands via the
Hercules Diagnose 8 instruction.  When set to DISABLE such instructions
instead cause a Specification Exception program interrupt.

When ECHO is specified a message is issued to the hardware console panel
when the command is about to be issued, when the command is redisplayed,
and when the command has finished executing.  When NOECHO is specified
no such audit trail messages are displayed.

NOTE: Enabling this feature has security consequences. When this feature
is enabled it is possible for guest operating systems to issue commands
directly to the host operating system via the 'sh' and 'exec' commands.
Use the SHCMDOPT command's NODIAG8 option to disable this ability.
```

## `ds`

Display subchannel

## `dumpdev`

Specify bootstrap loader DUMP parameters

```text
Format: "dumpdev [options]"  Specifies optional parameters to be
                             passed to be bootstrap loader.
  Valid options are:

  "portname [16 digit WWPN]" Fibre Channel Portname of the FCP device
  "lun      [16 digit LUN]"  Fibre Channel Logical Unit Number
  "bootprog [number]"        The boot program number to be loaded
  "br_lba   [16 digit LBA]"  Logical Block Address of the boot record
  "scpdata  [data]"          Information to be passed to the OS
```

## `ecps:vm`

Command deprecated - Use "ECPSVM"

```text
This command is deprecated. Use "ecpsvm" instead.
```

## `ecpsvm`

ECPS:VM Commands

```text
Format: "ecpsvm". This command invokes ECPS:VM Subcommands.
Type "ecpsvm help" to see a list of available commands
```

## `engines`

Set or display ENGINES parameter

## `evm`

Command deprecated - Use "ECPSVM"

```text
This command is deprecated. Use "ecpsvm" instead.
```

## `exec`

Execute a Rexx script

```text
Format:    'exec [mode] scriptname [[args...][&&]]'

Where 'scriptname' is the name of the Rexx script, 'args' is an optional
list of arguments to be passed to the script and '&&' as the last argument
requests the script to be run asynchronously in the background. The 'rexx'
command can be used to list/cancel currently running asynchronous scripts.

The argument passing style is determined by the 'rexx' command's current
'Mode' setting. You can override it for the current execution by specifying
an optional 'mode' parameter on command itself, just before the scriptname:
'exec cmd script' for command style argument passing or 'exec sub script'
for subroutine style argument passing.

TAKE SPECIAL CARE when using the '&&' option to run a script asynchronously.
Be careful to NOT accidentally enter a single '&' instead which invokes the
Hercules 'exec' command asynchronously, but NOT the rexx script, leaving you
with no way to cancel it. Always use two ampersands '&&' to cause the script
itself to run in the background. Of course, if the script ends quickly then
there is no need to run it asynchronously in the background. The ability to
run scripts in the background was meant for never-ending 'monitoring' type
scripts that monitor and report such things as Hercules status.
```

## `exit`

(Synonym for 'quit')

## `ext`

Generate external interrupt

## `f?`

Query unusable page frame range(s)

## `facility`

Enable/Disable/Query z/Arch STFLE Facility bits

Shortest form: `fac`

```text
Format: FACILITY  ENABLE | DISABLE   <facility> | bit   [ archlvl ]
        FACILITY  QUERY  SHORT | LONG | RAW
        FACILITY  QUERY  <facility> | bit | ALL
        FACILITY  QUERY  ENABLED | DISABLED   [ LONG ]

'facility' is the SHORT facility name to be enabled, disabled or queried.
The facility may also be specified by explicit bit number or via 'BITnnn'.
ALL is a synonym for SHORT. RAW displays the hex string. ENABLED displays
only facilities which are enabled. DISABLED shows only disabled failities.
LONG sorts the display by Long Description. SHORT is the default.
```

## `fcb`

Display a printer's current FCB

```text
Format: "fcb <devnum>"
```

## `fpc`

Display or alter floating point control register

```text
Format: "fpc [xxxxxxxxxxxxxxxx]" where 'xxxxxxxxxxxxxxxx' is the
register value in hexadecimal (1-8 hex digits). Enter "fpc" by itself
to display the register value without altering it.
```

## `fpr`

Display or alter floating point registers

```text
Format: "fpr [nn=xxxxxxxxxxxxxxxx]" where 'nn' is the register number
(0 to 15 or 0, 2, 4 or 6 depending on the Control Register 0 AFP bit) and
'xxxxxxxxxxxxxxxx' is the register value in hexadecimal (1-16 hex digits
for 64-bit registers). Enter "fpr" by itself to display the register
values without altering them.
```

## `f{+/-}adr`

Mark page frame(s) as +usable/-unusable

```text
Format: "f{+/-} addr[.len]" or "f{+/-} addr[-addr2]" to mark an area
of storage as being either +usable or -unusable where 'addr' is absolute
address of the range of storage to be modified. Guest operating systems
can then use the B22C 'TB' (Test Block) instruction to determine whether
a given page is usable or not and react accordingly. Note that Hercules
does not prevent unusable frames from being used anyway. That is to say
frames marked as unusable can still be accessed normally without error.
Use "f?" to display the currently defined -unusable storage range(s).
```

## `g`

Turn off instruction stepping and start all CPUs

## `gpr`

Display or alter general purpose registers

```text
Format: "gpr [nn=xxxxxxxxxxxxxxxx]" where 'nn' is the optional
register number (0 to 15) and 'xxxxxxxxxxxxxxxx' is the register
value in hexadecimal (1-8 hex digits for 32-bit registers or 1-16 hex
digits for 64-bit registers). Enter "gpr" by itself to display the
register values without altering them.
```

## `hao`

Hercules Automatic Operator

```text
Format: "hao  tgt <tgt> | cmd <cmd> | list <n> | del <n> | clear ".
  hao tgt <tgt> : define target rule (regex pattern) to react on
  hao cmd <cmd> : define command for previously defined rule
  hao list <n>  : list all rules/commands or only at index <n>
  hao del <n>   : delete the rule at index <n>
  hao clear     : delete all rules (stops automatic operator)
```

## `help`

list all commands / command specific help

```text
Format: "help [cmd|c*]".

The command without any options will display a short description
of all of the commands available matching the current cmdlevel. You
may specify a partial command name followed by an '*' to get a
list matching the partial command name. For example 'help msg*'
will list all commands beginning with 'msg' and matching the current
cmdlevel.

This command with the 'cmd' option will display a long form of help
information associated with that command if the command is available
for the current cmdlevel.

Help text may be limited to explaining the general format of the
command and its various required or optional parameters and is not
meant to replace the appropriate manual.
```

## `herclogo`

Read a new hercules logo file

```text
Format: "herclogo [<filename>]". Load a new logo file for 3270
terminal sessions. If no filename is specified, the built-in logo
is used instead.
```

## `hercnice`

(deprecated)

```text
This command is no longer supported and and will be removed in the future.
```

## `hercprio`

(deprecated)

```text
This command is no longer supported and and will be removed in the future.
```

## `hst`

History of commands

```text
Format: "hst | hst n | hst l". Command "hst l" or "hst 0" displays
list of last ten commands entered from command line
hst n, where n is a positive number retrieves n-th command from list
hst n, where n is a negative number retrieves n-th last command
hst without an argument works exactly as hst -1, it retrieves the
last command
```

## `http`

Start/Stop/Modify/Display HTTP Server

```text
Format: 'http [start|stop|port nnnn [[noauth]|[auth user pass]]|root path]'

start                                 - starts HTTP server if stopped
stop                                  - stops HTTP server if started
port nnnn [[noauth]|[auth user pass]] - set port and optional authorization.
                                        Default is noauthorization needed.
                                        'auth' requires a user and password

root path                             - set the root file path name

<none>                                - display status of HTTP server
```

## `hwldr`

Specify boot loader filename

```text
Format: "hwldr scsiboot [filename]"  Specifies the bootstrap loader
                                     to be used for FCP attached SCSI
                                     devices.
```

## `i`

Generate I/O attention interrupt for device

## `iconpfxs`

Default integrated console prefix characters

```text
Format: "ICONPFXS [string | *]" where 'string' is the new list of
prefix characters you wish to use as the defaults for integrated console
devices. Refer to documentation for 1052-C and 3215-C devices for what
prefix characters are used for. Each character in the list must be unique.
The default list is ".\!". Enter the command with
no arguments to display the current list. Use '*' to reset the list to
its original default value.
```

## `icount`

Display individual instruction counts

```text
Format: "icount [[Enable|STArt] | [Disable|STOp] | [Clear|Reset|Zero]]".

Enables or disables the counting of, resets the counts for, or
displays how often each instruction opcode is executed. This is a
debugging command used to determine which instruction opcodes are
executed the most frequently for a given workload to help determine
which instructions are the best candidates for further optimization.

The ENABLE and DISABLE options start or stop instruction counting.
The CLEAR option resets all of the counts back to zero. Use it just
before enabling counting when your workload begins. Use the stop
option when your workload ends to stop counting. Enter the command
with no options to display a list of executed instruction opcodes
sorted by frequency/popularity.
```

## `iodelay`

Display or set I/O delay value

```text
Format:  "iodelay  n".

Specifies the amount of time (in microseconds) to wait after an
I/O interrupt is ready to be set pending. This value can also be
set using the Hercules console. The purpose of this parameter is
to bypass a bug in the Linux/390 and zLinux dasd.c device driver.
The problem is more apt to happen under Hercules than on a real
machine because we may present an I/O interrupt sooner than a
real machine.
```

## `ipending`

Display pending interrupts

## `ipl`

IPL from device or file

```text
Format: "IPL {xxxx | cccc} [CLEAR] [LOADPARM xxxxxxxx] [PARM xxx [xxx ...]]"

Performs the Initial Program Load manual control function. If the first
operand 'xxxx' is a valid device number then a CCW-type IPL is initiated
from the specified device and SCLP disk I/O is disabled.  Otherwise a 
list-directed IPL is performed from the .ins file named 'cccc', and SCLP
disk I/O is enabled for the directory path where the .ins file is located.

The optional 'CLEAR' keyword will initiate a Load Clear manual control
function prior to starting an IPL.

The optional 'LOADPARM' keyword followed by a 1-8 character string can be
used to override the default value defined by the 'LOADPARM' command.

An optional 'PARM' keyword followed by string data can also be used to
pass data to the IPL command processor. If specified the string data is
loaded into the low-order 32 bits of General Purpose registers R0 - R15
(4 characters per register for a maximum of 64 bytes total; any excess
is ignored). The PARM option behaves similarly to the VM IPL command.

PLEASE NOTE that because the 'PARM' option supports multiple arguments,
if specified, it MUST be the LAST option on the command line since ALL
remaining command line arguments following the 'PARM' keyword will be
treated as being part of a single blank-separated parameter string.
```

## `iplc`

Command deprecated - use IPL with clear option

```text
This command is deprecated. Use "ipl" with clear option specified instead.
```

## `k`

Display cckd internal trace

## `ldmod`

Load a module

```text
Format: "ldmod module ..."
Specifies additional modules that are to be loaded by the
Hercules dynamic loader.
```

## `legacysenseid`

Set legacysenseid setting

Shortest form: `legacysen`

## `loadcore`

Load a core image file

```text
Format: "loadcore filename [address]" where 'address' is the storage
address of where to begin loading memory. The file 'filename' is
presumed to be a pure binary image file previously created via the
'savecore' command. The default for 'address' is 0 (beginning of
storage).
```

## `loaddev`

Specify bootstrap loader IPL parameters

```text
Format: "loaddev [options]"  Specifies optional parameters to be
                             passed to be bootstrap loader.
  Valid options are:

  "portname [16 digit WWPN]" Fibre Channel Portname of the FCP device
  "lun      [16 digit LUN]"  Fibre Channel Logical Unit Number
  "bootprog [number]"        The boot program number to be loaded
  "br_lba   [16 digit LBA]"  Logical Block Address of the boot record
  "scpdata  [data]"          Information to be passed to the OS
```

## `loadparm`

Set the default IPL 'LOADPARM' parameter

```text
Specifies the default eight-character IPL 'LOADPARM' parameter used by
some operating systems to select certain initialization options. The
value specified here can be overridden by specifying a different value
on the the IPL command itself. The LOADPARM command simply defines the
default value that is used if not overridden on the IPL command itself.
```

## `loadtext`

Load a text deck file

```text
Format: "loadtext filename [address]". This command is essentially
identical to the 'loadcore' command except that it loads a text deck
file with "TXT" and "END" 80 byte records (i.e. an object deck).
```

## `locks`

Display internal locks list

```text
Format: "locks [ALL|HELD|tid] [SORT NAME|{TID|OWNER}|{WHEN|TIME|TOD}|{WHERE|LOC}]"
```

## `log`

Direct logger output

```text
Format: "log [ OFF | newfile ]".   Sets log filename or stops
log file output with the "OFF" option.
```

## `logopt`

Set/Display logging options

```text
Format: "LOGOPT [DATESTAMP | NODATESTAMP] [TIMESTAMP | NOTIMESTAMP]".

Sets logfile options. "TIMESTAMP" (the default) inserts a time stamp
in front of each log message. "NOTIMESTAMP" logs messages without time
stamps. Similarly, "DATESTAMP" and "NODATESTAMP" prefixes logfile
messages with or without the current date. Entering the command with no
arguments displays current logging options. The current resolution of the
stamp is one second.
```

## `lparname`

Set LPAR name

```text
Specifies the eight-character LPAR name returned by
DIAG X'204'. The default is HERCULES
```

## `lparnum`

Set LPAR identification number

```text
Specifies the one- or two-digit hexadecimal LPAR identification
number stored by the STIDP instruction, or BASIC. If a one-digit
hexadecimal number from 1 to F is specified, then STIDP stores a
format-0 CPU ID. If a two-digit hexadecimal number is specified,
except 10, then STIDP stores a format-1 CPU ID. For LPARNUM 10, 
STIDP uses the current CPUIDFMT setting. If LPARNUM is BASIC, then
STIDP stores a basic-mode CPU ID. The default LPAR identification
number is 1.
```

## `lsdep`

List module dependencies

## `lsequ`

List device equates

## `lsmod`

List dynamic modules

```text
Format:  lsmod  [ALL]

Lists all dynamically loaded modules and their registered symbols,
device-types and instruction overrides. If 'ALL' is specified then
registered symbols which are currently unresolved are also listed.
```

## `mainsize`

Define/Display mainsize parameter

```text
Format: mainsize [ mmmm | nnnS [ lOCK | unlOCK ] ]
        mmmm    - define main storage size mmmm Megabytes

        nnnS    - define main storage size nnn S where S is the
                  multipler:
                  B = no multiplier
                  K = 2**10 (kilo/kibi)
                  M = 2**20 (mega/mebi)
                  G = 2**30 (giga/gibi)
                  T = 2**40 (tera/tebi)
                  P = 2**50 (peta/pebi)
                  E = 2**60 (exa/exbi)

        lOCK    - attempt to lock storage (pages lock by host OS)
        unlOCK  - leave storage unlocked (pagable by host OS)

      (none)    - display current mainsize value

 Note: Multipliers 'T', 'P', and 'E' are not available on 32bit machines
```

## `manufacturer`

Set STSI manufacturer code

Shortest form: `manufact`

## `maxcpu`

Set maxcpu parameter

## `maxrates`

Display highest MIPS/SIOS rate or set interval

```text
Format: "maxrates [nnnn]" where 'nnnn' is the desired reporting
interval in minutes or 'midnight'. Acceptable values are from
1 to 1440. The default is 1440 minutes (one day).
The interval 'midnight' sets the interval to 1440 and aligns the
start of the current interval to midnight.
Entering "maxrates" by itself displays the current highest
rates observed during the defined intervals.
```

## `memfree`



## `memlock`



## `message`

Display message on console a la VM

Shortest form: `m`

```text
Format: "message * text". The 'text' field is variable in size.
A 'VM' message similar to: "13:02:41 * MSG FROM HERCULES: hello" is
diplayed on the console panel as a result of the panel command
'message * hello'.  (See also the "msgnoh" command)
```

## `model`

Set/Query STSI model code

```text
Format:

     model [hardware [capacity [permanent [temporary]]]]

where:

<null>       specifies a query of the current model code settings.

hardware     specifies the hardware model setting. Specifying an "="
             resets the hardware model to "EMULATOR"; specifying an
             "*" leaves the current hardware model setting intact.
             Valid characters are 0-9 and uppercase A-Z only.
             The default hardware model is "EMULATOR".

capacity     specifies the capacity model setting. Specifying an "="
             copies the current hardware model; specifying an "*" 
             leaves the current capacity model setting intact.
             Valid characters are 0-9 and uppercase A-Z only.
             The default capacity model is "EMULATOR".

permanent    specifies the permanent model setting. Specifying an
             "=" copies the current capacity model; specifying an
             "*" leaves the current permanent model setting intact.
             Valid characters are 0-9 and uppercase A-Z only.
             The default permanent model is "" (null string).

temporary    specifies the temporary model setting. Specifying an
             "=" copies the current permanent model; specifying an
             "*" leaves the current temporary model setting intact.
             Valid characters are 0-9 and uppercase A-Z only.
             The default temporary model is "" (null string).
```

## `modpath`

Set module load path

```text
Format:      MODPATH   <path>

Where <path> specifies the relative or absolute path of the directory
where dynamic modules should be loaded from. Only one directory may be
specified. Enclose the path within double quotes if it contains blanks.
```

## `mounted_tape_reinit`

Control tape initialization

Shortest form: `mounted_t`

```text
Format: "mounted_tape_reinit [disallow|disable | allow|enable]"
Specifies whether reinitialization of tape drive devices
(via the devinit command, in order to mount a new tape)
should be allowed if there is already a tape mounted on
the drive. The current value is displayed if no operand is
specified
Specifying ALLOW or ENABLE indicates new tapes may be
mounted (via 'devinit nnnn new-tape-filename') irrespective
of whether or not there is already a tape mounted on the drive.
This is the default state.
Specifying DISALLOW or DISABLE prevents new tapes from being
mounted if one is already mounted. When DISALLOW or DISABLE has
been specified and a tape is already mounted on the drive, it
must first be unmounted (via the command 'devinit nnnn *') before
the new tape can be mounted. Otherwise the devinit attempt to
mount the new tape is rejected.
```

## `msg`

Alias for message

## `msglevel`

Display/Set current Message Display output

```text
Format:  msglevel  [verbose|terse|debug|nodebug|emsgloc|noemsgloc]

   verbose     Display messages during configuration file processing
   terse       Do not display configuration file processing messages
   debug       Prefix messages with filename and line number
   nodebug     Display messages normally
   emsgloc     Show where error messages originated
   noemsgloc   Do not show where error messages originated
```

## `msglvl`

Alias for msglevel

## `msgnoh`

Similar to "message" but no header

## `mt`

Control magnetic tape operation

```text
Format:     "mt device operation [ 1-9999 ]".
  Operations below can be used on a valid tape device. The device
  must not have any I/O operation in process or pending.
     operation   description
       rew       rewind tape to the beginning
       asf n     position tape at 'n' file  (default = 1)
       fsf n     forward space 'n' files    (default = 1)
       bsf n     backward space 'n' files   (default = 1)
       fsr n     forward space 'n' records  (default = 1)
       bsr n     backward space 'n' records (default = 1)
       wtm n     write 'n' tapemarks        (default = 1)
       dse       data secure erase
       dvol1     display VOL1 header
```

## `mtc`

Alias for mt command

## `netdev`

Set default host networking device

```text
Specifies the name (or for Windows, the IP or MAC address) of the
underlying default host network device to be used for all Hercules
communications devices unless overridden on the device statement.

The default for Linux (except Apple and FreeBSD) is '/dev/net/tun'.
The default for Apple and FreeBSD is '/dev/tun'.

The default for Windows is whatever SoftDevLabs's CTCI-WIN product
returns as its default CTCI-WIN host network adapter, which for older
versions of CTCI-WIN (3.5.0) is the first network adapter returned by
Windows in its adapter binding order or for newer versions of CTCI-WIN
(3.6.0) what you defined as your default CTCI-WIN host network adapter.
```

## `numcpu`

Set numcpu parameter

## `osa`

(Synonym for 'qeth')

```text
Format:  "QETH  DEBUG {ON|OFF}  [ [<devnum>|ALL] [mask ...] ]"
         "QETH  ADDR              [<devnum>|ALL]"

Enables/disables debug tracing for the QETH (OSA) device groups iden-
tified by <devnum>, or for all QETH (OSA) device groups if <devnum> is
not specified or specified as 'ALL', or displays all MAC addresses
registered with the device identified by <devnum> or for all QETH (OSA)
device groups if <devnum> is not specified or specified as 'ALL'.  The
optional 'mask' value may be specified more than once. Mask values are
'Ccw', 'DAta', 'DRopped', 'Expand', 'Interupts', 'Packet', 'Queues',
'SBale', 'SIga', 'Updown' or 0xhhhhhhhh hexadecimal value.
```

## `ostailor`

Tailor trace information for specific OS

```text
Format: "ostailor [quiet|os/390|z/os|vm|vse|z/vse|linux|opensolaris|null]".
Specifies the intended operating system. The effect is to reduce
control panel message traffic by selectively suppressing program
check trace messages which are considered normal in the specified
environment. The option 'quiet' suppresses all exception messages,
whereas 'null' suppresses none of them. The other options suppress
some messages and not others depending on the specified o/s. Prefix
values with '+' to combine them with existing values or '-' to exclude
them. SEE ALSO the 'pgmtrace' command which allows you to further fine
tune the tracing of program interrupt exceptions.
```

## `o{+/-}dev`

Turn ORB tracing ON/OFF for device

## `panopt`

Set or display panel options

```text
Format:

  panopt [FULLpath|NAMEonly] [RATE=n] [MSGCOLOR=NO|DARK|LIGHT] [TITLE=xxx]

NAMEONLY requests the extended panel screen (that displays the list of
devices and is reached by pressing the ESC key) to display the emulated
device's base filename only, whereas FULLPATH (the default) displays the
file's full path filename.

RATE=nnn sets the panel refresh rate to nnn milliseconds. RATE=FAST sets
the refresh rate to  milliseconds. RATE=SLOW sets the refresh rate to
 milliseconds.

MSGCOLOR=DARK displays colorized panel messages meant for dark colored
panels (e.g. white text on black background) whereas MSGCOLOR=LIGHT is
meant for light colored panels (e.g. black text on white background).

TITLE=xxx sets an optional console window title-bar string to be used in
place of the default supplied by the windowing system. The entire TITLE=
argument should be enclosed within double quotes if it contains any blanks
(e.g. use "TITLE=my title" and not TITLE="my title" which is an error).
An empty string ("TITLE=") will remove the existing console title. The
default console title is the string consisting of:

     LPARNAME - SYSTYPE * SYSNAME * SYSPLEX - System Status: color

SYSTYPE, SYSNAME, and SYSPLEX are populated by the system call SCLP Control
Program Identification. If a value is blank then that field is not shown.

System Status colors are:

     GREEN       everything is working correctly
     YELLOW      one or more CPUs are not running
     RED         one or more CPUs are in a disabled wait state

Enter PANOPT without any arguments at all to display the current settings.
```

## `panrate`

(deprecated; use PANOPT RATE=nnn instead)

## `pantitle`

(deprecated; use PANOPT TITLE=xxx instead)

## `pgmprdos`

Set LPP license setting

```text
Format: "pgmprdos restricted | licensed"

Note: It is YOUR responsibility to comply with the terms of the license for
      the operating system you intend to run on Hercules. If you specify
      LICENSED and run a licensed operating system in violation of that
      license, then don't come after the Hercules developers when the vendor
      sends their lawyers after you.
```

## `pgmtrace`

Trace program interrupts

```text
Format: "pgmtrace [-]intcode" where 'intcode' is any valid program
interruption code in the range 0x01 to 0x40. Precede the interrupt
code with a '-' to stop tracing of that particular program
interruption.
```

## `plant`

Set STSI plant code

## `pr`

Display or alter prefix register

```text
Format: "pr [value]" where the optional 'value' operand is the new
prefix register value for the current CPU. Enter just 'pr' by itself
to display the current value. Use the'cpu' command beforehand to choose
which processor's prefix register should be displayed or altered.
```

## `psw`

Display or alter program status word

```text
Format: "psw [operand ...]" where 'operand ...' is one or more
optional parameters which modify the contents of the Program Status
Word:

  am=24|31|64           addressing mode
  as=ar|home|pri|sec    address-space
  cc=n                  condition code       (decimal 0 to 3)
  cmwp=x                C/M/W/P bits         (one hex digit)
  ia=xxx                instruction address  (1 to 16 hex digits)
  pk=n                  protection key       (decimal 0 to 15)
  pm=x                  program mask         (one hex digit)
  sm=xx                 system mask          (2 hex digits)

Enter "psw" by itself to display the current PSW without altering it.
```

## `ptp`

Enable/Disable PTP debugging

```text
Format:  "ptp  debug  { on | off } [ [ <devnum> | ALL ] [ mask ] ]".

Enables/disables debug tracing for the PTP device group
identified by <devnum>, or for all PTP device groups if
<devnum> is not specified or specified as 'ALL'.
```

## `ptt`

Activate or display internal trace table

```text
Format: "ptt [?] [events] [options] [nnnnnn]"

When specified with no operands, the ptt command displays the defined trace
parameters and the contents of the internal trace table.

When specified with operands, the ptt command defines the trace parameters
identifying which events are to be traced. When the last option is numeric,
it defines the size of the trace table itself and activates tracing.

Events:    (should be specified first, before any options are specified)

     (no)log          trace internal logger events
     (no)tmr          trace internal timer events
     (no)thr          trace internal threading events
     (no)inf          trace instruction information events
     (no)err          trace instruction error events
     (no)pgm          trace program interrupt events
     (no)csf          trace interlocked instruction type events
     (no)sie          trace SIE instruction events
     (no)sig          trace SIGP instruction events
     (no)io           trace I/O instruction events
     (no)lcs1         trace LCS timing events
     (no)lcs2         trace LCS general debugging events
     (no)qeth         trace QETH general debugging events
     (no)xxx          trace undefined/generic/custom events

options:   (should be specified last, after any events are specified)

     ?                show currently defined trace parameters
     (no)lock         lock table before updating
     (no)tod          timestamp table entries
     (no)wrap         wraparound trace table
     (no)dtax         dump table at exit
     to=nnn           automatic display timeout  (number of seconds)
     nnnnnn           table size                 (number of entries)
```

## `qcpuid`

Display cpuid(s)

Shortest form: `qcpui`

```text
Format:   "qcpuid   [xx|ALL]"

Displays the cpuid and STSI results presented to the SCP for either
the current panel command target cpu (as defined by the "cpu" panel
command) if no arguments are given, or the specified hexadecimal cpu
address or all cpus if an argument was given.
```

## `qd`

Query device information

```text
Format: "qd [devnum(s)] | [devclass]" where 'devnum(s)' is either
a single device number or a multiple device number specification
in the same format as used for configuration file device statements,
and 'devclass' is either CHAN, CON, CTCA, DASD, DSP, FCP, LINE, OSA,
PCH, PRT, RDR, or TAPE. When no argument is given all devices are shown.
```

## `qeth`

Enable/Disable QETH debugging

```text
Format:  "QETH  DEBUG {ON|OFF}  [ [<devnum>|ALL] [mask ...] ]"
         "QETH  ADDR              [<devnum>|ALL]"

Enables/disables debug tracing for the QETH (OSA) device groups iden-
tified by <devnum>, or for all QETH (OSA) device groups if <devnum> is
not specified or specified as 'ALL', or displays all MAC addresses
registered with the device identified by <devnum> or for all QETH (OSA)
device groups if <devnum> is not specified or specified as 'ALL'.  The
optional 'mask' value may be specified more than once. Mask values are
'Ccw', 'DAta', 'DRopped', 'Expand', 'Interupts', 'Packet', 'Queues',
'SBale', 'SIga', 'Updown' or 0xhhhhhhhh hexadecimal value.
```

## `qpfkeys`

Display the current PF Key settings

Shortest form: `qpf`

## `qpid`

Display Process ID of Hercules

## `qports`

Display TCP/IP ports in use

Shortest form: `qport`

## `qproc`

Display processors type and utilization

## `qstor`

Display main and expanded storage values

## `quiet`

Toggle automatic refresh of panel display data

```text
'quiet' either disables automatic screen refreshing if it is
currently enabled or enables it if it is currently disabled.
When disabled you will no be able to see the response of any
entered commands nor any messages issued by the system nor be
able to scroll the display, etc. Basically all screen updating
is disabled. Entering 'quiet' again re-enables screen updating.
```

## `quit`

Terminate the emulator

```text
Format: "quit [force]"  Terminates the emulator. If the guest OS
                        has enabled Signal Shutdown, then a
                        signal shutdown request is sent to the
                        guest OS and termination will begin
                        after guest OS has shutdown.
              force     This option will terminate the emulator
                        immediately.
```

## `quitmout`

Define maximum guest quiesce time

```text
Format: "quitmout [nnn]" Defines the maximum amount of time in seconds
you wish to wait for your guest to complete its quiesce function before
proceeding with Hercules shutdown processing. If the guest completes its
quiesce before this time period has expired Hercules proceeds immediately
with its normal shutdown processing. It does not wait for the time period
to expire.

If the guest fails to complete its quiesce functionality within the given
time period then Hercules does not wait any long and proceeds immediately
to performing a normal shutdown of the emulator.

Specify '0' to indicate you wish to always wait for the guest to complete
its quiesce functionality before shutting down the emulator no matter how
long it may take (i.e. wait forever for the guest to quiesce).

Enter the command with no operand to display the current value.

NOTE: setting a quit timeout value only makes sense if you are running a
guest that supports the Signal Shutdown hypervisor signal. Not all guests
support such signals. zLinux and z/VM do, but z/OS for example does not.
```

## `r`

Display or alter real storage

```text
Format: "r addr[.len]" or "r addr[-addr2]" to display up to 64K
of real storage, or "r addr=value" to alter up to 32 bytes of real
storage, where 'value' is either a string of up to 32 pairs of hex digits,
or a string of up to 32 characters enclosed in single or double quotes.
```

## `restart`

Generate restart interrupt

## `resume`

Resume hercules

## `rexx`

Modify/Display Hercules's Rexx settings

```text
Format:   'rexx [optname optvalue] ...'

Ena[ble]/Sta[rt]     Enable/Start a Rexx Package, where package is
                     either 'OORexx' (the default) or 'Regina'.
                     Use the HREXX_PACKAGE environment variable
                     to define your preferred default value. "auto"
                     will automatically start the default package.
                     Use "none" to prevent automatic enablement.
Disa[ble]/Sto[p]     Disable/Stop the Rexx package.

RexxP[ath]/Path      List of directories to search for scripts.
                     No default. Use the HREXX_PATH environment
                     variable to define your preferred default.
SysP[ath]            Extend the search to the System Paths too.
                     'On' (default) or 'Off'.
Ext[ensions]         List of extensions to use when searching for
                     scripts. A search with no extension is always
                     done first. The HREXX_EXTENSIONS environment
                     can be used to set a different default list.
Suf[fixes]           Alias for 'Ext[ensions]'
Resolv[er]           'On' (default): Hercules will resolve the script's
                     full path. 'Off': the script name is used as-is.
MsgL[evel]           'Off' (default) or 'On' to disable or enable
                     Hercules messages HHC17503I and HHC17504I
                     that display a script's return code and value
                     when it finishes executing.
MsgP[refix]          'Off' (default) or 'On' to disable or enable
                     prefixing Rexx script 'say' messages with
                     Hercules message number HHC17540I.
ErrP[refix]          'Off' (default) or 'On' to disable or enable
                     prefixing Rexx script 'TRACE' messages with
                     Hercules message number HHC17541D.
Mode                 Define the preferred argument passing style.
                     'Com[mand]' (default) or 'Sub[routine]'. Use
                     the HREXX_MODE environment variable to define
                     your preferred default mode.
List                 Lists all scripts currently running asynchronously.
Cancel               <tid> to halt an asynchronously running script.

Setting any option to 'reset' will reset the option to its default value.
Entering the command without any arguments displays the current values.
```

## `rmmod`

Delete a module

## `s`

Instruction stepping

```text
Format:

     "s [ addr-addr   [ asid ]]"
     "s [ addr:addr   [ asid ]]"
     "s [ addr.length [ asid ]]"

Sets the instruction stepping and instruction breaking range, which
is totally separate from the instruction tracing range.

With or without a range, the s command displays whether instruction
stepping is on or off, and the range and asid, if any.  Specifying an
optional asid value causes stepping only for instructions executed by
that specific address space; instructions executed for any other asid
will not be stepped.

Note: the s command by itself does not activate instruction stepping.
The s+ command must be used to activate instruction stepping.  Use the
s 0 command to remove a range, causing all instructions to be stepped.
```

## `s+`

Activate instruction stepping

```text
Format:  "s+ [ addr-addr [ asid ]]".  Activates instruction stepping.

A range can be specified as for the "s" command.  If a range is not
specified then any previously defined range is used instead.  If there
is no previously defined range (or the range was specified as 0) then
the range includes all addresses.  When an instruction within the range
is about to be executed, the CPU is temporarily stopped and the next
instruction is displayed.  You may then examine registers and storage,
etc, before pressing the <enter> key to execute the instruction and stop
after the next one.  Use the "g" command to stop stepping and return
to normal instruction processing instead.
```

## `s-`

Turn off instruction stepping

## `s?`

Query instruction stepping

```text
Format: "s?" displays whether instruction stepping is on or off
and the range if any.
```

## `savecore`

Save a core image to file

```text
Format: "savecore filename [{start|*}] [{end|*}]" where 'start' and
'end' define the starting and ending addresss of the range of real
storage to be saved to file 'filename'. An '*' for either the start
address or end address (the default) means: "the first/last byte of
the first/last modified page as determined by the storage-key
'changed' bit".
```

## `sclproot`

Set SCLP base directory

```text
Format: "sclproot [path|NONE]"
Enables SCLP disk I/O for the specified directory path, or disables
SCLP disk I/O if NONE is specified. A subsequent list-directed IPL
resets the path to the location of the .ins file, and a CCW-type IPL
disables SCLP disk I/O. If no operand is specified, sclproot displays
the current setting.
```

## `scpecho`

Set/Display option to echo to console and history of scp replys

```text
Format: "scpecho [ on | off ]"
When scpecho is set ON, scp commands entered on the console are
echoed to the console and recorded in the command history.
The default is on. When scpecho is entered without any options,
the current state is displayed. This is to help manage passwords
sent to the scp from being displayed and journaled.
```

## `scpimply`

Set/Display option to pass non-hercules commands to the scp

```text
Format: "scpimply [ on | off ]"
When scpimply is set ON, non-hercules commands are passed to
the scp if the scp has enabled receipt of scp commands. The
default is off. When scpimply is entered without any options,
the current state is displayed.
```

## `script`

Run a sequence of panel commands contained in a file

```text
Format: "script [filename [filename] ...]". Sequentially executes
the commands contained within the file 'filename'. The script file
may also contain "script" commands, but the system ensures that no
more than  levels of script are invoked at any one time.

Enter the command with no arguments to list all running scripts.
```

## `scsimount`

Automatic SCSI tape mounts

```text
Format:    "scsimount [ no | yes | 0-99 ]".

Displays or modifies the automatic SCSI tape mounts option.

When entered without any operands, it displays the current interval
and any pending tape mount requests. Entering 'no' (or 0 seconds)
disables automount detection.

Entering a value between 1-99 seconds (or 'yes') enables the option
and specifies how often to query SCSI tape drives to automatically
detect when a tape has been mounted (upon which an unsolicited
device-attention interrupt will be presented to the guest operating
system). 'yes' is equivalent to specifying a 5 second interval.
```

## `sf+dev`

Add shadow file

```text
Format: "sf+ {*|dev}".  Creates another shadow file for the device
where dev is the device number (*=all cckd devices).  Note that this
command operates asynchronously in a separate worker thread.
```

## `sf-dev`

Delete shadow file

```text
Format: "sf- {*|dev} [MERGE|nomerge] [force]".  Removes the active
shadow file for the device, where dev is the device number (*=all cckd
devices).

If merge is specified (the default), then the contents of the current
file is merged into the previous file, the current file is removed, and
the previous file becomes the current file.  The previous file must be
able to be opened read-write.  If nomerge is specified then the contents
of the current shadow file is discarded and the previous file becomes the
new current file.  However, if the previous file is read-only then a new
empty shadow file is then immediately re-added again and that new empty
shadow file then becomes the new current file.  The force option is re-
quired when doing a merge to the base file and the base file is read-only
because the 'ro' option was specified on the device config statement.

Note that because it is possible for this command to take a long time to
complete (when the default MERGE option is used) this command operates
asynchronously in a separate worker thread.
```

## `sfc`

Compress shadow files

```text
Format: "sfc {*|dev}". Compresses the active device or shadow file
where dev is the device number (*=all cckd devices). This command is
essentially identical to the 'cckdcomp' utility.  Note that because it's
possible for this command to take a long time to complete it operates
asynchronously in a separate worker thread.
```

## `sfd`

Display shadow file stats

```text
Format: "sfd {*|dev}".  Displays shadow file status and statistics
where dev is the device number (*=all cckd devices).  Note that this
command operates asynchronously in a separate worker thread.
```

## `sfk`

Check shadow files

```text
Format: "sfk {*|dev} [n]". Performs a chkdsk on the active shadow file
where dev is the device number (*=all cckd devices) and n is an optional
check level (default is 2):

   -1   devhdr, cdevhdr, l1 table.
    0   devhdr, cdevhdr, l1 table, l2 tables.
    1   devhdr, cdevhdr, l1 table, l2 tables, free spaces.
    2   devhdr, cdevhdr, l1 table, l2 tables, free spaces, trkhdrs.
    3   devhdr, cdevhdr, l1 table, l2 tables, free spaces, trkimgs.
    4   devhdr, cdevhdr. Build everything else from recovery.

This command is essentially identical to the 'cckdcdsk' utility.
You probably don't want to use '4' unless you have a backup and are
prepared to wait a long time.  Note that because this command could
take a long time to complete it operates asynchronously in a separate
worker thread.
```

## `sh`

Shell command

```text
Format: "sh command [args...]" where 'command' is any valid shell
command or the special command 'startgui'. The entered command and any
arguments are passed as-is to the shell for processing and the results
are displayed on the Hercules console.

The special startgui command MUST be used if the command being started
either directly or indirectly starts a Windows graphical user interface
(i.e. non-command-line) program such as notepad. Failure to use startgui
in such cases will hang Hercules until you close/exit notepad. Note that
starting a batch file which starts notepad still requires using startgui.
If 'foo.bat' does: "start notepad", then doing "sh foo.bat" will hang
Hercules until notepad exits just like doing "sh start notepad" will.
Use startgui instead: "sh startgui notepad", "sh startgui foo.bat".

For security reasons execution of shell commands are disabled by default.
Enter 'help shcmdopt' for more information.
```

## `shcmdopt`

Set shell command options

```text
Format:  "shcmdopt  [DISABLE|ENABLE]  [DIAG8|NODIAG8]".

When set to DISABLE, the 'sh' (host shell command) and 'exec' (execute
Rexx script) commands are globally disabled and will result in an error
if entered either directly via the hardware console or programmatically
via the DIAG 8 interface.

If the optional NODIAG8 option is specified, then only the programmatic
execution of commands via the the Diagnose 8 interface are disabled, but
shell and Rexx commands entered directly via the Hercules command line
still work.

NOTE: Enabling this feature has security consequences. When ENABLE DIAG8
is specified, it's possible for Hercules guest operating systems to issue
commands directly to your host operating system.
```

## `shrd`

shrd command

```text
Format: "SHRD [TRACE[=nnnn]|[DTAX=0|1]]" where 'nnnn' is the desired
number of trace table entries, and DTAX is either 0 or 1. Specifying a
non-zero TRACE= value enables debug tracing of the Shared Device Server.
Specifying a value of 0 disables tracing. DTAX is a boolean true/false
value indicating whether or not to automatically dump the trace table
when Hercules exits. Both TRACE= and DTAX= must each be set individually
via separate commands. They cannot both be specified on the same command.
Entering the SHRD command by itself with no arguments displays current
values. Entering "SHRD TRACE" by itself (without defining any value)
prints the current trace table. SEE ALSO: the 'shrdport' command.
```

## `shrdport`

Set shrdport value

```text
Format:  "SHRDPORT   [0 | 3990 | nnnn | START | STOP]"   where nnnn
is the port number that the Shared Device Server is to use to listen
for remote connections on.  The default port is 3990.  Setting shrdport
to 0 stops the server and resets port number back to the default.  Using
the 'STOP' command also stops the server, but preserves the currently
established port number so that entering the 'START' command will start
the server again using the same port number.  Entering the command
without any argument displays the current value.
SEE ALSO: 'shrd' command.
```

## `sizeof`

Display size of structures

## `spm`

SIE performance monitor

## `srvprio`

(deprecated)

```text
This command is no longer supported and and will be removed in the future.
```

## `ssd`

Signal shutdown

```text
The SSD (signal shutdown) command signals an imminent hypervisor
shutdown to the guest.  Guests who support this are supposed to
perform a shutdown upon receiving this request.
An implicit ssd command is given on a hercules "quit" command
if the guest supports ssd.  In that case hercules shutdown will
be delayed until the guest has shutdown or a 2nd quit command is
given. "ssd now" will signal the guest immediately, without
asking for confirmation.
```

## `start`

Start CPU (or printer/punch device if argument given)

```text
Entering the 'start' command by itself starts the target cpu if it
is currently stopped. Entering the 'start <devn>' command will press
the specified printer or punch device's virtual start button. Use the
'cpu' command beforehand to choose which processor you wish to start.
```

## `startall`

Start all CPU's

## `stop`

Stop CPU (or printer/punch device if argument given)

```text
Entering the 'stop' command by itself stops the target cpu if it is
currently running. Entering the 'stop <devn>' command will press the
specified printer or punch device's virtual stop button, usually causing
an INTREQ (Intervention Required) status. Use the 'cpu' command before
issuing the stop command to choose which processor you wish to stop.
```

## `stopall`

Stop all CPU's

## `store`

Store CPU status at absolute zero

## `suspend`

Suspend hercules

## `symptom`

Alias for traceopt

## `sysclear`

System Clear Reset manual operation

```text
Performs the System Reset Clear manual control function. Same as
the "sysreset clear" command. Clears main storage to 0, and all
registers, control registers, etc.. are reset to their initial value.
At this point, for architecture modes OTHER than z/Arch, the system is
essentially in the same state as it was when it was first powered on.

For z/Arch architecture mode, essentially the same thing happens except
that your architecture mode is reset to ESA/390 mode in preparation for
the system being IPLed.
```

## `sysepoch`

Set sysepoch parameter

## `sysgport`

Define SYSG console port

## `sysreset`

System Reset manual operation

```text
Performs the System Reset manual control function. Without any arguments
or with the "normal" argument then only a CPU and I/O subsystem reset
are performed. When the "clear" argument is given then this command is
identical in functionality to the "sysclear" command.
```

## `t`

Set tracing range or Query tracing

```text
Format:

     "t [addr-addr]"
     "t [addr:addr]"
     "t [addr.length]"

Sets the instruction tracing address range, which is totally separate
from the instruction stepping and breaking address range.

With or without an address range, the 't' command displays whether
instruction tracing is on or off, and the address range, if any.

The 't' command by itself does NOT activate instruction tracing.
Use the 't+' command to activate instruction tracing.  Use 't 0'
to remove the address range causing all addresses to be traced.
```

## `t+`

Turn instruction tracing ON for all CPUs

```text
Format:   "t+ [addr-addr]".    Activates instruction tracing.

An address range can be specified as for the "t" command, else the
existing address range is used. If there is no address range (or was
specified as 0) then all instructions will be traced. Please note that
the "t+" command affects ALL cpus.
```

## `t+-`

Automatic instruction tracing

```text
Format:  "t+-    [ BEG=<instrcount>   AMT=num ]"

Automatically activates and deactivates instruction tracing based on
the values provided.

Once the system-wide instruction count value (displayed at the bottom
of the screen) becomes greater or equal to the specified 'BEG=' value
tracing is automatically activated (as if the 't+' command were given)
and remains active until either at least 'AMT' instructions are traced
or tracing is explicitly deactivated via the 't-' command.

Note that instruction counts reported by Hercules are approximate and
should not be relied on for accuracy.  Also note automatic tracing only
checks the instruction count approximately once every 257 instructions
or so and introduces a performance penalty when enabled.

Using either of the 't+' or 't-' commands will disable/reset automatic
tracing.  Enter the 't+-' command by itself (without any arguments) to
display the current settings.
```

## `t-`

Turn instruction tracing OFF for all CPUs

## `t?`

Query instruction tracing

```text
Format: "t?" displays whether instruction tracing is ON or OFF
and the address range if any.
```

## `tf`

Define trace-to-file parameters

```text
Format:

   tf  [ OFF | ON ] [ "FILE=filename" ] [ MAX=nnnS ] [ STOP | NOSTOP ]

Defines the parameters for instruction and/or ccw tracing to an output
file. Note that this command only enables/disables tracing to a file;
you will still need to enable instruction and/or ccw tracing separately
via the 't+' and/or 't+dev' command(s).

ON or OFF enables or disables tracing to a file. If ON is specified
then FILE= is required if not already defined by a previous command.
Enclose the entire option name and value within double quotes if it
contains any blanks (e.g. "FILE=my trace file").

MAX= specifies the desired maximum size the trace file is allowed to
grow to. Specify the value as "nnnM" for megabytes or "nnnG" for
gigabytes, where 'nnn' is the maximum number of megabytes/gigabytes
in size the file is allowed to grow to. Once the maximum is reached,
both tracefile tracing as well as all instruction and ccw tracing are
disabled. This prevents instruction and/or ccw tracing from continuing
to be traced but to the hardware panel instead once the limit has been
reached. Use the NOSTOP option to disable this behavior and allow the
instruction and/or ccw tracing to continue, but to the hardware panel
instead once the limit has been reached. The default is STOP/NOCONT.

OPEN/CLOSE or NOCONT/CONT may be used in lieu of ON/OFF or STOP/NOSTOP.
Specify the command without any arguments to display current values.
```

## `threads`

Display internal threads list

```text
Format:  "threads [ALL|WAITING|tid] [SORT NAME|TID|{WHEN|TIME|TOD}|{WHERE|LOC}]"
```

## `timerint`

Display or set timers update interval

```text
Specifies the internal timers update interval, in microseconds.
This parameter specifies how frequently Hercules's internal
timers-update thread updates the TOD Clock, CPU Timer, and other
architectural related clock/timer values.

When the z/Arch Transactional-Execution Facility (073_TRANSACT_EXEC)
is not installed or enabled, the minimum and default intervals are 1
and 50 microseconds respectively, which strikes a reasonable balance
between clock accuracy and overall host performance.

When the z/Arch Transactional-Execution Facility *is* installed and
enabled the minimum and default intervals are 200 and 400 microseconds.

The maximum allowed interval is  microseconds (one microsecond
less than one second).

Also note that due to host system limitations and/or design, some
hosts may round up and/or coalesce short microsecond intervals to a
much longer millisecond interval instead.

CAUTION! While lower TIMERINT values MAY help increase the accuracy
of your guest's TOD Clock and CPU Timer values, it could also have a
SEVERE NEGATIVE IMPACT on host operating system performance as well.
You should exercise EXTREME CAUTION when choosing your TIMERINT value
in relationship to the actual process priority (nice value) of the
Hercules process itself.
```

## `tlb`

Display TLB tables

## `toddrag`

Display or set TOD clock drag factor

## `todprio`

(deprecated)

```text
This command is no longer supported and and will be removed in the future.
```

## `traceopt`

Instruction and/or CCW trace display option

```text
Format: "TRACEOPT [TRADITIONAL|REGSFIRST|NOREGS] [NOCH9OFLOW]".
Determines how the registers are displayed during instruction tracing
and stepping and/or whether CCW tracing of printer channel-9 overflow
unit-checks should be suppressed. Entering the command with no arguments
displays the current settings. The default is TRADITIONAL.
```

## `tt32`

Control/query CTCI-WIN functionality

```text
Format:  "tt32   debug | nodebug | stats <devnum>".

Enables or disables global CTCI-WIN debug tracing
or displays TunTap32 stats for the specified CTC device.
```

## `txf`

Transactional-Execution Facility tracing

```text
Format:

   txf  [0 | STATS | [INSTR] [U] [C] [GOOD] [BAD] [TDB] [Pages|Lines]
        [WHY hhhhhhhh] [TAC nnn] [TND nn] [CPU nnn] [FAILS nn] ]

Where:

   0       Disables all txf tracing.

   STATS   Display statistics.

   INSTR   Enables instruction tracing of ONLY transactions.
           Either 'U' or 'C' or both must also be specified.
           Default is both. Use 't+' to activate the tracing.

   U       Enables tracing of unconstrained transactions.
   C       Enables tracing of constrained transactions.

   GOOD    Enables tracing of successful transactions.
           The keyword 'SUCCESS' is also accepted.

   BAD     Enables tracing of unsuccessful transactions.
           The keyword 'FAIL'or 'FAILURE' is also accepted.

   TDB     Displays an unsuccessful transaction's TDB.
   PAGES   Displays a transaction's page map information.
   LINES   Displays a page map's cache line information.

   WHY     Trace only when why abort is any of mask hhhhhhhh.
   TAC     Trace only when abort code = nnn.
   TND     Trace only when nesting depth >= nn.
   CPU     Trace only when transaction executes on CPU nnn.
   FAILS   Trace only when abort count >= nn.

Enter 'txf' by itself to display the current options. Use 'txf 0'
to disable all txf tracing. If 'INSTR' is not specified then only
the results of transactions are traced. If any option other than
'U' or 'C' is also specified with 'INSTR' then both instructions
and transaction results are traced. Note: 'txf INSTR' does not by
itself enable instruction tracing. Use the 't+' command to do that.
WHY masks are #defined in source file transact.h. A common WHY mask
is 0xC000FFFF to detect unexpected aborts.
```

## `tzoffset`

Set tzoffset parameter

## `t{+/-}CKD [devnum]`

Turn Search Key tracing ON/OFF for device

## `t{+/-}CPU [cpunum]`

Turn instruction tracing ON/OFF for CPU(s)

## `t{+/-}dev`

Turn ORB and CCW tracing ON/OFF for device

## `u`

Disassemble storage

```text
Format: "u [R|V|P|H]addr[.len]" or "u [R|V|P|H]addr[-addr2]" to
disassemble up to 64K of storage beginning at address 'addr' for length
'len' or to address 'addr2'. The optional R, V, P or H address prefix
forces Real, Virtual, Primary, or Home Space address translation mode
instead of using the current PSW mode, which is the default.
```

## `uptime`

Display how long Hercules has been running

## `v`

Display or alter virtual storage

```text
Format: "v [P|S|H]addr[.len]" or "v [P|S|H]addr[-addr2]" to display
up to 64K of virtual storage, or "v [P|S|H]addr=value" to alter up to
32 bytes of virtual storage, where 'value' is either a string of up to 32
pairs of hex digits, or a string of up to 32 characters enclosed in single
or double quotes. The optional P, S or H address prefix character forces
Primary, Secondary or Home Space address translation mode instead of using
the current PSW mode, which is the default.
```

## `version`

Display version information

## `vr`

Display or alter vector registers

```text
Format: "vr [nn=xxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxx]" where 'nn' is the vector
number (0 to 31) and 'xxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxx' is the register value
in hexadecimal (1-32 hex digits for 128-bit). Enter "vr" by itself to display
the register values without altering them.
```

## `xpndsize`

Define/Display xpndsize parameter

```text
Format: xpndsize [ mmmm | nnnS [ lOCK | unlOCK ] ]
        mmmm    - define expanded storage size mmmm Megabytes

        nnnS    - define expanded storage size nnn S where S is the multiplier
                  M = 2**20 (mega/mebi)
                  G = 2**30 (giga/gibi)
                  T = 2**40 (tera/tebi)

      (none)    - display current mainsize value

        lOCK    - attempt to lock storage (pages lock by host OS)
        unlOCK  - leave storage unlocked (pagable by host OS)

 Note: Multiplier 'T' is not available on 32bit machines
       Expanded storage is limited to 1G on 32bit machines
```

## `yroffset`

Set yroffset parameter

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/cmdtab.h">cmdtab.h</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
