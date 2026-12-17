[mide](../README.md) / [mcp](README.md) / **sight**

# mide.mcp.sight

what the editor holds, read as data: its panes and tabs, its documents, what it waits on

the screen is what a user sees, and these are what the screen is drawn from. a pane and a
document are each named by a number no other is given after it, so a name read here means
the same thing later or nothing, never something else. a document's version rises with
every change to its text, and an edit that names the version it was read at is refused
when the text has moved on.

lines and columns count from 1, as the status bar counts them, and a column counts
characters.

what a kind of view holds as text is a row of TEXT, so a new kind is read by adding one.

Source: [`src/mcp/sight.mach`](../../../src/mcp/sight.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Functions | |
| :--- | :--- |
| [`col_of`](#col_of) | the column of a place in a line, counted in characters from 1 |
| [`byte_of`](#byte_of) | the place in a line of a column counted in characters from 1, the line's end when past it |
| [`place`](#place) | the place in a document of a line and a column, each from 1, kept inside the text |
| [`doc_named`](#doc_named) | the document with a name, or nil |
| [`path_of`](#path_of) | the whole path an ask's argument names, owned, or nil when it gives none |
| [`doc_for`](#doc_for) | the document an ask names: by `doc`, by `path`, or with neither the one shown |
| [`header`](#header) | write the line that says which document some text is of, and at which version |
| [`waiting`](#waiting) | write what has the keyboard over the panes and waits to be answered, or null |
| [`state`](#state), [`commands_list`](#commands_list), [`read`](#read), [`problems_list`](#problems_list), [`user`](#user), [`code_ask`](#code_ask) | |

---

## Functions

### col_of

```mach
pub fun col_of(ln: *Bytes, at: usize) i64
```

the column of a place in a line, counted in characters from 1

| Parameter | |
| :--- | :--- |
| `ln` | the line |
| `at` | the place, in bytes |
| **returns** | its column |

### byte_of

```mach
pub fun byte_of(ln: *Bytes, col: i64) usize
```

the place in a line of a column counted in characters from 1, the line's end when past it

| Parameter | |
| :--- | :--- |
| `ln` | the line |
| `col` | the column |
| **returns** | the place, in bytes |

### place

```mach
pub fun place(d: *Doc, line: i64, col: i64) Pos
```

the place in a document of a line and a column, each from 1, kept inside the text

| Parameter | |
| :--- | :--- |
| `d` | the document |
| `line` | the line |
| `col` | the column, in characters |
| **returns** | the place |

### doc_named

```mach
pub fun doc_named(a: *App, id: i64) *Doc
```

the document with a name, or nil

### path_of

```mach
pub fun path_of(a: *App, args: *mide.base.js.Value) str
```

the whole path an ask's argument names, owned, or nil when it gives none

### doc_for

```mach
pub fun doc_for(a: *App, args: *mide.base.js.Value, k: *Ask, hold: bool) *Doc
```

the document an ask names: by `doc`, by `path`, or with neither the one shown

a path that is a file and not open yet is opened in a tab, without showing it, when the
ask is to change it, so what an agent touches is there for the user to see.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `args` | the ask's arguments |
| `k` | the ask, refused when it names none |
| `hold` | open a file that is not open |
| **returns** | the document, or nil |

### header

```mach
pub fun header(a: *App, d: *Doc, out: *Bytes)
```

write the line that says which document some text is of, and at which version

### waiting

```mach
pub fun waiting(a: *App, b: *Bytes)
```

write what has the keyboard over the panes and waits to be answered, or null

these are answered as a user answers them, with `keys` and `type`.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `b` | receives it, as a json value |

### state

```mach
pub fun state(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### commands_list

```mach
pub fun commands_list(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### read

```mach
pub fun read(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### problems_list

```mach
pub fun problems_list(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### user

```mach
pub fun user(a: *App, args: *mide.base.js.Value, k: *Ask)
```

### code_ask

```mach
pub fun code_ask(a: *App, args: *mide.base.js.Value, k: *Ask)
```

