[mide](../README.md) / [lang](README.md) / **problems**

# mide.lang.problems

problems: what the compiler and the language server found, as one list

each source owns its entries and replaces them wholesale, the build all of its own at
once and the language server a file's at a time. the list is kept in order of file and
line, which is the order the panel shows and the order the next and previous commands
walk.

Source: [`src/lang/problems.mach`](../../../src/lang/problems.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Problem`](#problem) | `rec` | one problem |
| [`List`](#list) | `def` |  |

| Functions | |
| :--- | :--- |
| [`clear`](#clear) | drop a source's problems, in one file or in all of them |
| [`clear_of`](#clear_of) | drop every problem one language server reported |
| [`add`](#add) | add a problem in its place, the strings copied |
| [`count`](#count) | how many problems matter a given amount |
| [`on_line`](#on_line) | the first problem on a line of a file, or nil |
| [`has`](#has) | whether one source already reports what another would add |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `BUILD` | `u8` | `0` | who reported a problem |
| `SERVER` | `u8` | `1` |  |
| `ERROR` | `u8` | `1` | how much a problem matters, as the editor's marks count it |
| `WARNING` | `u8` | `2` |  |
| `NOTE` | `u8` | `3` |  |

## Types

### Problem

```mach
pub rec Problem {
    who:    usize;
    source: u8;
    level:  u8;
    path:   str;
    from:   Pos;
    to:     Pos;
    text:   str;
    code:   str;
}
```

one problem

| Field | Type | |
| :--- | :--- | :--- |
| `who` | `usize` | for a language server's, the server's place among them |
| `source` | `u8` | who reported it |
| `level` | `u8` | how much it matters |
| `path` | `str` | the file's absolute path, owned |
| `from` | `Pos` | where it starts |
| `to` | `Pos` | where it ends |
| `text` | `str` | what is wrong, owned |
| `code` | `str` | the diagnostic's key, owned |

### List

```mach
pub def List: Vector[Problem]
```

## Functions

### clear

```mach
pub fun clear(l: *List, source: u8, path: str)
```

drop a source's problems, in one file or in all of them

| Parameter | |
| :--- | :--- |
| `l` | the list |
| `source` | whose |
| `path` | the file, or nil for every file |

### clear_of

```mach
pub fun clear_of(l: *List, who: usize)
```

drop every problem one language server reported

### add

```mach
pub fun add(l: *List, source: u8, level: u8, path: str, from: Pos, to: Pos, text: str, code: str, who: usize)
```

add a problem in its place, the strings copied

| Parameter | |
| :--- | :--- |
| `who` | for a language server's, the server's place among them, else 0 |

### count

```mach
pub fun count(l: *List, level: u8) usize
```

how many problems matter a given amount

### on_line

```mach
pub fun on_line(l: *List, path: str, line: usize) *Problem
```

the first problem on a line of a file, or nil

### has

```mach
pub fun has(l: *List, source: u8, path: str, from: Pos) bool
```

whether one source already reports what another would add

