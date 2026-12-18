[mide](../README.md) / [base](README.md) / **store**

# mide.base.store

a settings file as text: one key set or dropped, every other line left as it was written

the file is the user's to edit by hand, so a change made for them touches one line. a key
is looked for in its table, live or commented out, and its line is rewritten where it
stands. a key the table does not have goes at the table's end, and a table the file does
not have goes at the file's end.

Source: [`src/base/store.mach`](../../../src/base/store.mach)

| Functions | |
| :--- | :--- |
| [`put`](#put) | set a key of a table |
| [`get`](#get) | the value a table's live line gives a key |
| [`drop`](#drop) | take away the live line that sets a key |
| [`drop_valued`](#drop_valued) | take away every live line of a table that gives a value, whatever its key |
| [`item_put`](#item_put) | set a key of an item of an array of tables, rewriting its line where it stands, or adding one at the item's end |
| [`item_drop`](#item_drop) | take away the live line of an item of an array of tables that sets a key |
| [`item_cut`](#item_cut) | take away an item of an array of tables whole: its lines take the blank line after them with them, and the last item the one before it |

---

## Functions

### put

```mach
pub fun put(t: *Bytes, section: str, key: str, value: str, live: bool)
```

set a key of a table

a line that sets it already, live or commented out, is rewritten in place, a comment after
its value kept. with none, a
live line goes at the table's end, the table made at the file's end when it is missing,
and a commented one is not written at all.

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `section` | the table |
| `key` | the key as the file writes it, its quotes with it when it has them |
| `value` | the value as the file writes it |
| `live` | the line sets the key, where false leaves it commented out as a default |

### get

```mach
pub fun get(t: *Bytes, section: str, key: str, out: *Bytes) bool
```

the value a table's live line gives a key

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `section` | the table |
| `key` | the key as the file writes it |
| `out` | receives the value as written |
| **returns** | whether a live line sets it |

### drop

```mach
pub fun drop(t: *Bytes, section: str, key: str) bool
```

take away the live line that sets a key

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `section` | the table |
| `key` | the key as the file writes it |
| **returns** | whether there was one |

### drop_valued

```mach
pub fun drop_valued(t: *Bytes, section: str, value: str) usize
```

take away every live line of a table that gives a value, whatever its key

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `section` | the table |
| `value` | the value as the file writes it |
| **returns** | how many there were |

### item_put

```mach
pub fun item_put(t: *Bytes, array: str, name: str, key: str, value: str) bool
```

set a key of an item of an array of tables, rewriting its line where it stands, or adding
one at the item's end

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `array` | the array, as task |
| `name` | the item's name |
| `key` | the key as the file writes it |
| `value` | the value as the file writes it |
| **returns** | whether the file has the item |

### item_drop

```mach
pub fun item_drop(t: *Bytes, array: str, name: str, key: str) bool
```

take away the live line of an item of an array of tables that sets a key

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `array` | the array |
| `name` | the item's name |
| `key` | the key |
| **returns** | whether there was one |

### item_cut

```mach
pub fun item_cut(t: *Bytes, array: str, name: str) bool
```

take away an item of an array of tables whole: its lines take the blank line after them
with them, and the last item the one before it

| Parameter | |
| :--- | :--- |
| `t` | the file's text |
| `array` | the array |
| `name` | the item's name |
| **returns** | whether there was one |

