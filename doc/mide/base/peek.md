[mide](../README.md) / [base](README.md) / **peek**

# mide.base.peek

peek: a part of a file, read without the rest of it

Source: [`src/base/peek.mach`](../../../src/base/peek.mach)

| Functions | |
| :--- | :--- |
| [`size`](#size) | the size of a file |
| [`read`](#read) | read bytes of a file from an offset: as many as there are up to n, fewer at its end and none past it |
| [`binary`](#binary) | whether a file is binary: it holds a NUL in its first SNIFF bytes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SNIFF` | `usize` | `8 << 10` | how far into a file a NUL makes it binary |

## Functions

### size

```mach
pub fun size(path: str, out: *u64) bool
```

the size of a file

| Parameter | |
| :--- | :--- |
| `path` | the file |
| `out` | receives its size in bytes |
| **returns** | whether it is a file that is there |

### read

```mach
pub fun read(path: str, from: u64, n: usize, out: *Bytes) bool
```

read bytes of a file from an offset: as many as there are up to n, fewer at its end
and none past it

| Parameter | |
| :--- | :--- |
| `path` | the file |
| `from` | the offset of the first, 0 for the file's first byte |
| `n` | the most to read |
| `out` | receives them, appended |
| **returns** | whether the file could be read |

### binary

```mach
pub fun binary(path: str) bool
```

whether a file is binary: it holds a NUL in its first SNIFF bytes

