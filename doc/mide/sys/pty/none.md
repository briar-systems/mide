[mide](../../README.md) / [sys](../README.md) / [pty](README.md) / **none**

# mide.sys.pty.none

the pty of a system that has none: every open is refused

Source: [`src/sys/pty/none.mach`](../../../../src/sys/pty/none.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pty`](#pty) | `rec` | a pseudo terminal, which this system never opens |

| Functions | |
| :--- | :--- |
| [`supported`](#supported) | whether this system has a pty |
| [`open`](#open) | start a program on a new pseudo terminal |
| [`resize`](#resize) | tell the terminal its size |
| [`lend`](#lend) | open a pseudo terminal with no child |
| [`release`](#release) | give back the end kept open for a terminal lent out |
| [`lent`](#lent) | whether the terminal was lent out |
| [`output`](#output) | the handle the child's output is read from |
| [`write`](#write) | write the child's input |
| [`ended`](#ended) | whether the child has ended |
| [`stop`](#stop) | end the child |
| [`close`](#close) | let go of what the pty holds |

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
    open: bool;
}
```

a pseudo terminal, which this system never opens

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

### lent

```mach
pub fun lent(p: *Pty) bool
```

whether the terminal was lent out

### output

```mach
pub fun output(p: *Pty) usize
```

the handle the child's output is read from

### write

```mach
pub fun write(p: *Pty, s: *u8, n: usize) i64
```

write the child's input

### ended

```mach
pub fun ended(p: *Pty, code: *i32) bool
```

whether the child has ended

### stop

```mach
pub fun stop(p: *Pty)
```

end the child

### close

```mach
pub fun close(p: *Pty)
```

let go of what the pty holds

