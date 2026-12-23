[mide](../README.md) / [term](README.md) / **vt**

# mide.term.vt

a terminal emulator: bytes in, a grid of styled cells out

feed takes what a program wrote and updates the screen as an xterm would for the
sequences programs use: text, the cursor, erasing and scrolling, colors and the other
screen that full-screen programs draw on. lines that scroll off the top of the main
screen are kept as history. what a program asks of the terminal is answered into reply,
which the owner writes back. encode turns a key into the bytes a program expects.

nothing here touches a process or draws: the grid is read by whoever shows it.

Source: [`src/term/vt.mach`](../../../src/term/vt.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Glyph`](#glyph) | `rec` | one cell |
| [`Vt`](#vt) | `rec` | the emulator |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up a blank screen |
| [`free`](#free) | release everything the emulator holds |
| [`at`](#at) | the cell at a column of a row of the screen |
| [`feed`](#feed) | take what a program wrote |
| [`resize`](#resize) | give the screen a new size, the rows nearest the cursor kept |
| [`encode`](#encode) | the bytes a program expects for a key |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HISTORY` | `usize` | `5000` | lines kept above the screen |

## Types

### Glyph

```mach
pub rec Glyph {
    ch: u32;
    st: loom.core.cell.Style;
}
```

one cell

| Field | Type | |
| :--- | :--- | :--- |
| `ch` | `u32` | its character, as chars numbers it, a blank for none and 0 for the second half of a wide one |
| `st` | `loom.core.cell.Style` | its style |

### Vt

```mach
pub rec Vt {
    rows:    i32;
    cols:    i32;
    cells:   Line;
    other:   Line;
    alt:     bool;
    history: Vector[Line];
    x:       i32;
    y:       i32;
    pending: bool;
    st:      loom.core.cell.Style;
    top:     i32;
    bot:     i32;
    kept:    [2]Kept;
    show:    bool;
    wrap:    bool;
    insert:  bool;
    app:     bool;
    paste:   bool;
    last:    u32;
    last_x:  i32;
    last_y:  i32;
    state:   State;
    was_esc: bool;
    param:   [PARAMS]i32;
    nparam:  usize;
    mark:    u8;
    inter:   u8;
    part:    [4]u8;
    npart:   usize;
    reply:   Bytes;
    osc:     bool;
    said:    Bytes;
    title:   Bytes;
}
```

the emulator

| Field | Type | |
| :--- | :--- | :--- |
| `rows` | `i32` | the screen's rows |
| `cols` | `i32` | its columns |
| `cells` | `Line` | the screen shown, row after row |
| `other` | `Line` | the screen not shown: the main one while a program draws on the other |
| `alt` | `bool` | the other screen is the one shown |
| `history` | `Vector[Line]` | lines that scrolled off the main screen, the oldest first |
| `x` | `i32` | the cursor's column |
| `y` | `i32` | the cursor's row |
| `pending` | `bool` | the cursor sits past the last column, and the next character wraps first |
| `st` | `loom.core.cell.Style` | the style text is written in |
| `top` | `i32` | the first row that scrolls |
| `bot` | `i32` | the last row that scrolls |
| `kept` | `[2]Kept` | the saved cursor of each screen |
| `show` | `bool` | the cursor is visible |
| `wrap` | `bool` | text wraps at the last column |
| `insert` | `bool` | text pushes what is after it along |
| `app` | `bool` | the arrow keys are sent in their application form |
| `paste` | `bool` | a paste is sent between brackets |
| `last` | `u32` | the last character written, for a repeat |
| `last_x` | `i32` | the column it was written at, or -1 for nowhere |
| `last_y` | `i32` | and the row |
| `state` | `State` | where the parser is |
| `was_esc` | `bool` | an escape came inside a string, which a backslash would end |
| `param` | `[PARAMS]i32` | the numbers of the sequence being read |
| `nparam` | `usize` | how many |
| `mark` | `u8` | the sequence's private marker, or 0 |
| `inter` | `u8` | its intermediate byte, or 0 |
| `part` | `[4]u8` | the bytes of a character cut by the end of a feed |
| `npart` | `usize` | how many |
| `reply` | `Bytes` | what the terminal answers, for the owner to write to the program |
| `osc` | `bool` | the string being read is an OSC, which may name a title |
| `said` | `Bytes` | what of it was read |
| `title` | `Bytes` | what the program last named its window, empty for nothing |

## Functions

### init

```mach
pub fun init(v: *Vt, rows: i32, cols: i32)
```

set up a blank screen

| Parameter | |
| :--- | :--- |
| `v` | the emulator |
| `rows` | its rows |
| `cols` | its columns |

### free

```mach
pub fun free(v: *Vt)
```

release everything the emulator holds

### at

```mach
pub fun at(v: *Vt, x: i32, y: i32) *Glyph
```

the cell at a column of a row of the screen

### feed

```mach
pub fun feed(v: *Vt, p: *u8, n: usize)
```

take what a program wrote

| Parameter | |
| :--- | :--- |
| `v` | the emulator |
| `p` | the bytes |
| `n` | how many |

### resize

```mach
pub fun resize(v: *Vt, rows: i32, cols: i32)
```

give the screen a new size, the rows nearest the cursor kept

| Parameter | |
| :--- | :--- |
| `v` | the emulator |
| `rows` | its new rows |
| `cols` | its new columns |

### encode

```mach
pub fun encode(v: *Vt, k: loom.core.io.Key, out: *Bytes)
```

the bytes a program expects for a key

| Parameter | |
| :--- | :--- |
| `v` | the emulator, whose modes shape the arrow keys |
| `k` | the key |
| `out` | receives the bytes |

