[mide](../README.md) / [core](README.md) / **setfile**

# mide.core.setfile

a settings file as the editor changes it: its text read from the tab it is open in or
from the disk, and put back where it came from

Source: [`src/core/setfile.mach`](../../../src/core/setfile.mach)

Uses types from [`mide.core.config`](config.md).

| Functions | |
| :--- | :--- |
| [`read`](#read) | the text of the file changes go to: the open document's when it is open, the file's, or a new file's when there is none yet |
| [`write`](#write) | put the changed text where it came from |
| [`put`](#put) | set one setting in a settings file, leaving the rest of it as it is written |
| [`own_map`](#own_map) | what a map setting holds in one settings file alone, over what it starts as |
| [`put_pair`](#put_pair) | map one key of a map setting in a settings file, the map's other keys as the file has them |
| [`item_put`](#item_put) | set or take away a key of one item of an array of tables in a settings file, as a key of one [[task]], the rest of the file as it is written |
| [`item_cut`](#item_cut) | take away one item of an array of tables in a settings file, whole |

---

## Functions

### read

```mach
pub fun read(a: *App, path: str, out: *Bytes) *Doc
```

the text of the file changes go to: the open document's when it is open, the file's,
or a new file's when there is none yet

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `out` | receives its text |
| **returns** | the document it is open in, or nil |

### write

```mach
pub fun write(a: *App, path: str, d: *Doc, t: *Bytes) bool
```

put the changed text where it came from. the caller reads the settings again

a file open in a tab is changed through its document and saved, so the tab and the disk
never part. text that is no longer a settings file at all is not written.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `d` | the document it is open in, or nil |
| `t` | its new text |
| **returns** | whether it was written |

### put

```mach
pub fun put(a: *App, path: str, section: str, key: str, value: str) bool
```

set one setting in a settings file, leaving the rest of it as it is written

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `section` | the table the setting is in |
| `key` | its name there |
| `value` | its value, as a file holds it |
| **returns** | whether it was written |

### own_map

```mach
pub fun own_map(a: *App, path: str, from: mide.core.config.Source, section: str, key: str, out: *Vector[Pair])
```

what a map setting holds in one settings file alone, over what it starts as

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `from` | whose file it is |
| `section` | the table the setting is in |
| `key` | its name there |
| `out` | receives a copy of the map, empty when the file cannot be read as settings |

### put_pair

```mach
pub fun put_pair(a: *App, path: str, from: mide.core.config.Source, section: str, key: str, k: str, v: str) bool
```

map one key of a map setting in a settings file, the map's other keys as the file has them

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `from` | whose file it is |
| `section` | the table the setting is in |
| `key` | its name there |
| `k` | the key of the map |
| `v` | what it maps to |
| **returns** | whether it was written |

### item_put

```mach
pub fun item_put(a: *App, path: str, array: str, name: str, key: str, value: str) bool
```

set or take away a key of one item of an array of tables in a settings file, as a key of
one [[task]], the rest of the file as it is written

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `array` | the array, as task |
| `name` | the item's name |
| `key` | the key |
| `value` | its value as the file writes it, or nil to take the key away |
| **returns** | whether the file has the item and was written |

### item_cut

```mach
pub fun item_cut(a: *App, path: str, array: str, name: str) bool
```

take away one item of an array of tables in a settings file, whole

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `array` | the array |
| `name` | the item's name |
| **returns** | whether the file had it and was written |

