[mide](../README.md) / [sys](README.md) / **watch**

# mide.sys.watch

watch: what on disk to look at again

whatever shows something it read from disk holds a look on its path and asks it whether to
read again. the system says so where it can, and a look it cannot keep, or a change it never
tells of, as on a folder mounted from another machine, is caught by looking on a schedule.

a look only says to read again. whether anything is different is for whoever reads, which is
also what keeps the editor's own writes from reading as someone else's.

Source: [`src/sys/watch.mach`](../../../src/sys/watch.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Why`](#why) | `def` | why a look is owed |
| [`Look`](#look) | `rec` | one path being watched |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start watching, with notices waking the loop that waits on a queue |
| [`end`](#end) | stop watching |
| [`look`](#look-1) | watch a path |
| [`drop`](#drop) | stop watching a path |
| [`take`](#take) | what a look owes, which is then owed no longer |
| [`all`](#all) | say everything changed, as when the user asks for it to be read again |
| [`pump`](#pump) | take in what the system said and what the schedule brings round |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `Why` | `0` | nothing is owed |
| `DUE` | `Why` | `1` | its turn came on the schedule: compare before reading |
| `TOLD` | `Why` | `2` | the system said it changed |

## Types

### Why

```mach
pub def Why: u8
```

why a look is owed

### Look

```mach
pub rec Look {
    w:    std.filesystem.watch.Watch;
    path: str;
    kind: std.filesystem.watch.Subject;
    held: bool;
    why:  Why;
    next: *Look;
    prev: *Look;
}
```

one path being watched

| Field | Type | |
| :--- | :--- | :--- |
| `w` | `std.filesystem.watch.Watch` | the system's watch. it is the first field, so the watch of a notice is its look |
| `path` | `str` | the path, owned |
| `kind` | `std.filesystem.watch.Subject` | a directory's names or a file |
| `held` | `bool` | the system keeps the watch |
| `why` | `Why` | what is owed |
| `next` | `*Look` | the look made before this one |
| `prev` | `*Look` | the look made after it |

## Functions

### begin

```mach
pub fun begin(queue: *std.system.os.IoQueue)
```

start watching, with notices waking the loop that waits on a queue

| Parameter | |
| :--- | :--- |
| `queue` | the loop's queue, or nil to be found by the schedule alone |

### end

```mach
pub fun end()
```

stop watching. every look stays its holder's to drop

### look

```mach
pub fun look(path: str, kind: std.filesystem.watch.Subject) *Look
```

watch a path

| Parameter | |
| :--- | :--- |
| `path` | the path, copied |
| `kind` | fw.ENTRIES for a directory's names, fw.FILE for a file |
| **returns** | the look, which its holder drops |

### drop

```mach
pub fun drop(l: *Look)
```

stop watching a path. nil is no look

### take

```mach
pub fun take(l: *Look) Why
```

what a look owes, which is then owed no longer. nil owes nothing

### all

```mach
pub fun all()
```

say everything changed, as when the user asks for it to be read again

### pump

```mach
pub fun pump(now: i64) bool
```

take in what the system said and what the schedule brings round

| Parameter | |
| :--- | :--- |
| `now` | the time in milliseconds, on a clock that only runs forward |
| **returns** | whether any look owes something |

