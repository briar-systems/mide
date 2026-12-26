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

Uses types from [`mide.base.js`](../base/js.md), [`mide.core.app`](../core/app.md).

| Type | | |
| :--- | :--- | :--- |
| [`Opening`](#opening) | `def` | what is done with a file an ask names that is not open |

| Functions | |
| :--- | :--- |
| [`col_of`](#col_of) | the column of a place in a line, counted in characters from 1 |
| [`byte_of`](#byte_of) | the place in a line of a column counted in characters from 1, the line's end when past it |
| [`place`](#place) | the place in a document of a line and a column, each from 1, kept inside the text |
| [`doc_named`](#doc_named) | the document with a name, or nil |
| [`path_of`](#path_of) | the whole path an ask's argument names, owned, or nil when it gives none |
| [`folder_of`](#folder_of) | the whole path of the folder an ask's argument names, for what is kept to one or starts in one |
| [`opening`](#opening-1) | how an ask that changes a file has it opened: in no tab, unless it asks for one |
| [`opened`](#opened) | have a file's document, one that is open left in the tabs it has |
| [`doc_for`](#doc_for) | the document an ask names: by `doc`, by `path`, or with neither the one shown |
| [`header`](#header) | write the line that says which document some text is of, and at which version |
| [`waiting`](#waiting) | write what has the keyboard over the panes and waits to be answered, or null |
| [`state`](#state), [`commands_list`](#commands_list) | |
| [`me`](#me) | who asks: the client, or the one of its agents the ask names |
| [`read`](#read), [`problems_list`](#problems_list), [`user`](#user), [`code_ask`](#code_ask) | |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `OPEN_NOT` | `Opening` | `0` | the ask is refused |
| `OPEN_TAB` | `Opening` | `1` | it is opened in a tab, which is not shown |
| `OPEN_BARE` | `Opening` | `2` | it is opened in no tab, until it is left unsaved |

## Types

### Opening

```mach
pub def Opening: u8
```

what is done with a file an ask names that is not open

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

### folder_of

```mach
pub fun folder_of(a: *App, args: *mide.base.js.Value, k: *Ask, out: *str) bool
```

the whole path of the folder an ask's argument names, for what is kept to one or starts in one

| Parameter | |
| :--- | :--- |
| `args` | the ask's arguments |
| `k` | the ask, refused when no folder is there |
| `out` | receives the path, owned, or nil when it names none |
| **returns** | whether the ask goes on |

### opening

```mach
pub fun opening(args: *mide.base.js.Value) Opening
```

how an ask that changes a file has it opened: in no tab, unless it asks for one

### opened

```mach
pub fun opened(a: *App, path: str, how: Opening) *Doc
```

have a file's document, one that is open left in the tabs it has

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file's whole path, which need not exist yet |
| `how` | OPEN_TAB or OPEN_BARE |
| **returns** | the document, or nil when the file is there and cannot be read |

### doc_for

```mach
pub fun doc_for(a: *App, args: *mide.base.js.Value, k: *Ask, how: Opening) *Doc
```

the document an ask names: by `doc`, by `path`, or with neither the one shown

a path that is a file and not open yet is opened when the ask is to change it, in no tab, or
in one that is not shown.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `args` | the ask's arguments |
| `k` | the ask, refused when it names none |
| `how` | what is done with a file that is not open: OPEN_NOT, OPEN_TAB or OPEN_BARE |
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

### me

```mach
pub fun me(a: *App, args: *mide.base.js.Value, k: *Ask) *mide.core.app.Guest
```

who asks: the client, or the one of its agents the ask names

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

