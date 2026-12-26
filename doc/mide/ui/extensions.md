[mide](../README.md) / [ui](README.md) / **extensions**

# mide.ui.extensions

the extensions view: the list of extensions beside what the picked one is

what is listed and what each extension is are manage's, and every action is one of its
commands, run by a key or by the button that names the key. the view keeps only how the
list is narrowed and which row it is on: a filter, what is searched for, and the row.

the list is at the left and the picked extension's detail at the right, or under the list
where the view is narrower than aside.WIDE columns.

Source: [`src/ui/extensions.mach`](../../../src/ui/extensions.mach)

Uses types from [`mide.ext.manage`](../ext/manage.md).

| Type | | |
| :--- | :--- | :--- |
| [`Filter`](#filter) | `def` | which extensions the list shows |

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the command that shows what can be brought up to date |
| [`looking`](#looking) | what the view is searched for and the name of its filter, as a project keeps them |
| [`look`](#look) | search the view for a text and filter it by a filter's name, as a project kept them |
| [`fits`](#fits) | whether a filter shows an item |
| [`matches`](#matches) | whether a search finds an item, in its id, its name or what it says it does |
| [`before`](#before) | whether an item comes before another: by name, and by account where two share one |
| [`narrow`](#narrow) | the items a filter and a search leave, in the list's order |
| [`count`](#count) | how many items a filter and a search leave |
| [`state`](#state) | what a person needs to know of an item before pressing anything, for its state column |
| [`ago`](#ago) | how long ago something was, in the largest unit it has |
| [`index_said`](#index_said) | what an index's last read came to |
| [`view`](#view) | the extensions view |
| [`text`](#text) | the list as text, a row for each extension as it reads: its name, its owner, its version and its state |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `ALL` | `Filter` | `0` |  |
| `INSTALLED` | `Filter` | `1` |  |
| `UPDATES` | `Filter` | `2` | installed, with a newer pin in its index that this mide can take |
| `AVAILABLE` | `Filter` | `3` | in an index, and not installed |
| `DEV` | `Filter` | `4` |  |
| `FILTERS` | `usize` | `5` |  |

## Types

### Filter

```mach
pub def Filter: u8
```

which extensions the list shows

## Functions

### declare

```mach
pub fun declare()
```

add the command that shows what can be brought up to date

### looking

```mach
pub fun looking(out: *Bytes) str
```

what the view is searched for and the name of its filter, as a project keeps them

| Parameter | |
| :--- | :--- |
| `out` | receives the search |
| **returns** | the filter's name |

### look

```mach
pub fun look(text: str, name: str)
```

search the view for a text and filter it by a filter's name, as a project kept them

| Parameter | |
| :--- | :--- |
| `text` | the search, or nil for none |
| `name` | the filter's name, or nil for all |

### fits

```mach
pub fun fits(it: *Item, f: Filter) bool
```

whether a filter shows an item

### matches

```mach
pub fun matches(it: *Item, needle: *u8, n: usize) bool
```

whether a search finds an item, in its id, its name or what it says it does

### before

```mach
pub fun before(p: *Item, q: *Item) bool
```

whether an item comes before another: by name, and by account where two share one

### narrow

```mach
pub fun narrow(items: *Vector[Item], f: Filter, needle: *u8, n: usize, out: *Vector[usize])
```

the items a filter and a search leave, in the list's order

| Parameter | |
| :--- | :--- |
| `items` | every item |
| `f` | the filter |
| `needle` | what is searched for |
| `n` | its length |
| `out` | receives each item's index |

### count

```mach
pub fun count(items: *Vector[Item], f: Filter, needle: *u8, n: usize) usize
```

how many items a filter and a search leave

### state

```mach
pub fun state(it: *Item, out: *Bytes) loom.core.theme.Tone
```

what a person needs to know of an item before pressing anything, for its state column

| Parameter | |
| :--- | :--- |
| `it` | the item |
| `out` | receives the text |
| **returns** | how it is colored |

### ago

```mach
pub fun ago(ms: i64, out: *Bytes)
```

how long ago something was, in the largest unit it has

| Parameter | |
| :--- | :--- |
| `ms` | the milliseconds since |
| `out` | receives it, as 3m ago |

### index_said

```mach
pub fun index_said(ix: *mide.ext.manage.Index, now: i64, out: *Bytes)
```

what an index's last read came to

| Parameter | |
| :--- | :--- |
| `ix` | the index |
| `now` | the time now, as clock.now has it |
| `out` | receives it, its name first |

### view

```mach
pub fun view(a: *App, leaf: usize, r: loom.core.geom.Rect)
```

the extensions view

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane it is in |
| `r` | where it is drawn |

### text

```mach
pub fun text(out: *Bytes)
```

the list as text, a row for each extension as it reads: its name, its owner, its version
and its state

| Parameter | |
| :--- | :--- |
| `out` | receives it |

