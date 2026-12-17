[mide](../README.md) / [lang](README.md) / **build**

# mide.lang.build

a build: a language's build tool run as a child, and what it writes read for problems

the tool's lines are read as its language says they are, each as it arrives, and the
build's end is reported once. a build that ends with a status other than 0 failed.

Source: [`src/lang/build.mach`](../../../src/lang/build.mach)

Uses types from [`mide.lang.language`](language.md), [`mide.lang.problems`](problems.md), [`mide.sys.proc`](../sys/proc.md).

| Type | | |
| :--- | :--- | :--- |
| [`Build`](#build) | `rec` | a build under way or done |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up with nothing built |
| [`start`](#start) | start a build |
| [`poll`](#poll) | read what the tool wrote since the last poll |
| [`stop`](#stop) | end a build under way |

---

## Types

### Build

```mach
pub rec Build {
    child:    mide.sys.proc.Child;
    running:  bool;
    raw:      Bytes;
    reader:   mide.lang.language.Reader;
    root:     str;
    out:      str;
    outs:     Vector[Pair];
    ok:       bool;
    errors:   usize;
    warnings: usize;
}
```

a build under way or done

| Field | Type | |
| :--- | :--- | :--- |
| `child` | `mide.sys.proc.Child` | the tool |
| `running` | `bool` | it has not finished |
| `raw` | `Bytes` | what it wrote and is not yet read as lines |
| `reader` | `mide.lang.language.Reader` | how its lines are read, a copy the build owns |
| `root` | `str` | the folder it runs in, owned |
| `out` | `str` | the file the last good build wrote, as an absolute path, or nil |
| `outs` | `Vector[Pair]` | each output it names by its artifact, to its absolute path |
| `ok` | `bool` | the last build succeeded |
| `errors` | `usize` | errors the last build reported |
| `warnings` | `usize` | warnings the last build reported |

## Functions

### init

```mach
pub fun init(b: *Build)
```

set up with nothing built

### start

```mach
pub fun start(b: *Build, argv: *Vector[str], root: str, reader: *mide.lang.language.Reader) bool
```

start a build

| Parameter | |
| :--- | :--- |
| `b` | the build, not running |
| `argv` | the tool's command line |
| `root` | the project's folder, copied |
| `reader` | how the tool's lines are read, copied |
| **returns** | whether the tool started |

### poll

```mach
pub fun poll(b: *Build, list: *mide.lang.problems.List) bool
```

read what the tool wrote since the last poll

| Parameter | |
| :--- | :--- |
| `b` | the build |
| `list` | receives the problems |
| **returns** | whether the build ended just now |

### stop

```mach
pub fun stop(b: *Build)
```

end a build under way

