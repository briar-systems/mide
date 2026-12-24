[mide](../README.md) / [core](README.md) / **files**

# mide.core.files

the file tree: a directory read as it is opened, as the tree widget's source

every entry has a key hashed from its path, so the nodes a user opened stay open when the
tree is read again. a directory's children are listed the first time the widget asks for
them, directories first and each kind by name, and each listed directory is watched: when
its names change it alone is read again, and what it still holds keeps its entry and
everything read below it.

Source: [`src/core/files.mach`](../../../src/core/files.mach)

Uses types from [`mide.sys.watch`](../sys/watch.md).

| Type | | |
| :--- | :--- | :--- |
| [`Entry`](#entry) | `rec` | one file or directory |
| [`Tree`](#tree) | `rec` | a directory and what was read of it, or several |
| [`Walk`](#walk) | `rec` | a walk of the files under one folder or several, a directory at a time |

| Functions | |
| :--- | :--- |
| [`key`](#key) | the key of the entry with a path, whether or not it was read yet |
| [`init`](#init) | a tree over a directory, nothing of it read yet |
| [`show`](#show) | have a tree be of the folders a window has, read afresh |
| [`free`](#free) | release everything the tree holds |
| [`refresh`](#refresh) | read again every directory that was read, as after the editor itself moved files about |
| [`tend`](#tend) | read again the directories whose names changed |
| [`find`](#find) | the entry with a key, or nil |
| [`mark`](#mark) | draw one file in the accent |
| [`source`](#source) | the tree as the tree widget reads it |
| [`walk_begin`](#walk_begin) | start a walk, of nothing until it is given a folder |
| [`walk_into`](#walk_into) | give a walk a folder to go through, after those it has |
| [`walk_at`](#walk_at) | the directory a walk reads next, or nil when there is none |
| [`walk_step`](#walk_step) | read the next directory of a walk |
| [`walk_end`](#walk_end) | end a walk |
| [`walk`](#walk-1) | append every file under a folder, by its whole path, for a finder |

---

## Types

### Entry

```mach
pub rec Entry {
    key:    u64;
    path:   str;
    name:   str;
    dir:    bool;
    listed: bool;
    kids:   Vector[usize];
    look:   *mide.sys.watch.Look;
    seen:   Stamp;
}
```

one file or directory

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `u64` | its key in the tree, hashed from its path and never 0, or 0 for an entry that was buried |
| `path` | `str` | its whole path, owned |
| `name` | `str` | its last segment, borrowed from path |
| `dir` | `bool` | it is a directory |
| `listed` | `bool` | its children were read |
| `kids` | `Vector[usize]` | its children's indices in the tree's entries |
| `look` | `*mide.sys.watch.Look` | for a listed directory, the watch on its names |
| `seen` | `Stamp` | the directory as it was when its names were last read |

### Tree

```mach
pub rec Tree {
    entries: Vector[Entry];
    spare:   Vector[usize];
    marked:  u64;
}
```

a directory and what was read of it, or several

with several the root is no directory: it has no path, and its children are they.

| Field | Type | |
| :--- | :--- | :--- |
| `entries` | `Vector[Entry]` | every entry read so far, the root first |
| `spare` | `Vector[usize]` | the entries that were buried, each free to hold another |
| `marked` | `u64` | the key of the entry drawn in the accent, the file being worked on, or 0 |

### Walk

```mach
pub rec Walk {
    hidden: bool;
    dirs:   Vector[str];
    at:     usize;
    linked: Vector[std.filesystem.Identity];
}
```

a walk of the files under one folder or several, a directory at a time

a directory that is a link is entered the first time it is met and not again, however many
links lead to it, so links that go around end.

| Field | Type | |
| :--- | :--- | :--- |
| `hidden` | `bool` | directories whose names start with a dot are entered, all but GIT |
| `dirs` | `Vector[str]` | the directories found, by their whole paths, the folders among them |
| `at` | `usize` | the next of them to read |
| `linked` | `Vector[std.filesystem.Identity]` | what the links entered lead to, and the folders |

## Functions

### key

```mach
pub fun key(path: str) u64
```

the key of the entry with a path, whether or not it was read yet

### init

```mach
pub fun init(t: *Tree, root: str)
```

a tree over a directory, nothing of it read yet

| Parameter | |
| :--- | :--- |
| `t` | the tree |
| `root` | the directory's path, copied |

### show

```mach
pub fun show(t: *Tree, f: *Folders)
```

have a tree be of the folders a window has, read afresh

### free

```mach
pub fun free(t: *Tree)
```

release everything the tree holds

### refresh

```mach
pub fun refresh(t: *Tree)
```

read again every directory that was read, as after the editor itself moved files about

### tend

```mach
pub fun tend(t: *Tree) bool
```

read again the directories whose names changed

| Parameter | |
| :--- | :--- |
| **returns** | whether anything the tree shows is different |

### find

```mach
pub fun find(t: *Tree, key: u64) *Entry
```

the entry with a key, or nil. key 0 is the root

### mark

```mach
pub fun mark(t: *Tree, path: str)
```

draw one file in the accent

| Parameter | |
| :--- | :--- |
| `t` | the tree |
| `path` | the file's path, or nil for none |

### source

```mach
pub fun source(t: *Tree) loom.widgets.tree.Source
```

the tree as the tree widget reads it

| Parameter | |
| :--- | :--- |
| `t` | the tree, which must outlive the source |
| **returns** | the source |

### walk_begin

```mach
pub fun walk_begin(hidden: bool) Walk
```

start a walk, of nothing until it is given a folder

| Parameter | |
| :--- | :--- |
| `hidden` | enter the directories whose names start with a dot, all but git's own |
| **returns** | the walk, ended with walk_end |

### walk_into

```mach
pub fun walk_into(w: *Walk, root: str)
```

give a walk a folder to go through, after those it has

### walk_at

```mach
pub fun walk_at(w: *Walk) str
```

the directory a walk reads next, or nil when there is none

### walk_step

```mach
pub fun walk_step(w: *Walk, skip: str, out: *Vector[str]) bool
```

read the next directory of a walk

| Parameter | |
| :--- | :--- |
| `w` | the walk |
| `skip` | directory names never entered, separated by spaces |
| `out` | receives one owned path a file, whole |
| **returns** | whether there was one to read |

### walk_end

```mach
pub fun walk_end(w: *Walk)
```

end a walk

### walk

```mach
pub fun walk(root: str, skip: str, out: *Vector[str], limit: usize)
```

append every file under a folder, by its whole path, for a finder

| Parameter | |
| :--- | :--- |
| `root` | the folder |
| `skip` | directory names never entered, separated by spaces |
| `out` | receives one owned path a file |
| `limit` | stop once this many are found |

