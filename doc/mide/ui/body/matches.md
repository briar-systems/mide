[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **matches**

# mide.ui.body.matches

a popup's body that narrows a list as text is typed over it

the list is narrowed and ordered by a fuzzy match of the text, the best first, with those
whose detail alone holds it after them. the text as
it stands can be offered on a row of its own under the matches, so it can be chosen over
them. a match pressed or entered confirms the popup, and chosen says what it was.

Source: [`src/ui/body/matches.mach`](../../../../src/ui/body/matches.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Item`](#item) | `rec` | one thing to pick |
| [`Hit`](#hit) | `rec` | a match |
| [`Matches`](#matches) | `rec` | a list being narrowed |
| [`Chosen`](#chosen) | `tag` | what the highlighted row is |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up an empty list |
| [`free`](#free) | release what the list holds |
| [`begin`](#begin) | start over with no items, the text set and replaced by the first key typed |
| [`edit`](#edit) | have the text it started with edited, where it would be replaced by the first key |
| [`offer`](#offer) | offer the text as it stands on a row under the matches |
| [`add`](#add) | add an item to pick from |
| [`label`](#label) | the label of the item a tag names, borrowed until the list starts over, or nil |
| [`hit`](#hit-1) | the label of a match, the best first |
| [`listed`](#listed) | the rows listed: the matches, and the text as it stands where that is offered |
| [`chosen`](#chosen-1) | what the highlighted row is |
| [`light`](#light) | highlight the item a tag names, where it is among the matches |
| [`height`](#height) | the rows the body takes: the text, and the list under it |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the text and the list under it and take their keys |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `CAP` | `usize` | `512` | bytes of text typed |

## Types

### Item

```mach
pub rec Item {
    label:  str;
    detail: str;
    tag:    usize;
}
```

one thing to pick

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `str` | what is matched and shown, owned |
| `detail` | `str` | shown faint beside it, and matched where the label is not, owned, or nil |
| `tag` | `usize` | the caller's own number for it |

### Hit

```mach
pub rec Hit {
    item:  usize;
    score: i32;
}
```

a match

| Field | Type | |
| :--- | :--- | :--- |
| `item` | `usize` | the item's place |
| `score` | `i32` | how well it matched |

### Matches

```mach
pub rec Matches {
    data:  [CAP]u8;
    text:  loom.widgets.field.Text;
    items: Vector[Item];
    hits:  Vector[Hit];
    row:   usize;
    offer: str;
    stale: bool;
}
```

a list being narrowed

| Field | Type | |
| :--- | :--- | :--- |
| `data` | `[CAP]u8` | the text's bytes |
| `text` | `loom.widgets.field.Text` | the text |
| `items` | `Vector[Item]` | what there is to pick from |
| `hits` | `Vector[Hit]` | the items the text matches, best first |
| `row` | `usize` | the highlighted row |
| `offer` | `str` | what taking the text as it stands does, shown on a row under the matches, or nil |
| `stale` | `bool` | the matches need working out again |

### Chosen

```mach
pub tag Chosen: u8 {
    nothing;
    item: usize;
    typed;
}
```

what the highlighted row is

| Case | Payload | |
| :--- | :--- | :--- |
| `nothing` |  | no row, as when nothing matches |
| `item` | `usize` | a match, its tag given |
| `typed` |  | the text as it stands |

## Functions

### init

```mach
pub fun init(m: *Matches)
```

set up an empty list

### free

```mach
pub fun free(m: *Matches)
```

release what the list holds

### begin

```mach
pub fun begin(m: *Matches, start: str)
```

start over with no items, the text set and replaced by the first key typed

| Parameter | |
| :--- | :--- |
| `m` | the list |
| `start` | the text it starts with, or nil |

### edit

```mach
pub fun edit(m: *Matches)
```

have the text it started with edited, where it would be replaced by the first key

### offer

```mach
pub fun offer(m: *Matches, does: str)
```

offer the text as it stands on a row under the matches

| Parameter | |
| :--- | :--- |
| `m` | the list |
| `does` | what taking it does, which must outlive the list's use |

### add

```mach
pub fun add(m: *Matches, label: str, detail: str, tag: usize)
```

add an item to pick from

| Parameter | |
| :--- | :--- |
| `m` | the list |
| `label` | what is matched and shown, copied |
| `detail` | shown beside it, copied, or nil |
| `tag` | the caller's number for it |

### label

```mach
pub fun label(m: *Matches, tag: usize) str
```

the label of the item a tag names, borrowed until the list starts over, or nil

### hit

```mach
pub fun hit(m: *Matches, i: usize) str
```

the label of a match, the best first

### listed

```mach
pub fun listed(m: *Matches) usize
```

the rows listed: the matches, and the text as it stands where that is offered

### chosen

```mach
pub fun chosen(m: *Matches) Chosen
```

what the highlighted row is

### light

```mach
pub fun light(m: *Matches, tag: usize)
```

highlight the item a tag names, where it is among the matches

### height

```mach
pub fun height(m: *Matches) i32
```

the rows the body takes: the text, and the list under it

### keys

```mach
pub fun keys(out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, pop: *mide.ui.popup.Popup, m: *Matches)
```

draw the text and the list under it and take their keys

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `pop` | the popup it is the body of, confirmed when a row is pressed or entered |
| `m` | the list |

