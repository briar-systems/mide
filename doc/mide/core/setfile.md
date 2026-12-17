[mide](../README.md) / [core](README.md) / **setfile**

# mide.core.setfile

a settings file as the editor changes it: its text read from the tab it is open in or
from the disk, and put back where it came from

Source: [`src/core/setfile.mach`](../../../src/core/setfile.mach)

| Functions | |
| :--- | :--- |
| [`read`](#read) | the text of the file changes go to: the open document's when it is open, the file's, or a new file's when there is none yet |
| [`write`](#write) | put the changed text where it came from |
| [`put`](#put) | set one setting in a settings file, leaving the rest of it as it is written |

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

