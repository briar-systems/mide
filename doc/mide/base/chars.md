[mide](../README.md) / [base](README.md) / **chars**

# mide.base.chars

a character as one number, as a cell of a grid holds it

what a reader sees as one character is mostly one code point, and is that number. one of
several, as a letter with a mark set on it or an emoji joined from others, is kept here
once however often it is written, and its number says which it is. so a grid stays small,
and two cells hold the same character when their numbers are the same.

where a character ends and the cells it takes are loom's to say, by width.next.

Source: [`src/base/chars.mach`](../../../src/base/chars.mach)

| Functions | |
| :--- | :--- |
| [`of`](#of) | the number of a character |
| [`put`](#put) | append a character's utf-8 |
| [`cells`](#cells) | the cells a character takes, 0 for one that is drawn as nothing |
| [`draw`](#draw) | draw a character |
| [`join`](#join) | the number of a character with a code point added, as a program writes one bit by bit |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SIZE` | `usize` | `cell.GLYPH` | the bytes a character has at the most, what is past them left out |

## Functions

### of

```mach
pub fun of(s: *u8, n: usize) u32
```

the number of a character

| Parameter | |
| :--- | :--- |
| `s` | its utf-8 |
| `n` | how many bytes, all of them one character's |
| **returns** | its number, the replacement character's for bytes that are none |

### put

```mach
pub fun put(out: *Bytes, ch: u32)
```

append a character's utf-8

| Parameter | |
| :--- | :--- |
| `out` | receives it |
| `ch` | its number |

### cells

```mach
pub fun cells(ch: u32) i32
```

the cells a character takes, 0 for one that is drawn as nothing

### draw

```mach
pub fun draw(b: *loom.core.buffer.Buffer, x: i32, y: i32, ch: u32, st: loom.core.cell.Style)
```

draw a character

| Parameter | |
| :--- | :--- |
| `b` | what to draw it in |
| `x` | the column |
| `y` | the row |
| `ch` | its number |
| `st` | how it is drawn |

### join

```mach
pub fun join(ch: u32, cp: u32, to: *u32) bool
```

the number of a character with a code point added, as a program writes one bit by bit

| Parameter | |
| :--- | :--- |
| `ch` | the character |
| `cp` | the code point that came after it |
| `to` | receives the number of the two as one |
| **returns** | whether they are one character |

