[mide](../README.md) / [ui](README.md) / **aside**

# mide.ui.aside

aside: a view's body parted into its list and the detail of what the list is on

the detail is beside the list where the view is at least WIDE columns. a narrower view
gives its list the whole height but for a line, the foot, that says what the list is on, and
its detail opens over the screen in a box, where there is more room than in the view.

a view parts its body each frame, and when that leaves no room for the detail it offers it
with a card: what draws it and what keys it takes. the box is drawn by over once every pane
is, for as long as the view goes on offering. in it the view's own commands keep their keys,
and one of them being run, or anything of the detail being chosen, closes it.

Source: [`src/ui/aside.mach`](../../../src/ui/aside.mach)

Uses types from [`mide.core.app`](../core/app.md).

| Functions | |
| :--- | :--- |
| [`wide`](#wide) | whether a view is wide enough to show the detail beside the list |
| [`split`](#split) | part a view's body into the list and what goes with it: the detail beside it when the view is wide, else the foot under it |
| [`box_width`](#box_width) | the width of the body of the box |
| [`offer`](#offer) | offer the detail of what a narrow view's list is on: a button on the foot opens it |
| [`close`](#close) | close the box, the keyboard going back to the list |
| [`leave`](#leave) | what a press on something of a detail does to where the keyboard is: the box closes, or beside the list the list has the keyboard |
| [`over`](#over) | draw the box open over the screen |
| [`bar`](#bar) | draw the keys of the open box on the key bar |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIDE` | `i32` | `100` | the columns a view needs to show the detail beside the list |

## Functions

### wide

```mach
pub fun wide(w: i32) bool
```

whether a view is wide enough to show the detail beside the list

### split

```mach
pub fun split(r: loom.core.geom.Rect, list: *loom.core.geom.Rect, rest: *loom.core.geom.Rect) bool
```

part a view's body into the list and what goes with it: the detail beside it when the view
is wide, else the foot under it

| Parameter | |
| :--- | :--- |
| `r` | the body |
| `list` | receives the list's part |
| `rest` | receives the detail's part, or the foot's line |
| **returns** | whether the detail has its part |

### box_width

```mach
pub fun box_width(u: *loom.core.ui.Ui) i32
```

the width of the body of the box

### offer

```mach
pub fun offer(a: *App, leaf: usize, foot: loom.core.geom.Rect, key: str, card: *mide.core.app.Card, opens: bool) loom.core.geom.Rect
```

offer the detail of what a narrow view's list is on: a button on the foot opens it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane the view is in |
| `foot` | the foot's line |
| `key` | the key the view opens it on, as the button names it |
| `card` | the detail |
| `opens` | the view was asked for it this frame |
| **returns** | what the button leaves of the foot, for a word on what the list is on |

### close

```mach
pub fun close(a: *App)
```

close the box, the keyboard going back to the list

### leave

```mach
pub fun leave(a: *App, leaf: usize)
```

what a press on something of a detail does to where the keyboard is: the box closes, or
beside the list the list has the keyboard

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane of the view |

### over

```mach
pub fun over(a: *App)
```

draw the box open over the screen. it goes when its view was not drawn narrow this frame

### bar

```mach
pub fun bar(a: *App, r: loom.core.geom.Rect)
```

draw the keys of the open box on the key bar

