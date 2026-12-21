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
| [`release`](#release) | give back the end kept open for a terminal lent out |
| [`open`](#open) | start a program on a new pseudo terminal |
| [`lent`](#lent) | whether the terminal was lent out, with no child of its own |
| [`output`](#output) | the handle the child's output is read from, which the caller owns from here |
| [`write`](#write) | write the child's input |
| [`ended`](#ended) | whether the child has ended |
| [`stop`](#stop) | end the child and everything it started |
| [`close`](#close) | let go of what the pty holds once its child has ended, its output handle being the caller's |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SHELL` | `str` | `"/bin/sh"` | the shell a terminal runs where none is named |
| `SHELL_VAR` | `str` | `"SHELL"` | the variable that names the user's |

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
| `master` | `usize` | the handle the child's output is read from and its input written to, which the pipe output is given to owns |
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

### lent

```mach
pub fun lent(p: *Pty) bool
```

whether the terminal was lent out, with no child of its own

### output

```mach
pub fun output(p: *Pty) usize
```

the handle the child's output is read from, which the caller owns from here

### write

```mach
pub fun write(p: *Pty, s: *u8, n: usize) i64
```

write the child's input

| Parameter | |
| :--- | :--- |
| `p` | the pty |
| `s` | the bytes |
| `n` | how many |
| **returns** | how many it took, or a negative error |

### ended

```mach
pub fun ended(p: *Pty, code: *i32) bool
```

whether the child has ended

| Parameter | |
| :--- | :--- |
| `p` | the pty |
| `code` | receives its exit code once it has |
| **returns** | it has ended, or cannot be waited on |

### stop

```mach
pub fun stop(p: *Pty)
```

end the child and everything it started

### close

```mach
pub fun close(p: *Pty)
```

let go of what the pty holds once its child has ended, its output handle being the caller's

