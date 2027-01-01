# Configuration formats

{{#include ../notices/proposed.md}}

HyperHyperion will read four configuration formats. The file extension selects the format.

| Extension | Format |
| --- | --- |
| `.toml` | TOML. Use it for new files, because it permits comments and is easy to edit. |
| `.yaml`, `.yml` | YAML |
| `.json` | JSON |
| All others | [Hyperion configuration file](../guide/configuration-file.md), without changes |

## One machine in four formats

### Hyperion

```text
CPUSERIAL 002623
CPUMODEL  3090
ARCHLVL   z/Arch
NUMCPU    2
MAINSIZE  4G
LOADPARM  0120....
CNSLPORT  3270
MSGLEVEL  VERBOSE

000C    3505  cards/job.txt ascii
000E    1403  print00e.txt crlf
0120    3390  dasd/linux.cckd
0200.4  3270
```

### TOML

```toml
commands = ["msglevel verbose"]

[machine]
architecture = "z/Arch"
cpus = 2
main_storage = "4G"
serial = "002623"
model = "3090"
load_parameter = "0120...."

[console]
port = 3270

[[device]]
number = "000C"
type = "3505"
args = ["cards/job.txt", "ascii"]

[[device]]
number = "000E"
type = "1403"
args = ["print00e.txt", "crlf"]

[[device]]
number = "0120"
type = "3390"
args = ["dasd/linux.cckd"]

[[device]]
number = "0200"
count = 4
type = "3270"
```

### YAML

```yaml
commands: ["msglevel verbose"]
machine:
  architecture: z/Arch
  cpus: 2
  main_storage: 4G
  serial: "002623"
  model: "3090"
  load_parameter: "0120...."
console:
  port: 3270
device:
  - { number: "000C", type: "3505", args: [cards/job.txt, ascii] }
  - { number: "000E", type: "1403", args: [print00e.txt, crlf] }
  - { number: "0120", type: "3390", args: [dasd/linux.cckd] }
  - { number: "0200", count: 4, type: "3270" }
```

### JSON

```json
{
  "commands": ["msglevel verbose"],
  "machine": {
    "architecture": "z/Arch",
    "cpus": 2,
    "main_storage": "4G",
    "serial": "002623",
    "model": "3090",
    "load_parameter": "0120...."
  },
  "console": { "port": 3270 },
  "device": [
    { "number": "000C", "type": "3505", "args": ["cards/job.txt", "ascii"] },
    { "number": "000E", "type": "1403", "args": ["print00e.txt", "crlf"] },
    { "number": "0120", "type": "3390", "args": ["dasd/linux.cckd"] },
    { "number": "0200", "count": 4, "type": "3270" }
  ]
}
```

## Rules

- `args` contains the device options of Hyperion, in the same order.
- Put quotation marks around each device number. Without them, YAML can read `0009` or `00E0` as a number.
- Put console commands in the `commands` list. HyperHyperion runs them in order.

## Change the format of a file

The `config convert` command will change a file from one format to another. It will report data that it cannot keep, such as comments.
