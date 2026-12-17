[mide](../../README.md) / [sys](../README.md) / [pty](README.md) / **linux**

# mide.sys.pty.linux

the linux pty: /dev/ptmx, and a child forked onto its other end

the child becomes a session leader with the terminal as its controlling terminal,
which is what makes ctrl-c reach the foreground job and lets a shell do job control.
everything the child does between the fork and the exec is a system call on values
made before the fork, since nothing else is safe there.

Source: [`src/sys/pty/linux.mach`](../../../../src/sys/pty/linux.mach)

Uses types from [`mide.base.mem`](../../base/mem.md).

| Type | | |
| :--- | :--- | :--- |
| [`Pty`](#pty) | `rec` | a pseudo terminal and the child on it |

| Functions | |
| :--- | :--- |
| [`supported`](#supported) | whether this system has a pty |
| [`resize`](#resize) | tell the terminal its size, which tells the child's foreground job |
| [`lend`](#lend) | open a pseudo terminal with no child, for a program something else starts on it |
| [`folder`](#folder) | append the folder the child is in now, as the system says |
| [`release`](#release) | give back the end kept open for a terminal lent out |
| [`open`](#open) | start a program on a new pseudo terminal |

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
| `pid` | `i64` | the child's process id, which is also its process group, 0 for a terminal lent out |
| `slave` | `usize` | the other end, kept open while the terminal is lent out |

## Functions

### supported

```mach
pub fun supported() bool
```

whether this system has a pty

### resize

```mach
pub fun resize(p: *Pty, rows: u16, cols: u16)
```

tell the terminal its size, which tells the child's foreground job

| Parameter | |
| :--- | :--- |
| `p` | the pty |
| `rows` | its rows |
| `cols` | its columns |

### lend

```mach
pub fun lend(p: *Pty, rows: u16, cols: u16, name: *mide.base.mem.Bytes) bool
```

open a pseudo terminal with no child, for a program something else starts on it

the other end stays open here, so the terminal outlives each program that uses it.

| Parameter | |
| :--- | :--- |
| `p` | receives the pty |
| `rows` | the terminal's rows |
| `cols` | its columns |
| `name` | receives the path a program opens to be on it |
| **returns** | whether it opened |

### folder

```mach
pub fun folder(p: *Pty, out: *mide.base.mem.Bytes) bool
```

append the folder the child is in now, as the system says

| Parameter | |
| :--- | :--- |
| `p` | the pty |
| `out` | receives the folder |
| **returns** | whether there is a child the system says it of |

### release

```mach
pub fun release(p: *Pty)
```

give back the end kept open for a terminal lent out

### open

```mach
pub fun open(p: *Pty, argv: *str, n: usize, cwd: str, env: *Vector[Pair], rows: u16, cols: u16) bool
```

start a program on a new pseudo terminal

| Parameter | |
| :--- | :--- |
| `p` | receives the pty |
| `argv` | the program and its arguments, the program looked up on PATH |
| `n` | how many |
| `cwd` | the directory it runs in, or nil for this one |
| `env` | names set in its environment over this one's, or nil |
| `rows` | the terminal's rows |
| `cols` | its columns |
| **returns** | whether it started |

