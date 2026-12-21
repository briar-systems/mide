[mide](../../README.md) / [sys](../README.md) / [pty](README.md) / **posix**

# mide.sys.pty.posix

what the ptys of linux and macos share: a child that is its own process group, waited on
and stopped through std, one handle for both directions, and the environment it gets

Source: [`src/sys/pty/posix.mach`](../../../../src/sys/pty/posix.mach)

Uses types from [`mide.base.mem`](../../base/mem.md).

| Functions | |
| :--- | :--- |
| [`ended`](#ended) | whether a child has ended, its code kept once the system says it |
| [`stop`](#stop) | end a child and every process in its group |
| [`write`](#write) | write bytes to a handle, as many as it takes |
| [`environment`](#environment) | the environment a child on a terminal gets: this one's, with TERM naming what the emulator speaks, and the names given set over both |
| [`forget`](#forget) | free the entries environment made |
| [`arguments`](#arguments) | the arguments as the system wants them, nil after the last |

---

## Functions

### ended

```mach
pub fun ended(pid: i64, code: *i32) bool
```

whether a child has ended, its code kept once the system says it

| Parameter | |
| :--- | :--- |
| `pid` | the child, which leads its own process group |
| `code` | receives its exit code, or 128 and the signal that ended it |
| **returns** | it has ended, or cannot be waited on |

### stop

```mach
pub fun stop(pid: i64)
```

end a child and every process in its group

### write

```mach
pub fun write(fd: usize, p: *u8, n: usize) i64
```

write bytes to a handle, as many as it takes

| Parameter | |
| :--- | :--- |
| `fd` | the handle |
| `p` | the bytes |
| `n` | how many |
| **returns** | how many it took, or a negative error |

### environment

```mach
pub fun environment(ours: **u8, given: *Vector[Pair], room: *mide.base.mem.Bytes, made: *Vector[str]) **u8
```

the environment a child on a terminal gets: this one's, with TERM naming what the
emulator speaks, and the names given set over both

| Parameter | |
| :--- | :--- |
| `ours` | this process's environment, nil after the last, or nil for none |
| `given` | names to set, or nil |
| `room` | receives the list, freed by the caller once the child has it |
| `made` | receives the entries made, freed by the caller too |
| **returns** | the list, nil after the last |

### forget

```mach
pub fun forget(made: *Vector[str])
```

free the entries environment made

### arguments

```mach
pub fun arguments(argv: *str, n: usize, out: *[64]str)
```

the arguments as the system wants them, nil after the last

| Parameter | |
| :--- | :--- |
| `argv` | the program and its arguments |
| `n` | how many, 63 at most taken |
| `out` | receives them |

