# Terminals and Telnet

{{#include ../notices/stage-3.md}}

------------------------------------------------------------------------

Hercules Version 4 has been used with the following tn3270 and telnet applications. Click on each name to view settings and other considerations for using that application with Hercules.

- [x3270 / c3270 / wc3270 tn3270](#x3270) - Windows, Linux; no license fee
- [Tn3270 for the Macintosh](#OSXtn3270) - OS X (multiple versions); no license fee
- [Vista tn3270](#Vistatn3270) - Windows; nominal license fee
- [ZOC Terminal](#ZOCTerminal) - Windows, OS X; nominal license fee
- [PuTTY Telnet](#PuTTY) - Windows, Linux; no license fee

<!-- -->

- [Linux telnet](#nixtelnet) - The default Linux telnet client works well OOTB
- [Windows Telnet](#Windows) - Windows has been used, others are likely to work
- [Windows NT Telnet](#WindowsNT) - Windows NT only

The above list is neither an endorsement of those products nor a recommendation to use them. If wish to share your experience with a different telnet and/or tn3270 application, please post that experience to the [Hercules-390 discussion group](https://hercules-390.groups.io/g/group). Other telnet client applications that comply with the following RFCs should work.

Remember that **local echo** needs to be set on for telnet connections.

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<tbody>
<tr class="header">
<th>Telnet</th>
<th></th>
<th>tn3270</th>
</tr>
&#10;<tr class="odd">
<td><ul>
<li><a href="http://www.rfc-editor.org/info/rfc854">RFC854 Telnet Protocol Specification</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc855">RFC855 Telnet Option Specifications</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc1091">RFC1091 Telnet terminal-type option</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc1143">RFC1143 The Q Method of Implementing TELNET Option Negotiation</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc1572">RFC1572 Telnet Environment Option</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc1571">RFC1571 Telnet Environment Option Interoperability Issues</a></li>
</ul></td>
<td></td>
<td><ul>
<li><a href="http://www.rfc-editor.org/info/rfc856">RFC856 Telnet Binary Transmission</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc885">RFC885 Telnet end of record option</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc1576">RFC1576 TN3270 Current Practices</a></li>
<li><a href="http://www.rfc-editor.org/info/rfc2355">RFC2355 TN3270 Enhancements</a></li>
</ul></td>
</tr>
</tbody>
</table>

  

#### <span id="x3270"></span>x3270 / c3270 / wc3270

The x3270 family of tn3270 applications are available without charge from [x3270.bgp.nu](http://x3270.bgp.nu/). RPM's exist for many Linux distributions that use Redhat Package Manager files; [check here for a list](https://www.rpmfind.net/linux/rpm2html/search.php?query=x3270). It is also packaged for [Debian](https://packages.debian.org/search?keywords=x3270) and [Ubuntu](http://packages.ubuntu.com/search?keywords=x3270), and the .deb packages can often be used with other Debian-based Linux distributions. They are licensed under the BSD license as shown on the [x3270 license page](http://x3270.bgp.nu/license.html).

The packaged installation files available for Linux distributions are several minor releases older than the current stable release. You may wish to build x3270 from source even when an installation package exists for your Linux distribution. Build instructions for a variety of environments are in the Documentation - Miscellaneous page of the x3270 web site.

The x3270 family includes the following applications (there are additional applications in the family; visit the x3270 site):

- **x3270** - tn3270 for X11 servers driving graphical displays
- **c3270** - tn3270 for fixed-function character-mode terminals or telnet sessions
- **wc3270** - native Windows tn3270 application

Start an x3270 session and connect to Hercules with the following.

>     Windows: "c:\Program Files\wc3270\wc3270" -port nnnn -model 32xx-x hostname
>
>     Linux:   x3270 -port nnnn -model 32xx-x hostname
>         

Replace the port, model, and hostname options as follows.

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td>-port nnnn</td>
<td><p>This must match the port named in the Hercules configuration file CNSLPORT statement.</p></td>
</tr>
<tr class="even">
<td>-model 32xx-x</td>
<td><ul>
<li>3278-2 (a good second choice)</li>
<li>3278-3</li>
<li>3278-4</li>
<li>3278-5</li>
<li>3279-2 (recommended)</li>
<li>3279-3</li>
</ul>
<p>Unless you know that the application program running under Hercules to which you will attach supports large screen sizes, specify 3279-2 or 3278-2 to select a 24 x 80 screen size.</p>
<p>There's nothing wrong with a bit of trial and error here. Try other screen sizes to see what works. But start with a model 2.</p></td>
</tr>
<tr class="odd">
<td>hostname<br />
<br />
001f@hostname<br />
<br />
console@hostname</td>
<td><p>This identifies the ip address of the Hercules system and optionally the 3270 device in the Hercules configuration to which this session should connect.</p>
<p>You can specify a host name, IPv4 address, or IPv6 address.  Most commonly, you'll use localhost for the host name. </p>
<p>If a hexadecimal number is provided before the host name, the session will try to connect to that address in the Hercules configuration.</p>
<p>If a groupname is provided, the session will try to connect to any available 3270 device that names that group.</p>
<p>If no name or number is provided before the host name, the session will connect to any available 3270 device.</p></td>
</tr>
</tbody>
</table>

Example x3270 session startup command

>     Windows: "c:\Program Files\wc3270\wc3270" -port 3270 -model 3229-2 localhost
>
>     Linux:   x3270 -port 3270 -model 3229-2 localhost
>         

[Return to top of page](#)

  

#### <span id="OSXtn3270"></span>tn3270 for the Macintosh

Tn3270 for the Macintosh is available without charge from Brown University at <https://www.brown.edu/cis/tn3270/>. According to the web site as of May, 2016, the current version of this tn3270 application can be used with OS X 10.3.9 "Panther" through OS X 10.9 "Mavericks" on POWER PC and Intel-based systems.

Older versions of tn3270 exist for older Macintosh systems.

This author does not have access to a Mac and regrets being unable to provide configuration options.

[Return to top of page](#)

  

#### <span id="Vistatn3270"></span>Vista tn3270

Vista tn3270 is a Windows application written and maintained by Tom Brennan, and is used by members of the Hercules community. You can learn more about it at [Tom Brennan Software](http://www.tombrennansoftware.com/). The screenshots are worth a look.

Complete installation and setup instructions are included in the [Hercules Installation Guide](http://hercdoc.glanzmann.org/V400/HerculesInstallation.pdf) for Hercules Version 4 starting on page 123.

[Return to top of page](#)

  

#### <span id="ZOCTerminal"></span>ZOC Terminal

ZOC Terminal, available for Windows and Macintosh, is offered by Emtec Innovative Software and is used by members of the Hercules community. You can learn more about it at the [ZOC Terminal](http://www.emtec.com/zoc/) web site. The screenshots are worth a look.

This author does not have access to a Mac and regrets being unable to provide configuration options.

[Return to top of page](#)

  

#### <span id="PuTTY"></span>PuTTY Telnet

PuTTY version 0.67 has been tested on Windows and version 0.63 has been tested on Debian 8.4. Other recent versions of PuTTY should work as well.

PuTTY source and Windows builds are available without charge and can be obtained from [putty.org](http://www.putty.org). RPM's exist for many Linux distributions that use Redhat Package Manager files; [check here for a list](https://www.rpmfind.net/linux/rpm2html/search.php?query=putty). It is also packaged for [Debian](https://packages.debian.org/search?keywords=putty) and [Ubuntu](https://apps.ubuntu.com/cat/applications/oneiric/putty/), and the .deb packages can often be used on other linux distributions based on Debian. It is distributed under the MIT license, as shown on [PuTTY's license page](http://www.chiark.greenend.org.uk/~sgtatham/putty/licence.html).

The following options must be set for correct operation.  Click on the page name to open a screen shot in a new browser window:

> |                                                                                                                                                     |                      |                                                                              |
> |-----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|------------------------------------------------------------------------------|
> | Page                                                                                                                                                | Setting              | Value needed for Hercules                                                    |
> | [Session](https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/images/telnetputtysession.png)            | Port                 | Must match nnnn in the CNSLPORT statement in the Hercules configuration file |
> |                                                                                                                                                     | Connection type      | Select "Telnet"                                                              |
> | [Terminal](https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/images/telnetputtyterminal.png)          | Local echo           | Select "Force on"                                                            |
> |                                                                                                                                                     | Local line editing   | Select "Force on"                                                            |
> | [Connection - Data](https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/images/telnetputtyconndata.png) | Terminal-type string | Must be set to "ANSI"                                                        |

Other options may be set as you wish. Because mainframes that used printer-keyboards used continuous forms, and "scrolling back" through the console log meant thumbing through a stack of continuous forms paper, you may wish to set the size of the window and the lines of scroll back on the Windows page to accommodate your preferences.

[Return to top of page](#)

  

#### <span id="nixtelnet"></span>Linux telnet

Virtually all Linux distributions come with a default telnet client that should work well out of the box. No special configuration should be needed.

  

#### <span id="Windows"></span>Windows Telnet

The Telnet client included with Windows is known to have been used successfully with Hercules Version 4. The telnet clients included with Windows XP, Vista, 7, 8, 8.1 and 10 appear to all be the same program, so the you should be able to set up a connection using the information below. Please post any difficulties to the [Hercules-390 discussion group](https://hercules-390.groups.io/g/group), noting the symptoms, Windows version and error messages.

One settings change is needed to use the Windows Telnet client with Hercules Version 4: '**set localecho**'. The defaults for the remaining settings should work. Refer to the sample session below:

> ![Windows Telnet settings](../images/telnetwin.png)

Window size and scroll-back are controlled by the command prompt window that Telnet is running in. You can use the set logfile and set logging commands to record the Telnet session to a file.

It is difficult to set up a connection profile to pre-define the **localecho** setting, the window size, and scroll-back. For this reason, [PuTTY](#PuTTY) is probably a better choice.

[Return to top of page](#)

  

#### <span id="WindowsNT"></span>Windows NT Telnet

There are many reasons not to use Windows NT Telnet to connect to Hercules. Specifically:

- There are better solutions. [PuTTY](#PuTTY) for example.
- Windows NT Telnet is licensed by Microsoft for use only when you have a valid Windows NT license. If you find a copy floating around on the Internet, it's not properly licensed.
- If you do find it on the Internet, beware of the "gifts" that may have been added to the code.
- If you copy it from your NT installation CD, help does not work on Windows 10. And Hercules is not supported on Windows NT.

If, after all that, you decide to crank up your NT workstation to Telnet to Hercules on a more modern system, here's how you do it:

> <table>
> <colgroup>
> <col style="width: 50%" />
> <col style="width: 50%" />
> </colgroup>
> <tbody>
> <tr class="odd">
> <td><img src="../images/telnetwinntconnect.png" alt="Windows NT Telnet connect dialog" /></td>
> <td><p><em>Host Name:</em> You can use "@ccuu" following the host name to connect to a specific printer-keyboard address in the Hercules configuration file. Example:</p>
> <pre><code>                localhost@001f
>             </code></pre>
> <p><em>Port:</em> must match the value of the CNSLPORT statement in the Hercules configuration file. Although a drop-down box is shown, you can just type in a port number</p>
> <p><em>TermType:</em> must be ANSI.</p></td>
> </tr>
> <tr class="even">
> <td><img src="../images/telnetwinnttermpref.png" alt="Windows NT Telnet terminal preferences dialog" /></td>
> <td><p><em><strong>Local echo</strong></em> must be checked under <em>Terminal Options</em>.</p>
> <p><em>VT100/ANSI</em> must be selected for <em>Emulation</em>.</p></td>
> </tr>
> </tbody>
> </table>

[Return to top of page](#)


<p class="source">Converted from <a href="https://github.com/SDL-Hercules-390/hyperion/blob/e4b3c8b8a65cbbcaa81f41601ddfae5f99903c27/html/telnet.html">html/telnet.html</a> of Hyperion, copyright Roger Bowler and others. The format and the links are changed. <a href="../hyperion/license.html">Q Public License 1.0</a>.</p>
