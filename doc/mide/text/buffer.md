[mide](../README.md) / [text](README.md) / **buffer**

# mide.text.buffer

the text of a document: lines of bytes, changed through one primitive

a buffer always holds at least one line, and a line never holds its newline. a position is
a line and a byte offset into it. every change is replace, which swaps a range for some
text and reports where the text it put in ends, so undo, the cursors and the language
server all follow the same edits.

Source: [`src/text/buffer.mach`](../../../src/text/buffer.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pos`](#pos) | `rec` | a place in the text |
| [`Buffer`](#buffer) | `rec` | the text |

| Functions | |
| :--- | :--- |
| [`before`](#before) | whether a comes before b |
| [`same`](#same) | whether two positions are the same place |
| [`first`](#first) | the earlier of two positions |
| [`last`](#last) | the later of two positions |
| [`init`](#init) | an empty buffer of one empty line |
| [`free`](#free) | release the text |
| [`count`](#count) | how many lines the buffer holds |
| [`line`](#line) | a line, i below count |
| [`end`](#end) | the position after the last byte |
| [`units`](#units) | a column of a line counted as utf-16 counts it, which is how some language servers do |
| [`col_of`](#col_of) | the column of a line that so many units of utf-16 stand before, in bytes |
| [`clamp`](#clamp) | the nearest position inside the text |
| [`copy`](#copy) | append the text between two positions, lines joined by newlines |
| [`save`](#save) | append the whole text as the file holds it, with the line endings it was loaded with |
| [`replace`](#replace) | replace the text between two positions, the one way a buffer changes |
| [`load`](#load) | set the whole text from a file's bytes, noting its line endings |
| [`moved`](#moved) | where a position lands after a replace of from..to whose text ended at stop |
| [`prev`](#prev) | the byte offset of the character before col in a line, as a reader sees characters |
| [`next`](#next) | the byte offset after the character at col in a line, as a reader sees characters |
| [`past`](#past) | the byte offset past so many code points of a line, which is how a column is given from outside |

---

## Types

### Pos

```mach
pub rec Pos {
    line: usize;
    col:  usize;
}
```

a place in the text

| Field | Type | |
| :--- | :--- | :--- |
| `line` | `usize` | the line, from 0 |
| `col` | `usize` | the byte offset into it |

### Buffer

```mach
pub rec Buffer {
    lines: Vector[Bytes];
    crlf:  bool;
}
```

the text

| Field | Type | |
| :--- | :--- | :--- |
| `lines` | `Vector[Bytes]` | the lines, never empty |
| `crlf` | `bool` | the file it was loaded from ended its lines with a carriage return and newline |

## Functions

### before

```mach
pub fun before(a: Pos, b: Pos) bool
```

whether a comes before b

### same

```mach
pub fun same(a: Pos, b: Pos) bool
```

whether two positions are the same place

### first

```mach
pub fun first(a: Pos, b: Pos) Pos
```

the earlier of two positions

### last

```mach
pub fun last(a: Pos, b: Pos) Pos
```

the later of two positions

### init

```mach
pub fun init(b: *Buffer)
```

an empty buffer of one empty line

### free

```mach
pub fun free(b: *Buffer)
```

release the text

### count

```mach
pub fun count(b: *Buffer) usize
```

how many lines the buffer holds

### line

```mach
pub fun line(b: *Buffer, i: usize) *Bytes
```

a line, i below count

### end

```mach
pub fun end(b: *Buffer) Pos
```

the position after the last byte

### units

```mach
pub fun units(s: *u8, n: usize, col: usize) usize
```

a column of a line counted as utf-16 counts it, which is how some language servers do

| Parameter | |
| :--- | :--- |
| `s` | the line |
| `n` | its length in bytes |
| `col` | the column, in bytes |
| **returns** | the units of utf-16 before it |

### col_of

```mach
pub fun col_of(s: *u8, n: usize, units: usize) usize
```

the column of a line that so many units of utf-16 stand before, in bytes

### clamp

```mach
pub fun clamp(b: *Buffer, p: Pos) Pos
```

the nearest position inside the text

### copy

```mach
pub fun copy(b: *Buffer, from: Pos, to: Pos, out: *Bytes)
```

append the text between two positions, lines joined by newlines

| Parameter | |
| :--- | :--- |
| `b` | the buffer |
| `from` | where it starts |
| `to` | where it ends, not before from |
| `out` | receives the text |

### save

```mach
pub fun save(b: *Buffer, out: *Bytes)
```

append the whole text as the file holds it, with the line endings it was loaded with

### replace

```mach
pub fun replace(b: *Buffer, from: Pos, to: Pos, text: *u8, n: usize) Pos
```

replace the text between two positions, the one way a buffer changes

a newline in the text starts a new line, and a carriage return before one is dropped.

| Parameter | |
| :--- | :--- |
| `b` | the buffer |
| `from` | where the replaced range starts |
| `to` | where it ends, not before from |
| `text` | what goes in its place |
| `n` | its length in bytes |
| **returns** | the position after the text put in |

### load

```mach
pub fun load(b: *Buffer, data: *u8, n: usize)
```

set the whole text from a file's bytes, noting its line endings

### moved

```mach
pub fun moved(p: Pos, from: Pos, to: Pos, stop: Pos) Pos
```

where a position lands after a replace of from..to whose text ended at stop

| Parameter | |
| :--- | :--- |
| `p` | the position, as it was before the replace |
| `from` | where the replaced range started |
| `to` | where it ended |
| `stop` | what replace returned |
| **returns** | the same place in the new text, or stop for a position inside the range |

### prev

```mach
pub fun prev(ln: *Bytes, col: usize) usize
```

the byte offset of the character before col in a line, as a reader sees characters

### next

```mach
pub fun next(ln: *Bytes, col: usize) usize
```

the byte offset after the character at col in a line, as a reader sees characters

### past

```mach
pub fun past(ln: *Bytes, n: usize) usize
```

the byte offset past so many code points of a line, which is how a column is given from outside

| Parameter | |
| :--- | :--- |
| `ln` | the line |
| `n` | how many |
| **returns** | the offset, the line's end when it has fewer |

