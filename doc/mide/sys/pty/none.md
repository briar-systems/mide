[mide](../../README.md) / [sys](../README.md) / [pty](README.md) / **none**

# mide.sys.pty.none

the pty of a system that has none here yet: every open is refused

Source: [`src/sys/pty/none.mach`](../../../../src/sys/pty/none.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pty`](#pty) | `rec` | a pseudo terminal and the child on it |

| Functions | |
| :--- | :--- |
| [`supported`](#supported) | whether this system has a pty |
| [`open`](#open) | start a program on a new pseudo terminal |
| [`resize`](#resize) | tell the terminal its size |
| [`lend`](#lend) | open a pseudo terminal with no child |
| [`release`](#release) | give back the end kept open for a terminal lent out |
| [`folder`](#folder) | append the folder the child is in now, which no child here has |

---

## Types

### Pty

```mach
pub rec Pty {
    master: usize;
    pid:    i64;
    slave:  usize;
}
```

a pseudo terminal and the child on it

| Field | Type | |
| :--- | :--- | :--- |
| `master` | `usize` | the handle the child's output is read from and its input written to |
| `pid` | `i64` | the child's process id, which is also its process group |

## Functions

### supported

```mach
pub fun supported() bool
```

whether this system has a pty

### open

```mach
pub fun open(p: *Pty, argv: *str, n: usize, cwd: str, env: *Vector[Pair], rows: u16, cols: u16) bool
```

start a program on a new pseudo terminal

### resize

```mach
pub fun resize(p: *Pty, rows: u16, cols: u16)
```

tell the terminal its size

### lend

```mach
pub fun lend(p: *Pty, rows: u16, cols: u16, name: *Bytes) bool
```

open a pseudo terminal with no child

### release

```mach
pub fun release(p: *Pty)
```

give back the end kept open for a terminal lent out

### folder

```mach
pub fun folder(p: *Pty, out: *Bytes) bool
```

append the folder the child is in now, which no child here has

