[mide](../README.md) / [ui](README.md) / **buttons**

# mide.ui.buttons

buttons: what can be done, each naming the key it is on, drawn in rows

a button that can be pressed is filled, its key first. one that cannot is greyed, with
why under it. a command's key is read from the bindings as it is drawn, so a key bound
anew shows as it is.

Source: [`src/ui/buttons.mach`](../../../src/ui/buttons.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Button`](#button) | `rec` | a button |

| Functions | |
| :--- | :--- |
| [`key_name`](#key_name) | the name of the key a button names, appended |
| [`width`](#width) | the cells a button's face takes: its key, a blank when it has one, and what it does, with a blank either side |
| [`draw`](#draw) | draw buttons in rows from a line down, each its key and what it does, with a line under a row of them for why one of it cannot be pressed |
| [`line`](#line) | draw buttons in lines from a line down, with no line under them, for those whose why need not be said: one that cannot be pressed is greyed, and its why is not shown |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no button |

## Types

### Button

```mach
pub rec Button {
    label:   str;
    command: str;
    key:     str;
    ok:      bool;
    why:     str;
}
```

a button

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `str` | what it says |
| `command` | `str` | the command whose key it names, or nil |
| `key` | `str` | the key it names where it runs no command, or nil |
| `ok` | `bool` | it can be pressed |
| `why` | `str` | why not, said under it |

## Functions

### key_name

```mach
pub fun key_name(a: *App, b: *Button, out: *Bytes)
```

the name of the key a button names, appended

### width

```mach
pub fun width(a: *App, b: *Button) i32
```

the cells a button's face takes: its key, a blank when it has one, and what it does, with
a blank either side

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `b` | the button |
| **returns** | its width |

### draw

```mach
pub fun draw(a: *App, r: loom.core.geom.Rect, y: *i32, bs: *Button, n: usize) usize
```

draw buttons in rows from a line down, each its key and what it does, with a line under a
row of them for why one of it cannot be pressed

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `r` | where they may go |
| `y` | the line they start on, moved past them |
| `bs` | the buttons |
| `n` | how many there are |
| **returns** | the one pressed, or NONE |

### line

```mach
pub fun line(a: *App, r: loom.core.geom.Rect, y: *i32, bs: *Button, n: usize) usize
```

draw buttons in lines from a line down, with no line under them, for those whose why need
not be said: one that cannot be pressed is greyed, and its why is not shown

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `r` | where they may go |
| `y` | the line they start on, moved past them |
| `bs` | the buttons |
| `n` | how many there are |
| **returns** | the one pressed, or NONE |

