[mide](../README.md) / [term](README.md) / **tape**

# mide.term.tape

a tape: a terminal's screen that nothing runs on, for output the editor is handed as it comes

what is written is read as a terminal reads it, so the colors and the returns in a
command's output show as they would there, and what scrolls off is kept above. a tape is
laid out for the width it is shown at, which it has only once it is drawn, so what is
written before then waits for that.

Source: [`src/term/tape.mach`](../../../src/term/tape.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Tape`](#tape) | `rec` | one tape |

| Functions | |
| :--- | :--- |
| [`make`](#make) | a new tape with nothing on it, which whoever shows it owns |
| [`end`](#end) | end a tape and free it |
| [`size`](#size) | give a tape the size of the place it will be drawn in, when that is known before it is drawn, so that what is written to it meanwhile can be read |
| [`write`](#write) | write to a tape as a program on a terminal writes, a new line starting at the left |
| [`view`](#view) | draw a tape in a rect, the wheel going back over what scrolled off |

---

## Types

### Tape

```mach
pub rec Tape {
    term:  Terminal;
    early: Bytes;
    w:     i32;
}
```

one tape

| Field | Type | |
| :--- | :--- | :--- |
| `term` | `Terminal` | its screen |
| `early` | `Bytes` | what was written before it was first drawn |
| `w` | `i32` | the width it was last drawn at, 0 before it is drawn |

## Functions

### make

```mach
pub fun make() *Tape
```

a new tape with nothing on it, which whoever shows it owns

### end

```mach
pub fun end(t: *Tape)
```

end a tape and free it

### size

```mach
pub fun size(t: *Tape, w: i32, h: i32)
```

give a tape the size of the place it will be drawn in, when that is known before it is
drawn, so that what is written to it meanwhile can be read

### write

```mach
pub fun write(t: *Tape, p: *u8, n: usize)
```

write to a tape as a program on a terminal writes, a new line starting at the left

### view

```mach
pub fun view(u: *loom.core.ui.Ui, id: u64, r: loom.core.geom.Rect, t: *Tape) loom.core.ui.Response
```

draw a tape in a rect, the wheel going back over what scrolled off

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `id` | the view's id |
| `r` | the rect it takes |
| `t` | the tape |
| **returns** | the view's response |

