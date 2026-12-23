[mide](../README.md) / [ui](README.md) / **canvas**

# mide.ui.canvas

a canvas: a pane an agent draws in, a grid of cells like a screen of low resolution

a cell is a character, the two colors it is drawn in and how it is styled. it is also two
pixels, one above the other: a pixel written to a cell makes it a half block in the two
colors, so a canvas of w by h cells is a screen of w by 2h pixels. the grid keeps what is
written to it within a bound whatever size its pane is, and the pane shows what fits, so
nothing is lost to a pane that is small or not drawn yet.

everything is done to one by a message, json as it was parsed: text, fill, px, cells, read,
clear and title, any of them in one message, or a list of messages. whoever carries it, a
tool call, a program's output or a client of the door, it comes to apply, which is the
only way a cell changes. what the user does in one is kept as messages of the same kind
for whoever asks, and is there at once for whoever listens.

a canvas has one program at most, the command or the client that draws on it, and says
whether that is running or has ended. the command is kept as the message that asked for
it, so that it is run again from what the canvas itself holds.

Source: [`src/ui/canvas.mach`](../../../src/ui/canvas.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Type | | |
| :--- | :--- | :--- |
| [`Cell`](#cell) | `rec` | one cell |
| [`Canvas`](#canvas) | `rec` | one canvas |

| Functions | |
| :--- | :--- |
| [`make`](#make) | a new canvas with nothing on it |
| [`end`](#end) | end a canvas and free it |
| [`peek`](#peek) | what is at a place, a blank where nothing was written |
| [`no`](#no) | say why a message was not done, as the message that says so |
| [`keep`](#keep) | write what every cell that was written to holds, as the message that would draw it, or nothing when none was: what a canvas is kept as |
| [`apply`](#apply) | do what a message says to a canvas |
| [`size`](#size) | write the size of a canvas as a message |
| [`header`](#header) | write what a canvas is: its name and its size, in cells and in pixels |
| [`line`](#line) | append a row of a canvas as text, less the blanks at its end |
| [`lines`](#lines) | how many rows of a canvas have anything on them |
| [`any`](#any) | whether the user did anything in a canvas that has not been asked for |
| [`take`](#take) | write what the user did in a canvas, a message a line in the order it was done, and forget it |
| [`view`](#view) | draw a canvas in a rect and keep what the user does in it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIDE` | `i32` | `512` | the most cells a canvas keeps across |
| `TALL` | `i32` | `256` | and down |
| `IDLE` | `u8` | `0` | no program draws on it: nothing has, or an agent does by hand |
| `LIVE` | `u8` | `1` |  |
| `ENDED` | `u8` | `2` |  |

## Types

### Cell

```mach
pub rec Cell {
    ch: u32;
    st: loom.core.cell.Style;
}
```

one cell

| Field | Type | |
| :--- | :--- | :--- |
| `ch` | `u32` | its character, as chars numbers it, a blank for none and 0 for the second half of a wide one |
| `st` | `loom.core.cell.Style` | the colors it is drawn in, the theme's own where it has none, and how it is styled |

### Canvas

```mach
pub rec Canvas {
    id:     u64;
    title:  Bytes;
    rows:   Vector[Row];
    w:      i32;
    h:      i32;
    seen:   bool;
    events: Vector[Event];
    lost:   usize;
    heard:  usize;
    news:   Bytes;
    prog:   u8;
    code:   i32;
    how:    Bytes;
    again:  bool;
}
```

one canvas

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u64` | its name, never given twice |
| `title` | `Bytes` | what its tab says after the kind, or empty |
| `rows` | `Vector[Row]` | its cells by row. a row or a cell that is not there is blank |
| `w` | `i32` | the cells across it is shown at, a guess until it is drawn |
| `h` | `i32` | the cells down |
| `seen` | `bool` | it has been drawn, so its size is the one it has |
| `events` | `Vector[Event]` | what the user did in it that nobody has asked for yet |
| `lost` | `usize` | how many were dropped for want of room |
| `heard` | `usize` | how many are listening to it |
| `news` | `Bytes` | what the user did since they were last told, a message a line |
| `prog` | `u8` | its program: none, one that is running, or one that has ended |
| `code` | `i32` | what the one that ended exited with |
| `how` | `Bytes` | the command its program is, as the message that asks for it, or empty for a program the editor did not run |
| `again` | `bool` | the user asked for its program to be run again |

## Functions

### make

```mach
pub fun make(w: i32, h: i32) *Canvas
```

a new canvas with nothing on it

| Parameter | |
| :--- | :--- |
| `w` | the cells across its pane is thought to have, which the first draw corrects |
| `h` | the cells down |
| **returns** | the canvas, which whoever shows it owns |

### end

```mach
pub fun end(c: *Canvas)
```

end a canvas and free it

### peek

```mach
pub fun peek(c: *Canvas, x: i32, y: i32) Cell
```

what is at a place, a blank where nothing was written

### no

```mach
pub fun no(out: *Bytes, why: str) bool
```

say why a message was not done, as the message that says so

| Parameter | |
| :--- | :--- |
| `out` | receives it, a line |
| `why` | the reason |
| **returns** | false, for a refusal to return |

### keep

```mach
pub fun keep(c: *Canvas, out: *Bytes)
```

write what every cell that was written to holds, as the message that would draw it, or
nothing when none was: what a canvas is kept as

| Parameter | |
| :--- | :--- |
| `c` | the canvas |
| `out` | receives the message |

### apply

```mach
pub fun apply(c: *Canvas, v: *mide.base.js.Value, out: *Bytes) bool
```

do what a message says to a canvas

| Parameter | |
| :--- | :--- |
| `c` | the canvas |
| `v` | the message as it was parsed, one or a list of them |
| `out` | receives what it answers, a line each: what a read found, and why a thing was not done |
| **returns** | whether all of it was done |

### size

```mach
pub fun size(c: *Canvas, out: *Bytes)
```

write the size of a canvas as a message

### header

```mach
pub fun header(c: *Canvas, out: *Bytes)
```

write what a canvas is: its name and its size, in cells and in pixels

### line

```mach
pub fun line(c: *Canvas, y: usize, out: *Bytes)
```

append a row of a canvas as text, less the blanks at its end

### lines

```mach
pub fun lines(c: *Canvas) usize
```

how many rows of a canvas have anything on them

### any

```mach
pub fun any(c: *Canvas) bool
```

whether the user did anything in a canvas that has not been asked for

### take

```mach
pub fun take(c: *Canvas, out: *Bytes)
```

write what the user did in a canvas, a message a line in the order it was done, and forget it

### view

```mach
pub fun view(u: *loom.core.ui.Ui, id: u64, r: loom.core.geom.Rect, c: *Canvas) loom.core.ui.Response
```

draw a canvas in a rect and keep what the user does in it

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `id` | the view's id |
| `r` | the rect it takes |
| `c` | the canvas |
| **returns** | the view's response |

