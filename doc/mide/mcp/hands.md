[mide](../README.md) / [mcp](README.md) / **hands**

# mide.mcp.hands

the editor's own hands: the tools that press its keys, use its pointer and read its screen

they act on the pane the user is in, as the user's keyboard does, and whatever a user can
do with the keyboard and the mouse an agent can do with these.

Source: [`src/mcp/hands.mach`](../../../src/mcp/hands.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Functions | |
| :--- | :--- |
| [`screen`](#screen), [`keys`](#keys), [`type`](#type), [`paste`](#paste), [`mouse`](#mouse), [`wait`](#wait) | |
| [`read_screen`](#read_screen) | the screen as text: its size, the cursor, and each row with its trailing blanks dropped |

---

## Functions

### screen

```mach
pub fun screen(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### keys

```mach
pub fun keys(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### type

```mach
pub fun type(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### paste

```mach
pub fun paste(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### mouse

```mach
pub fun mouse(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### wait

```mach
pub fun wait(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### read_screen

```mach
pub fun read_screen(a: *App, cursor: loom.core.render.Cursor, styles: bool, out: *Bytes)
```

the screen as text: its size, the cursor, and each row with its trailing blanks dropped

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `cursor` | where the last frame left the cursor |
| `styles` | add how each run is drawn |
| `out` | receives it |

