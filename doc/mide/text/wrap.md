[mide](../README.md) / [text](README.md) / **wrap**

# mide.text.wrap

wrap: the rows a line is drawn as

a line is drawn as one row, or cut into as many as it takes to fit a width. a row is cut
after the last blank that fits, and through a word longer than the row. every byte of a
line is in one row, and an offset where one row ends is the start of the next, so the
end of a line is the only offset past a row's last character.

a width of 0 is no wrapping, which is every line as one row. everything that maps the
text to the screen and back goes by rows, so it reads the same wrapped and not.

Source: [`src/text/wrap.mach`](../../../src/text/wrap.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Row`](#row) | `rec` | one row of a line |

| Functions | |
| :--- | :--- |
| [`glyph`](#glyph) | the character at an offset as it is drawn |
| [`first`](#first) | the first row of a line |
| [`next`](#next) | go on to the row after one |
| [`at`](#at) | the row an offset is in, the last for the line's end |
| [`nth`](#nth) | a line's row by its number, the last for one past it |
| [`count`](#count) | how many rows a line takes |
| [`holds`](#holds) | whether an offset is drawn on a row: inside it, or at the line's end on its last |
| [`x_in`](#x_in) | the column of an offset on its row, counted from the row's left edge |
| [`col_in`](#col_in) | the offset of the character at a column of a row |
| [`before`](#before) | whether one row of a text comes before another |
| [`step`](#step) | move from one row of a text to another some rows away, stopping at the first and the last |

---

## Types

### Row

```mach
pub rec Row {
    n:    usize;
    from: usize;
    to:   usize;
    x:    i32;
    stop: i32;
    pad:  i32;
}
```

one row of a line

| Field | Type | |
| :--- | :--- | :--- |
| `n` | `usize` | which of the line's rows it is, the first 0 |
| `from` | `usize` | the offset of its first byte |
| `to` | `usize` | the offset past its last |
| `x` | `i32` | the display column of its start, counted along the whole line |
| `stop` | `i32` | the display column of its end, which only a wrapped row keeps |
| `pad` | `i32` | the columns it is set in by, as the rows after a line's first are by the line's indent |

## Functions

### glyph

```mach
pub fun glyph(ln: *Bytes, i: usize, x: i32, tab: i32, c: *loom.core.width.Char, as: *u32) i32
```

the character at an offset as it is drawn

| Parameter | |
| :--- | :--- |
| `ln` | the line |
| `i` | the offset |
| `x` | the display column it starts at, which a tab's width depends on |
| `tab` | the columns of a tab stop |
| `c` | receives its bytes and cells |
| `as` | receives what is drawn in its place, a tab for a tab and a dot for a control, or 0 for itself |
| **returns** | the columns it takes |

### first

```mach
pub fun first(ln: *Bytes, tab: i32, wide: i32) Row
```

the first row of a line

| Parameter | |
| :--- | :--- |
| `ln` | the line |
| `tab` | the columns of a tab stop |
| `wide` | the columns a row fits in, 0 for no wrapping |

### next

```mach
pub fun next(ln: *Bytes, tab: i32, wide: i32, r: *Row) bool
```

go on to the row after one

| Parameter | |
| :--- | :--- |
| `r` | the row, which becomes the next |
| **returns** | whether there is one |

### at

```mach
pub fun at(ln: *Bytes, tab: i32, wide: i32, col: usize) Row
```

the row an offset is in, the last for the line's end

### nth

```mach
pub fun nth(ln: *Bytes, tab: i32, wide: i32, n: usize) Row
```

a line's row by its number, the last for one past it

### count

```mach
pub fun count(ln: *Bytes, tab: i32, wide: i32) usize
```

how many rows a line takes

### holds

```mach
pub fun holds(ln: *Bytes, r: *Row, col: usize) bool
```

whether an offset is drawn on a row: inside it, or at the line's end on its last

### x_in

```mach
pub fun x_in(ln: *Bytes, tab: i32, r: *Row, col: usize) i32
```

the column of an offset on its row, counted from the row's left edge

### col_in

```mach
pub fun col_in(ln: *Bytes, tab: i32, r: *Row, x: i32) usize
```

the offset of the character at a column of a row. past the row's last character it is
that character, or the line's end on the last row

### before

```mach
pub fun before(line: usize, n: usize, than_line: usize, than_n: usize) bool
```

whether one row of a text comes before another

### step

```mach
pub fun step(b: *Buffer, tab: i32, wide: i32, line: *usize, n: *usize, by: i64) i64
```

move from one row of a text to another some rows away, stopping at the first and the last

| Parameter | |
| :--- | :--- |
| `b` | the text |
| `line` | the line the row is of, which becomes the line of the row reached |
| `n` | which of that line's rows it is, likewise |
| `by` | the rows to move, down for more than 0 and up for less |
| **returns** | the rows moved |

