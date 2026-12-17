[mide](../README.md) / [ext](README.md) / **dev**

# mide.ext.dev

extensions loaded from the folders their authors work in

[extensions] dev in the user's settings names each folder, as a path or as account=path.
a folder holding extension.toml is one extension, and any other holds one in each of its
folders that does. each loads from where it is, in place of an installed one of its id.

its account is the one its git repository's origin names, as an index would have it, so
a clone of an installed extension is that extension, or local with no origin. account=
names it instead. a path is absolute, and an absolute path never begins with a name and
=, so the two are told apart.

Source: [`src/ext/dev.mach`](../../../src/ext/dev.mach)

Uses types from [`mide.ext.host`](host.md).

| Functions | |
| :--- | :--- |
| [`entry`](#entry) | write an entry of the list |
| [`folders`](#folders) | the extension folders a path holds, each owned: itself when it holds a manifest, else each folder in it that does, by name |
| [`origin`](#origin) | the url of a repository's origin, as its git config names it: the first url of [remote "origin"] |
| [`account`](#account) | whose an extension in a folder is: the account its git repository's origin names, or local when the folder is in no repository or its origin names no account |
| [`places`](#places) | the folders a dev list names, each with its account |
| [`places_dnit`](#places_dnit) | let go of the folders places gave |
| [`read`](#read) | the dev list a settings file's text gives |
| [`write`](#write) | set the dev list in a settings file's text, every other line left as it was written |
| [`listed`](#listed) | the dev list of the user's settings file, which the editor loads its extensions by before it reads the rest of them |
| [`set`](#set) | add a folder to [extensions] dev in the user's settings, or take one out |
| [`run`](#run) | `mide ext dev [--remove] [--as account] [path]`: add a folder to [extensions] dev, take one out, or with no path say each and the extensions it yields |

---

## Functions

### entry

```mach
pub fun entry(path: str, account: str, out: *Bytes)
```

write an entry of the list

| Parameter | |
| :--- | :--- |
| `path` | the folder, absolute |
| `account` | whose its extensions are, or nil for its origin's |
| `out` | receives the entry |

### folders

```mach
pub fun folders(path: str) Vector[str]
```

the extension folders a path holds, each owned: itself when it holds a manifest, else
each folder in it that does, by name

### origin

```mach
pub fun origin(t: *u8, n: usize, out: *Bytes) bool
```

the url of a repository's origin, as its git config names it: the first url of
[remote "origin"]

| Parameter | |
| :--- | :--- |
| `t` | the config's text |
| `n` | its length |
| `out` | receives the url |
| **returns** | whether it names one |

### account

```mach
pub fun account(dir: str, out: *Bytes)
```

whose an extension in a folder is: the account its git repository's origin names, or
local when the folder is in no repository or its origin names no account

| Parameter | |
| :--- | :--- |
| `dir` | the folder |
| `out` | receives the account |

### places

```mach
pub fun places(list: *Vector[str], out: *Vector[mide.ext.host.Place], why: *Bytes)
```

the folders a dev list names, each with its account

| Parameter | |
| :--- | :--- |
| `list` | the entries |
| `out` | receives the folders, each owned, for places_dnit |
| `why` | receives what in the list names no extension |

### places_dnit

```mach
pub fun places_dnit(v: *Vector[mide.ext.host.Place])
```

let go of the folders places gave

### read

```mach
pub fun read(t: *Bytes, out: *Vector[str]) bool
```

the dev list a settings file's text gives

| Parameter | |
| :--- | :--- |
| `t` | the text |
| `out` | receives the entries, each owned |
| **returns** | whether the text is a settings file |

### write

```mach
pub fun write(t: *Bytes, list: *Vector[str])
```

set the dev list in a settings file's text, every other line left as it was written

| Parameter | |
| :--- | :--- |
| `t` | the text |
| `list` | the entries |

### listed

```mach
pub fun listed(out: *Vector[str])
```

the dev list of the user's settings file, which the editor loads its extensions by
before it reads the rest of them

| Parameter | |
| :--- | :--- |
| `out` | receives the entries, each owned |

### set

```mach
pub fun set(full: str, whose: str, remove: bool, added: *Bytes, why: *Bytes) bool
```

add a folder to [extensions] dev in the user's settings, or take one out. an entry of the
same path is replaced, so a folder is named once

| Parameter | |
| :--- | :--- |
| `full` | the folder, absolute |
| `whose` | the account its extensions are, or nil for its origin's |
| `remove` | take it out |
| `added` | receives the entry written, when one is |
| `why` | receives why the settings are not changed |
| **returns** | whether they are |

### run

```mach
pub fun run(args: *str, n: usize) i64
```

`mide ext dev [--remove] [--as account] [path]`: add a folder to [extensions] dev, take
one out, or with no path say each and the extensions it yields

| Parameter | |
| :--- | :--- |
| `args` | the words after `dev` |
| `n` | how many |
| **returns** | the exit status |

