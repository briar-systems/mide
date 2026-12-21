[mide](../README.md) / [ui](README.md) / **settings**

# mide.ui.settings

the settings view: every setting and every command's keys, in categories, each changed
in a popup made for its kind

the rows are the settings' own table and the command table, so a new setting or a new
command shows here with nothing added to this file. a change is one line set in the
user's file, the project's own or the folder's, and the settings are then read again, so
the view only ever shows what the files say and a hand edit and a change made here are
the same thing.

the categories are the rows' own, at the left with how many of each the search leaves.
a truth flips where it is. every other kind opens a popup over the view: a number is
typed or stepped within its bounds, a text is typed, a choice is picked from its list, a
list is edited entry by entry, a table pair by pair, a color and a style are picked with the interface taking
them on as they are tried, and a key is pressed.

Source: [`src/ui/settings.mach`](../../../src/ui/settings.mach)

Uses types from [`mide.core.config`](../core/config.md).

| Functions | |
| :--- | :--- |
| [`within`](#within) | whether a setting is in a category of the list |
| [`tally`](#tally) | the categories of the list in the order they are shown, with how many rows of each the search leaves: all of them, the editor's own and then one for each extension's settings |
| [`over`](#over) | draw the popup open over the view |
| [`bar`](#bar) | draw the keys of the open popup on the key bar |
| [`show`](#show) | open the settings view on what a search for a text finds, across every category |
| [`declare`](#declare) | add the commands that open the view on a part of it |
| [`view`](#view) | the settings view |

---

## Functions

### within

```mach
pub fun within(g: *Group, r: *mide.core.config.Row) bool
```

whether a setting is in a category of the list

| Parameter | |
| :--- | :--- |
| `g` | the category |
| `r` | the setting |
| **returns** | whether it is listed there |

### tally

```mach
pub fun tally(table: *mide.core.config.Row, count: usize, hit: *bool, keys: usize, out: *Vector[Group])
```

the categories of the list in the order they are shown, with how many rows of each the
search leaves: all of them, the editor's own and then one for each extension's settings

| Parameter | |
| :--- | :--- |
| `table` | the settings |
| `count` | how many |
| `hit` | for each setting, whether the search leaves it |
| `keys` | how many commands the search leaves |
| `out` | receives the categories, emptied first |

### over

```mach
pub fun over(a: *App)
```

draw the popup open over the view

it is drawn once every pane is, so it lies over all of them and no pane's edge cuts it.
when the view was not drawn, as when its tab gave way to another, it is closed instead, so
no popup is left holding the keys with nowhere to be shown.

| Parameter | |
| :--- | :--- |
| `a` | the app, once its panes are drawn |

### bar

```mach
pub fun bar(a: *App, r: loom.core.geom.Rect)
```

draw the keys of the open popup on the key bar

| Parameter | |
| :--- | :--- |
| `a` | the app, a popup open over the view |
| `r` | the key bar |

### show

```mach
pub fun show(a: *App, text: str)
```

open the settings view on what a search for a text finds, across every category

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `text` | what to search for |

### declare

```mach
pub fun declare()
```

add the commands that open the view on a part of it

### view

```mach
pub fun view(a: *App, leaf: usize, r: loom.core.geom.Rect)
```

the settings view

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane it is in |
| `r` | where it is drawn |

