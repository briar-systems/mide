[mide](../README.md) / [ext](README.md) / **load**

# mide.ext.load

an extension's program, compiled and run

the program starts at main.mevl in the extension's folder. it is compiled here from its
source, never taken as a compiled image, so it can do only what the language allows, and
the mide.* modules it uses are the editor's own text, which a file of the extension
cannot stand in for. a program that only adds data, as a language is, is let go once it
has run, and one that left something to call is kept to be called.

Source: [`src/ext/load.mach`](../../../src/ext/load.mach)

Uses types from [`mide.ext.host`](host.md).

| Type | | |
| :--- | :--- | :--- |
| [`Way`](#way) | `rec` | how an extension's program is loaded |

| Functions | |
| :--- | :--- |
| [`same`](#same) | whether text of a length is a word |
| [`declare`](#declare) | write what a script can use of the editor to a folder, as mide/\<module>.mevl, for a tool that reads scripts to find where the editor's own programs do |
| [`stop`](#stop) | take away everything an extension added and end its program |
| [`begin`](#begin) | compile and run a program of an extension, in place of the one it was running, in a vm made as every extension's is |
| [`start`](#start) | compile and run an extension's program, in place of the one it was running |
| [`compile`](#compile) | compile an extension's program as start loads it, against the same mide.* and natives with what it is held from refused, and run none of it |
| [`holds`](#holds) | whether a folder holds an extension: a manifest in it |
| [`folders`](#folders) | the folders in a folder, by name, each as a full path to be freed by the caller |
| [`away`](#away) | take an extension out of play: ended, unwatched and not shown, its folder left as it is |
| [`again`](#again) | load an extension again, as its files changed |
| [`all`](#all) | load the extensions, deciding in this one place where each id loads from: every one installed, each in a folder of its account's, \<home>/\<account>/\<name>, but for one whose id a dev folder's manifest gives, which loads from that folder in its place |

---

## Types

### Way

```mach
pub rec Way {
    entry: str;
    limit: f64;
    out:   mevl.vm.Output;
    own:   bool;
}
```

how an extension's program is loaded. the editor loads it from main.mevl, and a tool may
from another of its files, as its own tests are. what it is given, the mide.* modules at
its api and the natives of whichever editor is attached, and where its uses are found are
the same either way

| Field | Type | |
| :--- | :--- | :--- |
| `entry` | `str` | the program's first file, a path in the extension's folder |
| `limit` | `f64` | the seconds it may run as it loads, 0 for as long as it takes |
| `out` | `mevl.vm.Output` | where what it writes goes, nil to keep it with the extension for a person to read |
| `own` | `bool` | the program is its author's own test, run by them on their own machine, which is given what an extension is held from, as a test reads its fixtures from disk |

## Functions

### same

```mach
pub fun same(text: *u8, n: usize, word: str) bool
```

whether text of a length is a word

### declare

```mach
pub fun declare(dir: str) bool
```

write what a script can use of the editor to a folder, as mide/\<module>.mevl, for a tool
that reads scripts to find where the editor's own programs do. a file that is there as
it should be is left alone

| Parameter | |
| :--- | :--- |
| `dir` | the folder |
| **returns** | whether every file is there |

### stop

```mach
pub fun stop(x: *Ext)
```

take away everything an extension added and end its program

### begin

```mach
pub fun begin(x: *Ext, way: Way) bool
```

compile and run a program of an extension, in place of the one it was running, in a vm
made as every extension's is

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| `way` | its first file, and how long it may run and where what it writes goes |
| **returns** | whether it loaded and ran, or runs on in the frames to come, which its loading says. when not, said holds why, and nothing of it is left |

### start

```mach
pub fun start(x: *Ext) bool
```

compile and run an extension's program, in place of the one it was running

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| **returns** | whether it loaded and ran, or runs on in the frames to come, after which loaded has the rest. when not, said holds why, and nothing of it is left |

### compile

```mach
pub fun compile(x: *Ext) bool
```

compile an extension's program as start loads it, against the same mide.* and natives
with what it is held from refused, and run none of it. its manifest is read again, and a
program it is running is left as it is

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| **returns** | whether a start would load it as far as its top level. when not, said holds why, in the words a start would say it |

### holds

```mach
pub fun holds(dir: str) bool
```

whether a folder holds an extension: a manifest in it

### folders

```mach
pub fun folders(dir: str) Vector[str]
```

the folders in a folder, by name, each as a full path to be freed by the caller

### away

```mach
pub fun away(x: *Ext)
```

take an extension out of play: ended, unwatched and not shown, its folder left as it is

### again

```mach
pub fun again(x: *Ext) bool
```

load an extension again, as its files changed. a dev one may now give another id, so
what it is in place of is decided again first

| Parameter | |
| :--- | :--- |
| `x` | the extension |
| **returns** | whether it loaded and ran |

### all

```mach
pub fun all(home: str, dev: *Vector[mide.ext.host.Place], fresh: bool)
```

load the extensions, deciding in this one place where each id loads from: every one
installed, each in a folder of its account's, \<home>/\<account>/\<name>, but for one whose
id a dev folder's manifest gives, which loads from that folder in its place. the
installed copy is set aside, kept on disk as it is, and loads again once no dev folder
holds its id

| Parameter | |
| :--- | :--- |
| `home` | the extensions folder, which need not be there, or nil for none |
| `dev` | the dev folders, each with its account |
| `fresh` | start again what is running already, where false starts only what is not |

