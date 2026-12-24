[mide](../README.md) / [ui](README.md) / **arrange**

# mide.ui.arrange

arranging the panes: what the keys that move, cut, fold and close them do

each takes the app and a number, a side or an axis where one is meant, as a command's
function does, so the command table names them directly.

Source: [`src/ui/arrange.mach`](../../../src/ui/arrange.mach)

Uses types from [`mide.ui.panes`](panes.md).

| Functions | |
| :--- | :--- |
| [`loses`](#loses) | whether closing a tab would lose something: the last view of unsaved text, or what still runs |
| [`drop`](#drop) | take an empty pane off the screen |
| [`clear`](#clear) | close every tab of a pane without asking, then the pane |
| [`go`](#go) | move the keyboard to the pane on a side, which stays folded if it is |
| [`push`](#push) | push the focused pane's edge toward a side |
| [`carry`](#carry) | carry a tab to a pane, among its tabs or into a new pane cut from a side of it |
| [`move`](#move) | move the shown tab into the pane on a side, among its tabs |
| [`shift`](#shift) | move the shown tab one place left, with -1, or right among its pane's tabs |
| [`split`](#split) | cut the focused pane in two along an axis, the new half empty and holding the keyboard |
| [`fold`](#fold) | fold the focused pane away, or open it again |
| [`fold_at`](#fold_at) | fold a pane away, or open it again, and put the keyboard on it |
| [`zoom`](#zoom) | lay the focused pane over the whole screen, or put every pane back in its room |
| [`tab_step`](#tab_step), [`tab_pick`](#tab_pick), [`view`](#view) | |
| [`closed`](#closed) | what follows a tab's closing: an editor opened on a file ends with its last one |
| [`keep`](#keep) | have the shown tab stay, when it is a preview |
| [`shut`](#shut) | close a tab, asking first when that would lose something |
| [`close`](#close), [`close_pane`](#close_pane), [`quit`](#quit) | |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INTO` | `u8` | `4` | not a side: among a pane's own tabs |

## Functions

### loses

```mach
pub fun loses(t: *mide.ui.panes.Tab) bool
```

whether closing a tab would lose something: the last view of unsaved text, or what still runs

### drop

```mach
pub fun drop(a: *App, leaf: usize)
```

take an empty pane off the screen

### clear

```mach
pub fun clear(a: *App, leaf: usize)
```

close every tab of a pane without asking, then the pane

### go

```mach
pub fun go(a: *App, arg: i64)
```

move the keyboard to the pane on a side, which stays folded if it is

### push

```mach
pub fun push(a: *App, arg: i64)
```

push the focused pane's edge toward a side

### carry

```mach
pub fun carry(a: *App, t: mide.ui.panes.Tab, to: usize, side: u8, slot: usize)
```

carry a tab to a pane, among its tabs or into a new pane cut from a side of it

among a pane's tabs it goes to a place when one is given, which is how a tab moves within its
own pane, and after the last when none is.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `t` | the tab, by what it shows |
| `to` | the pane |
| `side` | a panes side to cut the new pane from, or INTO |
| `slot` | with INTO, the index of the tab it goes before as they are now, or panes.NONE for the end |

### move

```mach
pub fun move(a: *App, arg: i64)
```

move the shown tab into the pane on a side, among its tabs

no pane is made or resized for it. with no pane on that side nothing moves: a pane is cut
first, and the tab moved into it.

### shift

```mach
pub fun shift(a: *App, arg: i64)
```

move the shown tab one place left, with -1, or right among its pane's tabs. at either end it stays

### split

```mach
pub fun split(a: *App, arg: i64)
```

cut the focused pane in two along an axis, the new half empty and holding the keyboard

### fold

```mach
pub fun fold(a: *App, arg: i64)
```

fold the focused pane away, or open it again. the keyboard stays on it either way

### fold_at

```mach
pub fun fold_at(a: *App, leaf: usize)
```

fold a pane away, or open it again, and put the keyboard on it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |

### zoom

```mach
pub fun zoom(a: *App, arg: i64)
```

lay the focused pane over the whole screen, or put every pane back in its room

### tab_step

```mach
pub fun tab_step(a: *App, arg: i64)
```

### tab_pick

```mach
pub fun tab_pick(a: *App, arg: i64)
```

### view

```mach
pub fun view(a: *App, arg: i64)
```

### closed

```mach
pub fun closed(a: *App)
```

what follows a tab's closing: an editor opened on a file ends with its last one

### keep

```mach
pub fun keep(a: *App, arg: i64)
```

have the shown tab stay, when it is a preview

### shut

```mach
pub fun shut(a: *App, leaf: usize, tab: usize)
```

close a tab, asking first when that would lose something

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | its pane |
| `tab` | its index |

### close

```mach
pub fun close(a: *App, arg: i64)
```

### close_pane

```mach
pub fun close_pane(a: *App, arg: i64)
```

### quit

```mach
pub fun quit(a: *App, arg: i64)
```

