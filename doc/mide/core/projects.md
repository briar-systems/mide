[mide](../README.md) / [core](README.md) / **projects**

# mide.core.projects

the projects: folders kept with where their work was left off, named in an index

    [[project]]
    name   = "mide"
    folder = "/home/ann/src/mide"
    state  = "mide.toml"

the index is projects.toml in mide's state folder, and each project's state is a file of
its own beside it under projects/. a folder is one project at most, and a name names one.
what the state holds and how it comes back is the kept module's: here is only which
folders are projects and where their state is.

Source: [`src/core/projects.mach`](../../../src/core/projects.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Project`](#project) | `rec` | one project |

| Functions | |
| :--- | :--- |
| [`project_dnit`](#project_dnit) | release a project's text |
| [`list_dnit`](#list_dnit) | release a list of projects |
| [`index_path`](#index_path) | the index's file, owned, or nil when no state folder is known |
| [`state_path`](#state_path) | a project's state file, owned, or nil when no state folder is known |
| [`settings_path`](#settings_path) | a project's own settings file, owned, or nil when no state folder is known |
| [`by_folder`](#by_folder) | the project of a folder, or NONE |
| [`by_name`](#by_name) | the project of a name, or NONE |
| [`add`](#add) | make a folder a project, or give the project it is a new name |
| [`remove`](#remove) | take a project out of the list |
| [`parse_text`](#parse_text) | read an index's text |
| [`text`](#text) | the text of an index |
| [`read`](#read) | read the index, which need not be there |
| [`write`](#write) | write the index whole, in place of what it held |
| [`bring`](#bring) | bring the projects kept in another state folder into this one, their files with them |
| [`of_folder`](#of_folder) | the project a folder is, read from the index |
| [`of_name`](#of_name) | the project of a name, read from the index |
| [`keep`](#keep) | make a folder a project in the index, or give the one it is a new name |
| [`rename`](#rename) | give a project of the index another name |
| [`delete`](#delete) | take a project out of the index and delete its state, the folder left a plain folder |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` |  |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `turn` | `u64` | `0` | moves each time this editor writes the index, for what shows it to read it again |

## Types

### Project

```mach
pub rec Project {
    name:   str;
    folder: str;
    file:   str;
}
```

one project

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it is called, owned |
| `folder` | `str` | the folder it is, absolute, owned |
| `file` | `str` | the name of its state file under projects/, owned |

## Functions

### project_dnit

```mach
pub fun project_dnit(p: *Project)
```

release a project's text

### list_dnit

```mach
pub fun list_dnit(list: *Vector[Project])
```

release a list of projects

### index_path

```mach
pub fun index_path() str
```

the index's file, owned, or nil when no state folder is known

### state_path

```mach
pub fun state_path(p: *Project) str
```

a project's state file, owned, or nil when no state folder is known

### settings_path

```mach
pub fun settings_path(p: *Project) str
```

a project's own settings file, owned, or nil when no state folder is known

it is the state file's name with .settings before .toml. a state file's stem has no dot,
so the two never name one file.

### by_folder

```mach
pub fun by_folder(list: *Vector[Project], folder: str) usize
```

the project of a folder, or NONE

### by_name

```mach
pub fun by_name(list: *Vector[Project], name: str) usize
```

the project of a name, or NONE

### add

```mach
pub fun add(list: *Vector[Project], name: str, folder: str) usize
```

make a folder a project, or give the project it is a new name

| Parameter | |
| :--- | :--- |
| `list` | the projects |
| `name` | its name, copied |
| `folder` | the folder, absolute, copied |
| **returns** | its index, or NONE when another folder's project has that name |

### remove

```mach
pub fun remove(list: *Vector[Project], at: usize)
```

take a project out of the list

### parse_text

```mach
pub fun parse_text(text: *u8, n: usize, out: *Vector[Project]) bool
```

read an index's text

| Parameter | |
| :--- | :--- |
| `text` | its bytes |
| `n` | how many |
| `out` | receives each project, owned. one that lacks a part, or repeats another's name or folder, is left out |
| **returns** | whether the text is TOML |

### text

```mach
pub fun text(list: *Vector[Project], out: *Bytes)
```

the text of an index

### read

```mach
pub fun read(out: *Vector[Project])
```

read the index, which need not be there

| Parameter | |
| :--- | :--- |
| `out` | receives each project, owned |

### write

```mach
pub fun write(list: *Vector[Project]) bool
```

write the index whole, in place of what it held

| Parameter | |
| :--- | :--- |
| `list` | every project |
| **returns** | whether it was written |

### bring

```mach
pub fun bring(from: str, to: str) bool
```

bring the projects kept in another state folder into this one, their files with them

the files are copied, then the index is written, and only then is anything deleted, so
one cut short leaves the other folder whole for the next. a folder that is a project here
already stays as it is in both.

| Parameter | |
| :--- | :--- |
| `from` | the other state folder, which need not be there |
| `to` | this one |
| **returns** | whether nothing failed. what could not be brought is still where it was |

### of_folder

```mach
pub fun of_folder(folder: str, out: *Project) bool
```

the project a folder is, read from the index

| Parameter | |
| :--- | :--- |
| `folder` | the folder, absolute |
| `out` | receives the project, owned, when it is one |
| **returns** | whether it is one |

### of_name

```mach
pub fun of_name(name: str, out: *Project) bool
```

the project of a name, read from the index

| Parameter | |
| :--- | :--- |
| `name` | the name |
| `out` | receives the project, owned, when there is one |
| **returns** | whether there is one |

### keep

```mach
pub fun keep(name: str, folder: str, out: *Project, why: *Bytes) bool
```

make a folder a project in the index, or give the one it is a new name

| Parameter | |
| :--- | :--- |
| `name` | the name |
| `folder` | the folder, absolute |
| `out` | receives the project, owned |
| `why` | receives why it was not made |
| **returns** | whether it was made and the index written |

### rename

```mach
pub fun rename(from: str, to: str, out: *Project, why: *Bytes) bool
```

give a project of the index another name

| Parameter | |
| :--- | :--- |
| `from` | its name |
| `to` | its new one |
| `out` | receives the project, owned |
| `why` | receives why it was not given it |
| **returns** | whether it was and the index written |

### delete

```mach
pub fun delete(name: str, why: *Bytes) bool
```

take a project out of the index and delete its state, the folder left a plain folder

| Parameter | |
| :--- | :--- |
| `name` | the project's name |
| `why` | receives why it was not |
| **returns** | whether it was |

