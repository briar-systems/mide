[mide](../README.md) / [ui](README.md) / **popup**

# mide.ui.popup

a popup: a box over a view that changes one thing, around a body of the caller's own

every popup has the same frame: a title, a line about what it changes, where the value
now is from and a reset to its default, the body, and a key bar under it that names every
key the popup takes. the body is drawn between begin and end and takes its own keys first,
so a key the body uses never reaches the frame. what the body leaves of enter and escape
confirm and cancel, and a press outside the box cancels too.

each entry of the key bar is a button: a press on it is the key. the frame's own come
back from end, and a body's are asked for with clicked while the body is drawn.

Source: [`src/ui/popup.mach`](../../../src/ui/popup.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Key`](#key) | `rec` | a key the popup takes, shown on its key bar |
| [`Keys`](#keys) | `rec` | the keys of a key bar, in the order they are shown |
| [`Place`](#place) | `tag` | where a popup is put |
| [`Head`](#head) | `rec` | what a popup is and holds, given to begin |
| [`Outcome`](#outcome) | `tag` | what a frame of a popup came to |
| [`Popup`](#popup) | `rec` | an open popup, from begin to end |

| Functions | |
| :--- | :--- |
| [`add`](#add) | name one more key on a key bar |
| [`all`](#all) | every key a popup takes: its body's, then enter, escape and the reset |
| [`bar_rows`](#bar_rows) | the rows a key bar takes in a width |
| [`bar`](#bar) | draw a key bar, wrapping its entries onto as many rows as the rect has |
| [`wrapped`](#wrapped) | the rows text takes wrapped to a width, at most a number of them |
| [`print_wrapped`](#print_wrapped) | draw text wrapped to a rect, the last row cut with an ellipsis when it runs on |
| [`begin`](#begin) | open a popup and draw its frame, its body left to the caller |
| [`clicked`](#clicked) | whether the entry of a body's key on the bar was pressed this frame |
| [`confirm`](#confirm) | have the popup confirm, as enter in a body's field does |
| [`end`](#end) | close a popup begin opened, taking what keys its body left |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KEYS` | `usize` | `12` | the most keys a key bar names |
| `NONE` | `u8` | `255` | no key of the bar |

## Types

### Key

```mach
pub rec Key {
    key:   str;
    label: str;
    id:    u8;
}
```

a key the popup takes, shown on its key bar

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | its name, as "Up/Down" |
| `label` | `str` | what it does, in a word or two |
| `id` | `u8` | the body's own number for it, given back when its entry is pressed |

### Keys

```mach
pub rec Keys {
    n:  usize;
    at: [KEYS]Key;
}
```

the keys of a key bar, in the order they are shown

### Place

```mach
pub tag Place: u8 {
    over:  loom.core.geom.Rect;
    under: loom.core.geom.Rect;
    top:   loom.core.geom.Rect;
}
```

where a popup is put

| Case | Payload | |
| :--- | :--- | :--- |
| `over` | `loom.core.geom.Rect` | centered over an area, as the view it changes |
| `under` | `loom.core.geom.Rect` | just under a row, or over it where there is no room under it |
| `top` | `loom.core.geom.Rect` | centered across an area, a row below its top, as the palette is |

### Head

```mach
pub rec Head {
    key:   str;
    title: str;
    about: str;
    from:  str;
    reset: bool;
    chord: bool;
    enter: str;
    esc:   str;
    keys:  Keys;
    look:  loom.core.cell.Style;
    w:     i32;
    h:     i32;
    place: Place;
}
```

what a popup is and holds, given to begin

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `str` | its id |
| `title` | `str` | what it changes, in its top edge |
| `about` | `str` | a line about it, wrapped, or nil |
| `from` | `str` | where the value now is from, as "default" or "yours", or nil for no such line |
| `reset` | `bool` | there is a default to put it back to, by the button on its line |
| `chord` | `bool` | ctrl+r puts it back too, where the body does not take every key itself |
| `enter` | `str` | what enter does, or nil where enter is the body's own |
| `esc` | `str` | what escape does, or nil where escape is the body's own |
| `keys` | `Keys` | the body's keys, named before the frame's |
| `look` | `loom.core.cell.Style` | how a key's name is drawn on the bar |
| `w` | `i32` | the body's columns |
| `h` | `i32` | the body's rows |
| `place` | `Place` | where the popup goes |

### Outcome

```mach
pub tag Outcome: u8 {
    open;
    cancel;
    confirm;
    reset;
}
```

what a frame of a popup came to

### Popup

```mach
pub rec Popup {
    m:     loom.widgets.modal.Modal;
    head:  Head;
    body:  loom.core.geom.Rect;
    press: u8;
}
```

an open popup, from begin to end

| Field | Type | |
| :--- | :--- | :--- |
| `m` | `loom.widgets.modal.Modal` | the box |
| `head` | `Head` | what it was opened with |
| `body` | `loom.core.geom.Rect` | where the caller draws |
| `press` | `u8` | the entry of the key bar pressed this frame, a key's id or NONE |

## Functions

### add

```mach
pub fun add(k: *Keys, key: str, label: str, id: u8)
```

name one more key on a key bar

| Parameter | |
| :--- | :--- |
| `k` | the keys |
| `key` | its name |
| `label` | what it does |
| `id` | the number clicked gives back for it |

### all

```mach
pub fun all(h: *Head, out: *Keys)
```

every key a popup takes: its body's, then enter, escape and the reset

| Parameter | |
| :--- | :--- |
| `h` | the popup |
| `out` | receives them |

### bar_rows

```mach
pub fun bar_rows(k: *Keys, w: i32) i32
```

the rows a key bar takes in a width

| Parameter | |
| :--- | :--- |
| `k` | the keys |
| `w` | the columns |
| **returns** | the rows |

### bar

```mach
pub fun bar(u: *loom.core.ui.Ui, k: *Keys, r: loom.core.geom.Rect, look: loom.core.cell.Style, label: loom.core.cell.Style) u8
```

draw a key bar, wrapping its entries onto as many rows as the rect has

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `k` | the keys |
| `r` | where it goes |
| `look` | how a key's name is drawn |
| `label` | how what it does is drawn |
| **returns** | the id of the entry a press landed on, or NONE |

### wrapped

```mach
pub fun wrapped(s: str, w: i32, most: i32) i32
```

the rows text takes wrapped to a width, at most a number of them

| Parameter | |
| :--- | :--- |
| `s` | the text |
| `w` | the columns |
| `most` | the most rows counted |
| **returns** | the rows |

### print_wrapped

```mach
pub fun print_wrapped(u: *loom.core.ui.Ui, r: loom.core.geom.Rect, s: str, st: loom.core.cell.Style)
```

draw text wrapped to a rect, the last row cut with an ellipsis when it runs on

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `r` | where it goes |
| `s` | the text |
| `st` | how it is drawn |

### begin

```mach
pub fun begin(u: *loom.core.ui.Ui, h: *Head) Popup
```

open a popup and draw its frame, its body left to the caller

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `h` | the popup |
| **returns** | the open popup, its body's rect in body |

### clicked

```mach
pub fun clicked(p: *Popup, id: u8) bool
```

whether the entry of a body's key on the bar was pressed this frame

| Parameter | |
| :--- | :--- |
| `p` | the open popup |
| `id` | the key's id |
| **returns** | it was |

### confirm

```mach
pub fun confirm(p: *Popup)
```

have the popup confirm, as enter in a body's field does

### end

```mach
pub fun end(u: *loom.core.ui.Ui, p: *Popup) Outcome
```

close a popup begin opened, taking what keys its body left

| Parameter | |
| :--- | :--- |
| `u` | the ui the popup is in |
| `p` | the popup |
| **returns** | what the frame came to: open, or cancelled, confirmed or reset |

