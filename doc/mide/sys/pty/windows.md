[mide](../../README.md) / [sys](../README.md) / [pty](README.md) / **windows**

# mide.sys.pty.windows

the windows pty: a pseudo console on two pipes, and a child created on it in a job

a pseudo console keeps its output open after its child ends, until it is closed. a thread
waits on the child and closes it then, so the output ends when the child does, as a posix
pty's does. the job is killed when it is closed, so nothing the child started outlives it.

Source: [`src/sys/pty/windows.mach`](../../../../src/sys/pty/windows.mach)

Uses types from [`mide.base.mem`](../../base/mem.md).

| Type | | |
| :--- | :--- | :--- |
| [`Console`](#console) | `rec` | the pseudo console, shared with the thread that closes it when the child ends |
| [`Pty`](#pty) | `rec` | a pseudo terminal and the child on it |

| Functions | |
| :--- | :--- |
| [`supported`](#supported) | whether this system has a pty |
| [`resize`](#resize) | tell the terminal its size |
| [`lend`](#lend) | there is no path a program opens to be on a pseudo console, so none is lent |
| [`release`](#release) | give back the end kept open for a terminal lent out, which none is here |
| [`open`](#open) | start a program on a new pseudo console |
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
| `SHELL` | `str` | `"cmd.exe"` | the shell a terminal runs where none is named |
| `SHELL_VAR` | `str` | `"COMSPEC"` | the variable that names the user's |

## Types

### Console

```mach
pub rec Console {
    lock:    std.sync.mutex.Mutex;
    console: isize;
    process: isize;
    done:    bool;
}
```

the pseudo console, shared with the thread that closes it when the child ends

| Field | Type | |
| :--- | :--- | :--- |
| `lock` | `std.sync.mutex.Mutex` | guards console and done |
| `console` | `isize` | the pseudo console, 0 once closed |
| `process` | `isize` | the thread's own handle of the child |
| `done` | `bool` | the thread has ended, and the record is the pty's to free |

### Pty

```mach
pub rec Pty {
    input:   usize;
    output:  usize;
    process: isize;
    job:     isize;
    shared:  *Console;
}
```

a pseudo terminal and the child on it

| Field | Type | |
| :--- | :--- | :--- |
| `input` | `usize` | std's handle the child's input is written to |
| `output` | `usize` | std's handle the child's output is read from, which the pipe output is given to owns |
| `process` | `isize` | the child, 0 for none |
| `job` | `isize` | the job it and everything it starts are in, or 0 where it could not be put in one |
| `shared` | `*Console` | the pseudo console |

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

tell the terminal its size

| Parameter | |
| :--- | :--- |
| `p` | the pty |
| `rows` | its rows |
| `cols` | its columns |

### lend

```mach
pub fun lend(p: *Pty, rows: u16, cols: u16, name: *mide.base.mem.Bytes) bool
```

there is no path a program opens to be on a pseudo console, so none is lent

### release

```mach
pub fun release(p: *Pty)
```

give back the end kept open for a terminal lent out, which none is here

### open

```mach
pub fun open(p: *Pty, argv: *str, n: usize, cwd: str, env: *Vector[Pair], rows: u16, cols: u16) bool
```

start a program on a new pseudo console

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

