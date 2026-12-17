[mide](../README.md) / [ui](README.md) / **scrollbar**

# mide.ui.scrollbar

a document's scroll bar: where its thumb is, what a cell of its track stands for, and the
marks folded into its cells

a bar is h cells tall and stands for the total rows of a document, shown of them in view
from the first. rows are as the view lays them out, so a wrapped line is as many rows as it
is drawn on, and starts[l] is the row line l begins on.

Source: [`src/ui/scrollbar.mach`](../../../src/ui/scrollbar.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Thumb`](#thumb) | `rec` | the thumb of a bar |

| Functions | |
| :--- | :--- |
| [`thumb`](#thumb-1) | the thumb of a bar, as tall as the part in view and as far down as the view is |
| [`first_at`](#first_at) | the first row in view that puts the thumb's top at a cell, the inverse of thumb |
| [`spot`](#spot) | the row of the document a cell of the track stands for, at the cell's middle |
| [`centered`](#centered) | the first row in view that puts a row in the view's middle, held inside the document |
| [`cell`](#cell) | the cell of the track a row of the document falls in |
| [`mark`](#mark) | fold a mark of a row into the cells of the track, keeping the most severe in each |
| [`line_of`](#line_of) | the line a row of the document is of |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u8` | `0` | what a cell of the track marks, the most severe winning where several fall on one |
| `CURSOR` | `u8` | `1` |  |
| `MATCH` | `u8` | `2` |  |
| `WARNING` | `u8` | `3` |  |
| `ERROR` | `u8` | `4` |  |

## Types

### Thumb

```mach
pub rec Thumb {
    at:   i32;
    size: i32;
}
```

the thumb of a bar

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `i32` | its first cell, counted from the bar's top |
| `size` | `i32` | the cells it takes |

## Functions

### thumb

```mach
pub fun thumb(h: i32, total: usize, first: usize, shown: usize) Thumb
```

the thumb of a bar, as tall as the part in view and as far down as the view is

| Parameter | |
| :--- | :--- |
| `h` | the bar's cells |
| `total` | the document's rows |
| `first` | the first row in view, held to the last a full view starts at |
| `shown` | the rows in view |

### first_at

```mach
pub fun first_at(top: i32, h: i32, total: usize, shown: usize) usize
```

the first row in view that puts the thumb's top at a cell, the inverse of thumb

| Parameter | |
| :--- | :--- |
| `top` | the cell, held inside the track |
| **returns** | the least first row whose thumb starts there |

### spot

```mach
pub fun spot(y: i32, h: i32, total: usize) usize
```

the row of the document a cell of the track stands for, at the cell's middle

| Parameter | |
| :--- | :--- |
| `y` | the cell, counted from the bar's top |

### centered

```mach
pub fun centered(row: usize, total: usize, shown: usize) usize
```

the first row in view that puts a row in the view's middle, held inside the document

### cell

```mach
pub fun cell(row: usize, h: i32, total: usize) i32
```

the cell of the track a row of the document falls in

### mark

```mach
pub fun mark(cells: *u8, h: i32, total: usize, row: usize, rank: u8)
```

fold a mark of a row into the cells of the track, keeping the most severe in each

| Parameter | |
| :--- | :--- |
| `cells` | one rank for each of the h cells |
| `rank` | what the row is marked with |

### line_of

```mach
pub fun line_of(starts: *usize, lines: usize, row: usize, n: *usize) usize
```

the line a row of the document is of

| Parameter | |
| :--- | :--- |
| `starts` | the row each line begins on, lines + 1 of them, the last the total |
| `lines` | the lines |
| `row` | the row, held to the last |
| `n` | receives which of the line's rows it is |

