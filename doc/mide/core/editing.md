[mide](../README.md) / [core](README.md) / **editing**

# mide.core.editing

what the commands that act on the shown document do: typing's relatives, the clipboard,
undo, and what is asked of the language server about the cursor

each takes the app and a number that says which of its kind is meant, as a command's
function does, so the command table names them directly.

Source: [`src/core/editing.mach`](../../../src/core/editing.mach)

| Functions | |
| :--- | :--- |
| [`undo`](#undo), [`clip`](#clip), [`paste`](#paste), [`change`](#change), [`erase`](#erase), [`select`](#select), [`move`](#move), [`code_ask`](#code_ask), [`go_back`](#go_back), [`goto_line`](#goto_line) | |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `EXTEND` | `i64` | `256` | added to a motion to move the selection's end alone |

## Functions

### undo

```mach
pub fun undo(a: *App, arg: i64)
```

### clip

```mach
pub fun clip(a: *App, arg: i64)
```

### paste

```mach
pub fun paste(a: *App, arg: i64)
```

### change

```mach
pub fun change(a: *App, arg: i64)
```

### erase

```mach
pub fun erase(a: *App, arg: i64)
```

### select

```mach
pub fun select(a: *App, arg: i64)
```

### move

```mach
pub fun move(a: *App, arg: i64)
```

### code_ask

```mach
pub fun code_ask(a: *App, arg: i64)
```

### go_back

```mach
pub fun go_back(a: *App, arg: i64)
```

### goto_line

```mach
pub fun goto_line(a: *App, arg: i64)
```

