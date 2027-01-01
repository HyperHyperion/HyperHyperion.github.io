# DT: dasdcat

{{#include ../notices/messages.md}}

This page describes the messages for the Hercules S/370, ESA/390, and z/Architecture emulator utility program `dasdcat`.

### Messages

#### <span id="HHCDT001E"></span> HHCDT001E failed to open image *filename*

Meaning
:   An error was ancountered trying to open the DASD image file named *`filename`*. A previous message described the error.

Action
:   Correct the error and rerun `dasdcat`.

Issued by
:   dasdcat.c, function main

#### <span id="HHCDT002E"></span> HHCDT002E Can't make 80 column card images from block length *length*

Meaning
:   A block read from the member specified is not a multiple of 80 characters long, and so cannot be split evenly into 80-character card images. The actual length read is *`length`*.

Action
:   Select a different member, or omit the `c` flag from the member specification.

Issued by
:   dasdcat.c, function do_cat_cards

#### <span id="HHCDT003E"></span> HHCDT003E Directory block byte count is invalid

Meaning
:   The length of a PDS directory block in the specified dataset is invalid. The PDS directory is corrupt, or the dataset is not a PDS.

Action
:   Make sure the dataset specified is a PDS (partitioned dataset). If it is, then the dataset is corrupt.

Issued by
:   dasdcat.c, function process_dirblk

#### <span id="HHCDT004E"></span> HHCDT004E non-PDS-members not yet supported

Meaning
:   This version of `dasdcat` does not support reading sequential datasets.

Action
:   Specify a PDS as input to `dasdcat`.

Issued by
:   dasdcat.c, function do_cat_nonpds

#### <span id="HHCDT005E"></span> HHCDT005E unknown dataset name option: '*option*'

Meaning
:   An invalid option was specified on the dataset name specification. Only the options `a` and `c` are valid.

Action
:   Remove the invalid option from the dataset name specification and rerun `dasdcat`.

Issued by
:   dasdcat.c, function do_cat

------------------------------------------------------------------------

If you have a question about Hercules, see the [Hercules Frequently-Asked Questions](../guide/faq.md) page.

------------------------------------------------------------------------

[![back](../images/back.gif)](index.md)

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/hercmsdt.html">html/hercmsdt.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
