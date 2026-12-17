[mide](../README.md) / [core](README.md) / **runs**

# mide.core.runs

the runs and the tests: what the editor starts for a project, each named, kept in settings

    [[run]]
    name    = "game"
    program = "out/linux-x86_64/debug/bin/game"
    args    = ["--windowed"]
    dir     = "assets"
    env     = { LOG = "debug" }
    build   = false
    with    = ["server"]
    default = true

a run starts a program, a path in the project, a command, a command line, each with the
holes a tool's command line has, or an artifact, what the build last wrote of that name. with
none of them it starts what the build wrote. what is
built first is the language's build, nothing with build = false, or a command line given as
build. a [[test]] has the same shape, the language's test tool where it says neither, and
builds nothing first unless its build says to.

every settings file is read over the one before, and a run of a name an earlier file gave
replaces that one whole, never field by field, so what a file says of a run is all of it.
with names runs started before it, each in a terminal of its own, as a server for a
client, and theirs before them. they start as they are, with nothing built for them.
which run is chosen is the project's state and not a setting: a run marked default is the
one chosen until the user chooses another.

an extension can offer runs and tests for the folder, beneath every file: a run a file
names is that file's, and one an extension offers that no file names is the extension's.

Source: [`src/core/runs.mach`](../../../src/core/runs.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Build`](#build) | `def` | what is built before a run starts |
| [`Run`](#run) | `rec` | one run or test |
| [`Runs`](#runs) | `rec` | every run and every test, as the settings files have them |

| Functions | |
| :--- | :--- |
| [`make`](#make) | no runs and no tests |
| [`run_dnit`](#run_dnit) | release a run's text |
| [`free`](#free) | release every run and test |
| [`copy`](#copy) | a copy of a run, its own text |
| [`find`](#find) | the place of the run of a name, or NONE |
| [`chosen`](#chosen) | the run chosen: the one of the name chosen, else the last marked default, else none |
| [`alongside`](#alongside) | the runs started alongside a run or a test, in the order they start: each one's own before it, each once |
| [`starts_one`](#starts_one) | whether a run names no more than one of what it can start |
| [`read`](#read) | read a settings file's runs and tests over those of the files before it |
| [`offer`](#offer) | take what an extension offers in place of what it offered before |
| [`offered_by`](#offered_by) | what an extension offers, or nil when it offers nothing |
| [`withdraw`](#withdraw) | take away what an extension offered |
| [`all`](#all) | every run and test there is: those the files keep, over those extensions offer, a name a file gives hiding an offered one of that name, and among extensions the first to offer it |
| [`text`](#text) | append a run as a settings file holds it, a table of its own, as to keep it in another file |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` |  |
| `OFFERED` | `u8` | `255` | the from of a run an extension offered, past every config.Source |
| `BUILD_TOOL` | `Build` | `0` | the language's build |
| `BUILD_NONE` | `Build` | `1` | nothing |
| `BUILD_OWN` | `Build` | `2` | the run's own command line |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `offered` | `u64` | `1` | counts each change to what is offered, so a list made from it knows it is behind |

## Types

### Build

```mach
pub def Build: u8
```

what is built before a run starts

### Run

```mach
pub rec Run {
    name:     str;
    from:     u8;
    by:       str;
    build:    Build;
    builder:  Vector[str];
    program:  str;
    artifact: str;
    command:  Vector[str];
    args:     Vector[str];
    dir:      str;
    env:      Vector[Pair];
    with:     Vector[str];
    default:  bool;
}
```

one run or test

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it is called, owned, never empty |
| `from` | `u8` | the config.Source of the file it is from, or OFFERED |
| `by` | `str` | the id of the extension that offered it, owned, or nil for one a file names |
| `build` | `Build` | what is built before it starts |
| `builder` | `Vector[str]` | for BUILD_OWN, the command line, each owned |
| `program` | `str` | the program it starts, a path in the project, owned, or nil |
| `artifact` | `str` | the artifact whose file the build last wrote it starts, owned, or nil |
| `command` | `Vector[str]` | the command line it starts, each owned, empty for none |
| `args` | `Vector[str]` | arguments given after the program or the command, each owned |
| `dir` | `str` | the folder it starts in, under the project, owned, or nil for the project's |
| `env` | `Vector[Pair]` | names set in its environment, over the editor's own |
| `with` | `Vector[str]` | the names of runs started alongside it, each owned |
| `default` | `bool` | chosen until the user chooses another |

### Runs

```mach
pub rec Runs {
    runs:  Vector[Run];
    tests: Vector[Run];
}
```

every run and every test, as the settings files have them

| Field | Type | |
| :--- | :--- | :--- |
| `runs` | `Vector[Run]` | the [[run]] tables, in the order their names were first given |
| `tests` | `Vector[Run]` | the [[test]] tables, the same |

## Functions

### make

```mach
pub fun make() Runs
```

no runs and no tests

### run_dnit

```mach
pub fun run_dnit(r: *Run)
```

release a run's text

### free

```mach
pub fun free(rs: *Runs)
```

release every run and test

### copy

```mach
pub fun copy(r: *Run) Run
```

a copy of a run, its own text

### find

```mach
pub fun find(list: *Vector[Run], name: str) usize
```

the place of the run of a name, or NONE

### chosen

```mach
pub fun chosen(list: *Vector[Run], chosen: str) usize
```

the run chosen: the one of the name chosen, else the last marked default, else none

| Parameter | |
| :--- | :--- |
| `list` | the runs or the tests |
| `chosen` | the name the user chose, empty when they chose none of them, or nil when they have not chosen |
| **returns** | its place, or NONE |

### alongside

```mach
pub fun alongside(list: *Vector[Run], r: *Run, out: *Vector[usize], why: *Bytes) bool
```

the runs started alongside a run or a test, in the order they start: each one's own before
it, each once

| Parameter | |
| :--- | :--- |
| `list` | the runs the names are of |
| `r` | the run or test, one of list or not |
| `out` | receives their places in list, without r's own |
| `why` | receives why there are none, when a name is no run or names lead back to one |
| **returns** | whether they could be worked out |

### starts_one

```mach
pub fun starts_one(r: *Run) bool
```

whether a run names no more than one of what it can start

### read

```mach
pub fun read(rs: *Runs, t: *toml.value.Table, from: u8, problems: *Bytes)
```

read a settings file's runs and tests over those of the files before it

| Parameter | |
| :--- | :--- |
| `rs` | the runs so far |
| `t` | the file, parsed |
| `from` | its config.Source |
| `problems` | receives what is wrong in them |

### offer

```mach
pub fun offer(owner: u16, rs: Runs)
```

take what an extension offers in place of what it offered before

| Parameter | |
| :--- | :--- |
| `owner` | the extension |
| `rs` | its runs and tests, each from OFFERED and by it, which this takes |

### offered_by

```mach
pub fun offered_by(owner: u16) *Runs
```

what an extension offers, or nil when it offers nothing

### withdraw

```mach
pub fun withdraw(owner: u16)
```

take away what an extension offered

### all

```mach
pub fun all(kept: *Runs) Runs
```

every run and test there is: those the files keep, over those extensions offer, a name a
file gives hiding an offered one of that name, and among extensions the first to offer it

| Parameter | |
| :--- | :--- |
| `kept` | what the settings files have |
| **returns** | a copy of each, owned |

### text

```mach
pub fun text(r: *Run, key: str, out: *Bytes)
```

append a run as a settings file holds it, a table of its own, as to keep it in another file

| Parameter | |
| :--- | :--- |
| `r` | the run |
| `key` | "run" or "test" |
| `out` | receives the text |

