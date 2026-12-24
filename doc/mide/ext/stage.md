[mide](../README.md) / [ext](README.md) / **stage**

# mide.ext.stage

the editor as `mide ext test` plays it: the side of the mide.* modules an extension
reaches, set behind the same boundary the editor that runs is, so the modules check and
mean what a program hands them as they always do. what it is asked it writes down, the
programs it is asked to start it answers from the script's fixtures, and its clock moves
only when the script waits. nothing runs, and no file is read or written.

Source: [`src/ext/stage.mach`](../../../src/ext/stage.mach)

Uses types from [`mide.core.config`](../core/config.md), [`mide.core.panels`](../core/panels.md), [`mide.ext.host`](host.md), [`mide.ext.load`](load.md).

| Type | | |
| :--- | :--- | :--- |
| [`Stage`](#stage) | `rec` | the stage, for one script at a time |

| Functions | |
| :--- | :--- |
| [`play`](#play) | play a script: load the extension on a stage, read the settings the script starts with, and take each step after, writing down what the extension does |
| [`run_file`](#run_file) | run a program of an extension on a stage, as its own tests are: made as every extension's is, from another of its files, with the stage's editor behind every mide.* it calls |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `FOLDER` | `str` | `"/work"` | the folder the editor is open on, which is no folder on disk |

## Types

### Stage

```mach
pub rec Stage {
    x:      *Ext;
    t:      *Trial;
    out:    Bytes;
    clock:  i64;
    joined: Vector[str];
    worked: usize;
    docs:   Vector[Open];
    pages:  Vector[*Doc];
    shown:  *Doc;
    views:  Vector[*mide.core.panels.Panel];
    drawn:  Vector[Drawn];
    status: Bytes;
    wanted: Vector[usize];
    asked:  mide.ext.host.Question;
    open:   bool;
    looks:  Vector[*Look];
    cfg:    mide.core.config.Config;
    file:   Bytes;
    why:    Bytes;
    focus:  *mide.core.panels.Panel;
    back:   *mide.core.panels.Panel;
}
```

the stage, for one script at a time

| Field | Type | |
| :--- | :--- | :--- |
| `x` | `*Ext` | the extension |
| `t` | `*Trial` | the script |
| `out` | `Bytes` | what the extension did, written down |
| `clock` | `i64` | milliseconds since the script began |
| `joined` | `Vector[str]` | the folders of the project after FOLDER, owned |
| `worked` | `usize` | which of them all was last worked in, 0 for FOLDER |
| `docs` | `Vector[Open]` | the documents open |
| `pages` | `Vector[*Doc]` | the pages the extension showed |
| `shown` | `*Doc` | the one being worked on, or nil |
| `views` | `Vector[*mide.core.panels.Panel]` | the panels on screen |
| `drawn` | `Vector[Drawn]` | each panel of the extension as it was last written down |
| `status` | `Bytes` | the status the extension kept as it was last written down |
| `wanted` | `Vector[usize]` | the commands asked for by name, run once the function that asked gives back |
| `asked` | `mide.ext.host.Question` | what the extension is asking, while open |
| `open` | `bool` | it is asking |
| `looks` | `Vector[*Look]` | the paths it watches |
| `cfg` | `mide.core.config.Config` | the settings |
| `file` | `Bytes` | the settings file, its table for the extension |
| `why` | `Bytes` | why a step could not be done |
| `focus` | `*mide.core.panels.Panel` | the view with the keyboard: the last a step acted in, or shown taking it |
| `back` | `*mide.core.panels.Panel` | the view that had it as lines were asked for, which has it again after |

## Functions

### play

```mach
pub fun play(x: *Ext, t: *Trial, out: *Bytes, why: *Bytes) bool
```

play a script: load the extension on a stage, read the settings the script starts
with, and take each step after, writing down what the extension does

| Parameter | |
| :--- | :--- |
| `x` | the extension, its folder set |
| `t` | the script |
| `out` | receives what it did |
| `why` | receives why the script could not be played: the extension did not load, or a step could not be done |
| **returns** | whether it was played |

### run_file

```mach
pub fun run_file(x: *Ext, way: mide.ext.load.Way, why: *Bytes) bool
```

run a program of an extension on a stage, as its own tests are: made as every extension's
is, from another of its files, with the stage's editor behind every mide.* it calls

| Parameter | |
| :--- | :--- |
| `x` | the extension, its folder set |
| `way` | the program's first file, in the extension's folder, where what it writes goes, and whether it is its author's own test |
| `why` | receives why it did not load or run |
| **returns** | whether it ran to its end |

