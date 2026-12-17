[mide](../README.md) / [base](README.md) / **mem**

# mide.base.mem

allocation helpers: growable bytes and the one policy for a refused allocation

an editor that cannot allocate cannot keep the user's text, so a refusal is a panic rather
than a result threaded through every call. everything that grows goes through these.

Source: [`src/base/mem.mach`](../../../src/base/mem.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Bytes`](#bytes) | `def` |  |

| Functions | |
| :--- | :--- |
| [`refused`](#refused) | die of a refused allocation, the one policy for one |
| [`list`](#list) | a new empty vector on the process's allocator |
| [`push`](#push) | append one element |
| [`insert`](#insert) | insert one element at an index at most the length |
| [`cut`](#cut) | remove count elements from an index, closing the gap |
| [`new`](#new) | one object, zeroed |
| [`del`](#del) | give back an object new made |
| [`drop`](#drop) | release a vector's storage |
| [`put_all`](#put_all) | append n items |
| [`put`](#put) | append n bytes |
| [`puts`](#puts) | append a string |
| [`putc`](#putc) | append one byte |
| [`puti`](#puti) | append a decimal integer |
| [`room`](#room) | make room for n more bytes and give where they go, the length left for the caller to move |
| [`splice`](#splice) | insert n bytes at an offset at most the length |
| [`z`](#z) | the bytes as a nul-terminated string, borrowed until the next change |
| [`dup_n`](#dup_n) | an owned copy of n bytes as a nul-terminated string, released with free |
| [`dup`](#dup) | an owned copy of a string, released with free |
| [`free`](#free) | release a string dup made |
| [`counted`](#counted) | append a count and its noun, as "3 errors" |

---

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `a` | `*std.allocator.Allocator` | `nil` | the process's allocator, set once by main before anything allocates |
| `dying` | `fun()` | `nil` | called before the process dies of a refused allocation, to hand the terminal back |

## Types

### Bytes

```mach
pub def Bytes: Vector[u8]
```

## Functions

### refused

```mach
#[noreturn]
pub fun refused()
```

die of a refused allocation, the one policy for one

### list

```mach
pub fun list[T]() Vector[T]
```

a new empty vector on the process's allocator

### push

```mach
pub fun push[T](v: *Vector[T], x: T)
```

append one element

### insert

```mach
pub fun insert[T](v: *Vector[T], at: usize, x: T)
```

insert one element at an index at most the length

### cut

```mach
pub fun cut[T](v: *Vector[T], at: usize, count: usize)
```

remove count elements from an index, closing the gap

### new

```mach
pub fun new[T]() *T
```

one object, zeroed

### del

```mach
pub fun del[T](p: *T)
```

give back an object new made

### drop

```mach
pub fun drop[T](v: *Vector[T])
```

release a vector's storage

### put_all

```mach
pub fun put_all[T](v: *Vector[T], p: *T, n: usize)
```

append n items

### put

```mach
pub fun put(b: *Bytes, p: *u8, n: usize)
```

append n bytes

### puts

```mach
pub fun puts(b: *Bytes, s: str)
```

append a string

### putc

```mach
pub fun putc(b: *Bytes, c: u8)
```

append one byte

### puti

```mach
pub fun puti(b: *Bytes, v: i64)
```

append a decimal integer

### room

```mach
pub fun room(b: *Bytes, n: usize) *u8
```

make room for n more bytes and give where they go, the length left for the caller to move

### splice

```mach
pub fun splice(b: *Bytes, at: usize, p: *u8, n: usize)
```

insert n bytes at an offset at most the length

### z

```mach
pub fun z(b: *Bytes) str
```

the bytes as a nul-terminated string, borrowed until the next change

### dup_n

```mach
pub fun dup_n(p: *u8, n: usize) str
```

an owned copy of n bytes as a nul-terminated string, released with free

### dup

```mach
pub fun dup(s: str) str
```

an owned copy of a string, released with free

### free

```mach
pub fun free(s: str)
```

release a string dup made

### counted

```mach
pub fun counted(out: *Bytes, n: usize, one: str)
```

append a count and its noun, as "3 errors"

