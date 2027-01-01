# LG: log functions

{{#include ../notices/messages.md}}

This page describes messages related to the log functions of the Hercules S/370, ESA/390, and z/Architecture emulator.

### Messages

#### <span id="HHCLG001E"></span> HHCLG001E Error redirecting stdout: *error*

Meaning
:   The stdout stream could not be redirected to the system logger, the error is described by *`error`*.

Issued by
:   logger.c, function logger_thread

#### <span id="HHCLG002E"></span> HHHCLG002E Error reading syslog pipe: *error*

Meaning
:   An error occurred while reading the syslog pipe. The error is described by *`error`*.

Issued by
:   logger.c, function logger_thread

#### <span id="HHCLG003E"></span> HHCLG003E Error writing hardcopy log: *error*

Meaning
:   The error as indicated by *`error`* occurred while writing the hardcopy log.

Issued by
:   logger.c, function logger_thread

#### <span id="HHCLG004E"></span> HHCLG004E Error duplicating stderr: *error*

Meaning
:   Stdout could not be redirected to stderr. The error is described by *`error`*.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG005E"></span> HHCLG005E Error duplicating stdout: *error*

Meaning
:   Stderr could not be redirected to stdout. The error is described by *`error`*.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG006E"></span> HHCLG006E Duplicate error redirecting hardcopy log: *error*

Meaning
:   The error described by *`error`* occurred whilst redirecting the hardcopy log.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG007S"></span> HHCLG007S Hardcopy log fdopen failed: *error*

Meaning
:   An attempt to open a stream for the hardcopy log failed. The error is described by *`error`*.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG008S"></span> HHCLG008S logbuffer malloc failed: *error*

Meaning
:   An instorage buffer for the system log could not be obtained. The error is described by *`error`*.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG009S"></span> HHCLG009S Syslog message pipe creation failed: *error*

Meaning
:   An attempt to create the pipe for the system logger failed. The error is described by *`error`*.

Action
:   Check that your firewall is not preventing Hercules from opening a listening pipe.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG012E"></span> HHCLG012E Cannot create logger thread: *error*

Meaning
:   An attempt to create the logger thread failed. *`error`* is the description of the error code returned by the pthread_create call.

Action
:   If the error is "No error" ensure that Hercules has been correctly linked with the pthread library.

Issued by
:   logger.c, function logger_init

#### <span id="HHCLG014E"></span> HHCLG014E log not active

Meaning
:   A *log off* command was issued but there was no active log file.

Action
:   None.

Issued by
:   logger.c, function log_sethrdcpy

#### <span id="HHCLG015I"></span> HHCLG015I log closed

Meaning
:   The active log file has been closed as a result of a *log off* command.

Action
:   None.

Issued by
:   logger.c, function log_sethrdcpy

#### <span id="HHCLG016E"></span> HHCLG016E Error opening logfile *filename*: *error*

Meaning
:   The new log file requested by a *log* command could not be opened. *`error`* is the description of the error code returned by the open call.

Action
:   Reissue the *log* command with the correct filename.

Issued by
:   logger.c, function log_sethrdcpy

#### <span id="HHCLG017S"></span> HHCLG017S log file fdopen failed for *filename*: *error*

Meaning
:   The logger was unable to obtain the file descriptor for the new log file requested by a *log* command. *`error`* is the description of the error code returned by the fdopen call.

Action
:   Reissue the *log* command with the correct filename.

Issued by
:   logger.c, function log_sethrdcpy

#### <span id="HHCLG018I"></span> HHCLG018I log switched to *filename*

Meaning
:   As a result of a *log* command the logger is now writing to the requested log file.

Action
:   None.

Issued by
:   logger.c, function log_sethrdcpy

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmslg.html">html/hercmslg.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
