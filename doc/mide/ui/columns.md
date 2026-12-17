[mide](../README.md) / [ui](README.md) / **columns**

# mide.ui.columns

columns: rows lined up in columns the editor sets, under a header of their names

a column is a number of cells wide, or fills a share of what the others leave. a text
too wide for its column is cut short with an ellipsis, so what is in a column lines up
whatever the pane's width and the font's.

Source: [`src/ui/columns.mach`](../../../src/ui/columns.mach)

| Functions | |
| :--- | :--- |
| [`lay`](#lay) | where each column is in a width: the fixed ones as wide as they ask while they fit, and those that fill sharing what is left, the last taking what a share leaves over |
| [`start`](#start) | the x a text of a width begins at in a cell, set against its left edge or its right |
| [`text`](#text) | a text in a cell, cut short with an ellipsis when it is too wide |
| [`header`](#header) | the header: each column's name over it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `GAP` | `i32` | `1` | the gap between two columns, in cells |
| `MOST` | `usize` | `64` | the most columns there are |

## Functions

### lay

```mach
pub fun lay(want: *i32, n: usize, x: i32, w: i32, at: *i32, wide: *i32)
```

where each column is in a width: the fixed ones as wide as they ask while they fit, and
those that fill sharing what is left, the last taking what a share leaves over

| Parameter | |
| :--- | :--- |
| `want` | each column's width, 0 for one that fills |
| `n` | how many there are, MOST at the most |
| `x` | where the first begins |
| `w` | the width they are set in |
| `at` | receives where each begins |
| `wide` | receives how wide each is, 0 for one that does not fit |

### start

```mach
pub fun start(r: loom.core.geom.Rect, w: i32, right: bool) i32
```

the x a text of a width begins at in a cell, set against its left edge or its right

| Parameter | |
| :--- | :--- |
| `r` | the cell |
| `w` | the text's width |
| `right` | set against the right edge, where it fits |

### text

```mach
pub fun text(u: *loom.core.ui.Ui, r: loom.core.geom.Rect, s: str, st: loom.core.cell.Style, right: bool) i32
```

a text in a cell, cut short with an ellipsis when it is too wide

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `r` | the cell |
| `s` | the text |
| `st` | its style |
| `right` | set against the cell's right edge |
| **returns** | where the text ends |

### header

```mach
pub fun header(u: *loom.core.ui.Ui, y: i32, names: *str, at: *i32, wide: *i32, right: *bool, n: usize, st: loom.core.cell.Style)
```

the header: each column's name over it

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `y` | the row it is on |
| `names` | each column's name |
| `at` | where each begins |
| `wide` | how wide each is |
| `right` | each set against its right edge |
| `n` | how many there are |
| `st` | its style |

