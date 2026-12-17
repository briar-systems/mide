[mide](../README.md) / [core](README.md) / **disk**

# mide.core.disk

disk: a document against the file it was read from

a document remembers its file as it was when the two last matched, read or written. a
file that is no longer that was changed by something else, and reload reads it over the
document as one change, so the cursors stay near where they were and undo takes it back.

Source: [`src/core/disk.mach`](../../../src/core/disk.mach)

| Functions | |
| :--- | :--- |
| [`stamp`](#stamp) | a file as it is on disk now |
| [`same`](#same) | whether two readings are of one state of a file |
| [`speak`](#speak) | find a document's language again, from its name and its first line |
| [`matched`](#matched) | note that a document is what its file holds now, as it is after a read or a write, and watch the file it has now |
| [`reload`](#reload) | read a document's file over it |
| [`overlay`](#overlay) | put a file's bytes over a document as one change, which undo takes back, the cursors staying near where they were |

---

## Functions

### stamp

```mach
pub fun stamp(path: str) Stamp
```

a file as it is on disk now

### same

```mach
pub fun same(a: Stamp, b: Stamp) bool
```

whether two readings are of one state of a file

### speak

```mach
pub fun speak(d: *Doc)
```

find a document's language again, from its name and its first line

### matched

```mach
pub fun matched(d: *Doc)
```

note that a document is what its file holds now, as it is after a read or a write, and
watch the file it has now

### reload

```mach
pub fun reload(d: *Doc) bool
```

read a document's file over it

| Parameter | |
| :--- | :--- |
| `d` | the document, which has a path |
| **returns** | whether the file was read. the document is then what the file holds, and saved |

### overlay

```mach
pub fun overlay(d: *Doc, data: *u8, n: usize)
```

put a file's bytes over a document as one change, which undo takes back, the cursors staying
near where they were

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `data` | the bytes, as a file holds them |
| `n` | how many |

