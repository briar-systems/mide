[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **entries**

# mide.ui.body.entries

a popup's body that edits a list of texts: add, edit, remove and reorder its entries

the list is a copy, changed as the person works and taken whole when the popup is
confirmed. an entry is checked by the setting's own rule as it is typed, and one the rule
refuses is not kept, with the reason under it.

Source: [`src/ui/body/entries.mach`](../../../../src/ui/body/entries.mach)

Uses types from [`mide.core.config`](../../core/config.md), [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Entries`](#entries) | `rec` | a list being edited |

| Functions | |
| :--- | :--- |
| [`insert`](#insert) | put an entry in a list at a place at most its length, copied |
| [`replace`](#replace) | change the entry at a place, copied |
| [`remove`](#remove) | take the entry at a place out |
| [`shift`](#shift) | move the entry at a place one up or one down, as far as the list goes |
| [`free`](#free) | release the list |
| [`begin`](#begin) | start on a copy of a list |
| [`height`](#height) | the rows the body takes |
| [`typing`](#typing) | whether enter and escape are the body's own now, as they are while an entry is typed |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the list and the entry being typed, and take the body's keys |

---

## Types

### Entries

```mach
pub rec Entries {
    list: Vector[str];
    row:  usize;
    mode: u8;
    data: [CAP]u8;
    text: loom.widgets.field.Text;
    why:  Bytes;
}
```

a list being edited

| Field | Type | |
| :--- | :--- | :--- |
| `list` | `Vector[str]` | the entries, each owned |
| `row` | `usize` | the entry the list is on |
| `mode` | `u8` | IDLE, EDIT or ADD |
| `data` | `[CAP]u8` | the typed bytes |
| `text` | `loom.widgets.field.Text` | the entry being typed |
| `why` | `Bytes` | why it is refused, empty while it is taken |

## Functions

### insert

```mach
pub fun insert(list: *Vector[str], at: usize, s: str)
```

put an entry in a list at a place at most its length, copied

### replace

```mach
pub fun replace(list: *Vector[str], at: usize, s: str)
```

change the entry at a place, copied

### remove

```mach
pub fun remove(list: *Vector[str], at: usize)
```

take the entry at a place out

### shift

```mach
pub fun shift(list: *Vector[str], at: usize, down: bool) usize
```

move the entry at a place one up or one down, as far as the list goes

| Parameter | |
| :--- | :--- |
| `list` | the list |
| `at` | the entry's place |
| `down` | one down, else one up |
| **returns** | its place after |

### free

```mach
pub fun free(b: *Entries)
```

release the list

### begin

```mach
pub fun begin(b: *Entries, list: *Vector[str])
```

start on a copy of a list

### height

```mach
pub fun height(b: *Entries) i32
```

the rows the body takes

### typing

```mach
pub fun typing(b: *Entries) bool
```

whether enter and escape are the body's own now, as they are while an entry is typed

### keys

```mach
pub fun keys(b: *Entries, out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, p: *mide.ui.popup.Popup, b: *Entries, r: *mide.core.config.Row)
```

draw the list and the entry being typed, and take the body's keys

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `p` | the popup it is the body of |
| `b` | the list |
| `r` | the setting, whose rule checks each entry |

