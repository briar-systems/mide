[mide](../README.md) / [core](README.md) / **folders**

# mide.core.folders

the folders a window has open, and how the paths in them are named and typed

a window has one folder or several, in an order, and nothing here is of one folder only. the
first is the one a window is known by. no folder is within another.

a path is named by the end of itself: with one folder open, by what is after the folder, and
with several, by that with the folder's own name before it, as loom/src/lib.mach. two folders
whose names are the same are told apart by as much of what is above them as it takes, as
ann/loom and briar/loom. so a name is always borrowed from its path, and `whole` gives the
path back for any name.

Source: [`src/core/folders.mach`](../../../src/core/folders.mach)

Uses types from [`mide.core.config`](config.md), [`mide.sys.watch`](../sys/watch.md).

| Type | | |
| :--- | :--- | :--- |
| [`Folder`](#folder) | `rec` | one folder |
| [`Folders`](#folders) | `rec` | the folders of a window |

| Functions | |
| :--- | :--- |
| [`init`](#init) | |
| [`unset`](#unset) | forget the settings read for a folder |
| [`free`](#free) | |
| [`dir`](#dir) | where a folder's names are typed under: itself, or the working directory while none was opened |
| [`widen`](#widen) | have the one folder of a window none was opened in be the project around it |
| [`first`](#first) | the folder a window is known by |
| [`of`](#of) | which folder a path is in, or is |
| [`has`](#has) | whether a folder is one of the list |
| [`refusal`](#refusal) | why a folder cannot be one of the list, or nil when it can |
| [`add`](#add) | add a folder after the others |
| [`remove`](#remove) | take a folder out of the list, the first being the last worked in when that one goes |
| [`part`](#part) | where the part of a path that ends before a place starts, or 0 when there is none before it |
| [`title`](#title) | a folder's name, borrowed from its path |
| [`heading`](#heading) | what the folders are called together, appended: the project's name, or their own when they are none |
| [`name`](#name) | a path as the interface names it, or the whole of it when it is in no folder |
| [`whole`](#whole) | the whole path of a name, or of what was typed for one |
| [`ends`](#ends) | whether a path ends with some whole parts |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` |  |

## Types

### Folder

```mach
pub rec Folder {
    path:    str;
    from:    usize;
    project: str;
    speaks:  usize;
    cfg:     *mide.core.config.Config;
    set_at:  str;
    set_as:  Stamp;
    look:    *mide.sys.watch.Look;
}
```

one folder

| Field | Type | |
| :--- | :--- | :--- |
| `path` | `str` | where it is, absolute, owned |
| `from` | `usize` | where in its path its name starts, the name being the rest |
| `project` | `str` | the project around it, the nearest folder up holding a root mark of a language, owned, or nil |
| `speaks` | `usize` | the language that is a project of, or language.NONE |
| `cfg` | `*mide.core.config.Config` | the settings of what is in it, owned, or nil for the first, whose settings are the window's |
| `set_at` | `str` | the settings file of its own they were read from, owned, or nil |
| `set_as` | `Stamp` | that file as it was when it was read |
| `look` | `*mide.sys.watch.Look` | the watch on it, or nil |

### Folders

```mach
pub rec Folders {
    list:   Vector[Folder];
    here:   str;
    opened: bool;
    last:   usize;
    turn:   u64;
}
```

the folders of a window

| Field | Type | |
| :--- | :--- | :--- |
| `list` | `Vector[Folder]` | the folders, one at the least once the window is up |
| `here` | `str` | the folder paths are named under and typed against while no folder was opened, which is the working directory, owned |
| `opened` | `bool` | the folders were opened as folders. not, for a window on a file or on nothing, whose one folder is the project or the folder around the file |
| `last` | `usize` | the place of the one a document was last shown from |
| `turn` | `u64` | how many times the list has changed, for what goes by it |

## Functions

### init

```mach
pub fun init(f: *Folders)
```

### unset

```mach
pub fun unset(one: *Folder)
```

forget the settings read for a folder

### free

```mach
pub fun free(f: *Folders)
```

### dir

```mach
pub fun dir(f: *Folders, at: usize) str
```

where a folder's names are typed under: itself, or the working directory while none was opened

### widen

```mach
pub fun widen(f: *Folders)
```

have the one folder of a window none was opened in be the project around it

### first

```mach
pub fun first(f: *Folders) *Folder
```

the folder a window is known by

### of

```mach
pub fun of(f: *Folders, path: str) usize
```

which folder a path is in, or is

| Parameter | |
| :--- | :--- |
| `path` | the whole path, or nil |
| **returns** | the folder's place in the list, or NONE |

### has

```mach
pub fun has(f: *Folders, path: str) bool
```

whether a folder is one of the list

### refusal

```mach
pub fun refusal(f: *Folders, path: str) str
```

why a folder cannot be one of the list, or nil when it can

### add

```mach
pub fun add(f: *Folders, path: str) usize
```

add a folder after the others

| Parameter | |
| :--- | :--- |
| `path` | where it is, absolute, copied. `refusal` has nothing against it |
| **returns** | its place |

### remove

```mach
pub fun remove(f: *Folders, at: usize)
```

take a folder out of the list, the first being the last worked in when that one goes

### part

```mach
pub fun part(path: str, end: usize) usize
```

where the part of a path that ends before a place starts, or 0 when there is none before it

### title

```mach
pub fun title(one: *Folder) str
```

a folder's name, borrowed from its path

### heading

```mach
pub fun heading(f: *Folders, project: str, out: *Bytes)
```

what the folders are called together, appended: the project's name, or their own when they
are none

| Parameter | |
| :--- | :--- |
| `project` | the project's name, or nil |
| `out` | receives it |

### name

```mach
pub fun name(f: *Folders, path: str) str
```

a path as the interface names it, or the whole of it when it is in no folder

| Parameter | |
| :--- | :--- |
| `path` | the whole path |
| **returns** | the name, borrowed from it |

### whole

```mach
pub fun whole(f: *Folders, given: str, at: usize) str
```

the whole path of a name, or of what was typed for one

with several folders a name that starts with none of theirs is under the one given.

| Parameter | |
| :--- | :--- |
| `given` | the name, or a whole path |
| `at` | the folder being worked in |
| **returns** | the path, owned by the caller |

### ends

```mach
pub fun ends(path: str, tail: str) bool
```

whether a path ends with some whole parts

