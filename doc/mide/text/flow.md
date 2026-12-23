[mide](../README.md) / [text](README.md) / **flow**

# mide.text.flow

flow: runs of text set in lines of a width

a run of parts, each a text that keeps its own look, is set as prose is: each line takes
as much as fits its room, cut after the last blank that does and through a word longer
than a line, and a line's end in the text ends a line too. the first line may have a room
of its own, as one led by a list's bullet has beside the lines that hang under it.

tabs become blanks to the next tab stop, counted from the run's start, so what is set is
what is drawn. blanks a line is cut at are not on either line, and every line takes one
character at least, however little room it has.

Source: [`src/text/flow.mach`](../../../src/text/flow.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Part`](#part) | `rec` | a part of a run |
| [`Piece`](#piece) | `rec` | a piece of a line: bytes of the set text that one part gave |
| [`Line`](#line) | `rec` | a line: pieces in order |
| [`Flow`](#flow) | `rec` | a run set in lines |

| Functions | |
| :--- | :--- |
| [`make`](#make) | an empty flow |
| [`drop`](#drop) | let go of what a flow holds |
| [`set`](#set) | set a run of parts in lines |
| [`measure`](#measure) | the cells a text takes on screen, wide characters and tabs counted: its widest line |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TAB` | `usize` | `4` | the cells between tab stops |

## Types

### Part

```mach
pub rec Part {
    text: View;
    pad:  i32;
}
```

a part of a run

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `View` | what it says |
| `pad` | `i32` | the cells it is drawn with past those of its text, on each line it has a piece on |

### Piece

```mach
pub rec Piece {
    part: usize;
    from: usize;
    to:   usize;
}
```

a piece of a line: bytes of the set text that one part gave

| Field | Type | |
| :--- | :--- | :--- |
| `part` | `usize` | the part, by its place in the run |
| `from` | `usize` | the offset of its first byte in the set text |
| `to` | `usize` | the offset past its last |

### Line

```mach
pub rec Line {
    first: usize;
    n:     usize;
}
```

a line: pieces in order

| Field | Type | |
| :--- | :--- | :--- |
| `first` | `usize` | its first piece |
| `n` | `usize` | how many it has, 0 for an empty line |

### Flow

```mach
pub rec Flow {
    text:   Bytes;
    starts: Vector[usize];
    pads:   Vector[i32];
    pieces: Vector[Piece];
    lines:  Vector[Line];
}
```

a run set in lines

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `Bytes` | the parts' texts one after another, tabs made blanks |
| `starts` | `Vector[usize]` | where each part begins in text, and one past the last where the text ends |
| `pads` | `Vector[i32]` | the cells each part takes past its text |
| `pieces` | `Vector[Piece]` | the lines' pieces |
| `lines` | `Vector[Line]` | the lines |

## Functions

### make

```mach
pub fun make() Flow
```

an empty flow

### drop

```mach
pub fun drop(f: *Flow)
```

let go of what a flow holds

### set

```mach
pub fun set(f: *Flow, parts: *Part, n: usize, first: i32, rest: i32)
```

set a run of parts in lines

| Parameter | |
| :--- | :--- |
| `f` | the flow, which holds them after, what it held before gone |
| `parts` | the parts |
| `n` | how many parts there are |
| `first` | the cells the first line has |
| `rest` | the cells each line after it has |

### measure

```mach
pub fun measure(s: View) i32
```

the cells a text takes on screen, wide characters and tabs counted: its widest line

| Parameter | |
| :--- | :--- |
| `s` | the text |
| **returns** | the cells |

