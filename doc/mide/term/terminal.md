[mide](../README.md) / [term](README.md) / **terminal**

# mide.term.terminal

a terminal: a program on a pty, the emulator reading it, and the view that shows it

poll moves what the program wrote into the emulator and writes back what the emulator
answers. the view draws the emulator's screen, sends the keys it is given to the
program, keeps the pty the size it is drawn at, and scrolls back through history with
the wheel.

Source: [`src/term/terminal.mach`](../../../src/term/terminal.mach)

Uses types from [`mide.sys.proc`](../sys/proc.md), [`mide.sys.pty`](../sys/pty.md), [`mide.term.vt`](vt.md).

| Type | | |
| :--- | :--- | :--- |
| [`Terminal`](#terminal) | `rec` | one terminal |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up with no screen |
| [`stop`](#stop) | end the program, the screen staying for reading |
| [`close`](#close) | end the program and drop the screen |
| [`folder`](#folder) | append the folder a terminal's program is in: where the system says it is now, else where it started |
| [`title`](#title) | what a terminal's program named it, empty for nothing |
| [`name`](#name) | name a terminal until its program names it itself |
| [`start`](#start) | start a program on a fresh screen |
| [`lend`](#lend) | start a fresh screen on a terminal that something else puts a program on |
| [`blank`](#blank) | a fresh screen with no program, for text the editor is handed |
| [`print`](#print) | write plain text onto the screen, its lines ended by newlines alone |
| [`note`](#note) | write a line of the editor's own onto the screen |
| [`send`](#send) | send bytes to the program |
| [`poll`](#poll) | read what the program wrote since the last poll |
| [`view`](#view) | draw a terminal in a rect and give it the keyboard while it has the focus |
| [`fit`](#fit) | give a terminal's screen a size, and tell its pty |
| [`paint`](#paint) | fit a terminal's screen to a rect and draw it there, the wheel moving through what scrolled away |

---

## Types

### Terminal

```mach
pub rec Terminal {
    vt:   mide.term.vt.Vt;
    pty:  mide.sys.pty.Pty;
    pipe: *mide.sys.proc.Pipe;
    open: bool;
    live: bool;
    code: i32;
    back: usize;
    dir:  str;
    tap:  *Bytes;
}
```

one terminal

| Field | Type | |
| :--- | :--- | :--- |
| `vt` | `mide.term.vt.Vt` | the emulator |
| `pty` | `mide.sys.pty.Pty` | the pty and its child |
| `pipe` | `*mide.sys.proc.Pipe` | what the child writes |
| `open` | `bool` | it has a screen, whether or not its program still runs |
| `live` | `bool` | its program runs |
| `code` | `i32` | the program's exit code once it has ended |
| `back` | `usize` | lines scrolled back from the bottom |
| `dir` | `str` | the folder its program started in, owned, or nil |
| `tap` | `*Bytes` | receives a copy of what the program writes, or nil |

## Functions

### init

```mach
pub fun init(t: *Terminal)
```

set up with no screen

### stop

```mach
pub fun stop(t: *Terminal)
```

end the program, the screen staying for reading

### close

```mach
pub fun close(t: *Terminal)
```

end the program and drop the screen

### folder

```mach
pub fun folder(t: *Terminal, out: *Bytes) bool
```

append the folder a terminal's program is in: where the system says it is now, else where
it started

| Parameter | |
| :--- | :--- |
| `t` | the terminal |
| `out` | receives the folder |
| **returns** | whether one is known |

### title

```mach
pub fun title(t: *Terminal) *Bytes
```

what a terminal's program named it, empty for nothing

### name

```mach
pub fun name(t: *Terminal, s: str)
```

name a terminal until its program names it itself

### start

```mach
pub fun start(t: *Terminal, argv: *str, n: usize, cwd: str, env: *Vector[Pair], rows: i32, cols: i32) bool
```

start a program on a fresh screen

| Parameter | |
| :--- | :--- |
| `t` | the terminal, whatever it ran before ended first |
| `argv` | the program and its arguments |
| `n` | how many |
| `cwd` | the directory it runs in, or nil |
| `env` | names set in its environment over the editor's, or nil |
| `rows` | the screen's rows, until the view gives it its real size |
| `cols` | its columns |
| **returns** | whether it started |

### lend

```mach
pub fun lend(t: *Terminal, rows: i32, cols: i32, name: *Bytes) bool
```

start a fresh screen on a terminal that something else puts a program on

| Parameter | |
| :--- | :--- |
| `t` | the terminal, whatever it ran before ended first |
| `rows` | the screen's rows, until the view gives it its real size |
| `cols` | its columns |
| `name` | receives the path the program opens to be on it |
| **returns** | whether there is such a terminal |

### blank

```mach
pub fun blank(t: *Terminal, rows: i32, cols: i32)
```

a fresh screen with no program, for text the editor is handed

### print

```mach
pub fun print(t: *Terminal, p: *u8, n: usize)
```

write plain text onto the screen, its lines ended by newlines alone

### note

```mach
pub fun note(t: *Terminal, a: str, n: i64, b: str)
```

write a line of the editor's own onto the screen

### send

```mach
pub fun send(t: *Terminal, p: *u8, n: usize)
```

send bytes to the program

### poll

```mach
pub fun poll(t: *Terminal) bool
```

read what the program wrote since the last poll

| Parameter | |
| :--- | :--- |
| `t` | the terminal |
| **returns** | whether its screen changed or its program ended |

### view

```mach
pub fun view(u: *loom.core.ui.Ui, id: u64, r: loom.core.geom.Rect, t: *Terminal) loom.core.ui.Response
```

draw a terminal in a rect and give it the keyboard while it has the focus

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `id` | the view's id |
| `r` | the rect it takes |
| `t` | the terminal, which has a screen |
| **returns** | the view's response |

### fit

```mach
pub fun fit(t: *Terminal, rows: i32, cols: i32)
```

give a terminal's screen a size, and tell its pty

### paint

```mach
pub fun paint(u: *loom.core.ui.Ui, r: loom.core.geom.Rect, t: *Terminal, turn: i32)
```

fit a terminal's screen to a rect and draw it there, the wheel moving through what scrolled away

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `r` | the rect, not empty |
| `t` | the terminal, which has a screen |
| `turn` | how far the wheel turned over it |

