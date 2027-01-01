# Build on FreeBSD

{{#include ../notices/background.md}}

## Contents
1. [Notes](#notes)
# Notes
Hercules has been built on FreeBSD 14.3 on amd64 using hercules-helper. This port has experimental (but, seemingly, working) QETH TUN support.


The following commandline was used:

CFLAGS='-I compat -I /usr/local/include' ~/hercules-helper/hercules-buildall.sh -v -p --flavor=sdl-hercules --git-branch=develop


Standard utilities as available in pkg were used. The build was tested as working using both clang 19, clang 20 and gcc 15.

 

Lennert Van Alboom 2025-09-02.

<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/readme/README.FreeBSD.md">readme/README.FreeBSD.md</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
