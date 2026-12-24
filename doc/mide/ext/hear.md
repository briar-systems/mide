[mide](../README.md) / [ext](README.md) / **hear**

# mide.ext.hear

what a script is told of: mide.event

a program leaves a function for a thing that happens: to a file, on the clock, or on
disk. the function is never called from where the thing happens, only left a call, so
the editor is never in the middle of its own work when a program runs.

Source: [`src/ext/hear.mach`](../../../src/ext/hear.mach)

| Functions | |
| :--- | :--- |
| [`settle`](#settle) | look at the folders afresh, as for another project |
| [`drop`](#drop) | forget everything an extension waits on, as it ends |
| [`poll`](#poll) | leave a call for everything that has come round: what happened to files, the timers that are due, and the paths that changed |
| [`due`](#due) | how long until a timer is due, in milliseconds, or -1 when none waits |
| [`bind`](#bind) | supply what mide.event declares |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SOURCE` | `[_]u8` |  | the declarations a script sees as mide.event |

## Functions

### settle

```mach
pub fun settle()
```

look at the folders afresh, as for another project

### drop

```mach
pub fun drop(owner: u16)
```

forget everything an extension waits on, as it ends

### poll

```mach
pub fun poll()
```

leave a call for everything that has come round: what happened to files, the timers
that are due, and the paths that changed. with no editor there is no document and no
folder to watch in

### due

```mach
pub fun due() i64
```

how long until a timer is due, in milliseconds, or -1 when none waits

### bind

```mach
pub fun bind(m: *mevl.vm.Vm)
```

supply what mide.event declares

