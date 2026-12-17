[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **table**

# mide.ui.body.table

a popup's body that edits a table of text to text: add, change and remove its pairs

the table is a copy, changed as the person works and taken whole when the popup is
confirmed. a pair is made in two steps: its key is typed, then its value is picked from
what the setting offers, or typed where it offers nothing. a pair the setting's rule
refuses is not kept, with the reason under it.

Source: [`src/ui/body/table.mach`](../../../../src/ui/body/table.mach)

Uses types from [`mide.core.config`](../../core/config.md), [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Table`](#table) | `rec` | a table being edited |

| Functions | |
| :--- | :--- |
| [`free`](#free) | release the table and what it offers |
| [`begin`](#begin) | start on a copy of a table, its values offered as the setting offers them |
| [`height`](#height) | the rows the body takes |
| [`typing`](#typing) | whether enter and escape are the body's own now, as they are while a pair is made |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the table and the pair being made, and take the body's keys |

---

## Types

### Table

```mach
pub rec Table {
    map:    Vector[Pair];
    offers: Vector[Choice];
    row:    usize;
    mode:   u8;
    adding: bool;
    pick:   usize;
    key:    str;
    data:   [CAP]u8;
    text:   loom.widgets.field.Text;
    why:    Bytes;
}
```

a table being edited

| Field | Type | |
| :--- | :--- | :--- |
| `map` | `Vector[Pair]` | the pairs, each owned |
| `offers` | `Vector[Choice]` | what a value is picked from, owned, empty for a value typed |
| `row` | `usize` | the pair the table is on |
| `mode` | `u8` | IDLE, KEY, VALUE or PICK |
| `adding` | `bool` | the pair being made is a new one, else the one the table is on |
| `pick` | `usize` | the offer the pick is on |
| `key` | `str` | the key typed, owned while a value is being given, else nil |
| `data` | `[CAP]u8` | the typed bytes |
| `text` | `loom.widgets.field.Text` | the key or value being typed |
| `why` | `Bytes` | why the pair is refused, empty while it is taken |

## Functions

### free

```mach
pub fun free(b: *Table)
```

release the table and what it offers

### begin

```mach
pub fun begin(b: *Table, m: *Vector[Pair], r: *mide.core.config.Row)
```

start on a copy of a table, its values offered as the setting offers them

| Parameter | |
| :--- | :--- |
| `b` | the body |
| `m` | the table |
| `r` | the setting, a MAP |

### height

```mach
pub fun height(b: *Table) i32
```

the rows the body takes

### typing

```mach
pub fun typing(b: *Table) bool
```

whether enter and escape are the body's own now, as they are while a pair is made

### keys

```mach
pub fun keys(b: *Table, out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, p: *mide.ui.popup.Popup, b: *Table, r: *mide.core.config.Row)
```

draw the table and the pair being made, and take the body's keys

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `p` | the popup it is the body of |
| `b` | the table |
| `r` | the setting, whose rule checks each pair |

