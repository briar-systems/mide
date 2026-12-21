[mide](../README.md) / [ui](README.md) / **menu**

# mide.ui.menu

the menu a press of the right button opens: the commands for what was pressed

the press first acts as a left press would: the tab is shown, the tree's entry selected,
the cursor placed. the menu is then the rows of that place, each a command by its name, and a row
that is chosen runs its command as a key would. so a menu has no doing of its own, and a
row added here is all a new entry takes. a command for one kind of view has its row on
that kind alone, the press having put the keyboard there.

Source: [`src/ui/menu.mach`](../../../src/ui/menu.mach)

Uses types from [`mide.core.app`](../core/app.md).

| Type | | |
| :--- | :--- | :--- |
| [`Row`](#row) | `rec` | one row of a menu |

| Functions | |
| :--- | :--- |
| [`add`](#add) | add a row to a place's menu for an owner |
| [`drop`](#drop) | take away every row an owner added |
| [`open`](#open) | open the menu of a place where the right button was pressed this frame |
| [`view`](#view) | draw the open menu and run what is chosen in it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `TAB` | `mide.core.app.Place` | `0` | a tab in a pane's header |
| `FILES` | `mide.core.app.Place` | `1` | an entry of the file tree |
| `DOC` | `mide.core.app.Place` | `2` | a document's text |
| `PANE` | `mide.core.app.Place` | `3` | anything else a pane shows |

## Types

### Row

```mach
pub rec Row {
    at:      mide.core.app.Place;
    command: str;
    label:   str;
    owner:   u16;
    busy:    bool;
}
```

one row of a menu

| Field | Type | |
| :--- | :--- | :--- |
| `at` | `mide.core.app.Place` | the place whose menu it is in |
| `command` | `str` | the command's name |
| `label` | `str` | what the row says |
| `owner` | `u16` | who added it: 0 for the editor itself, else the extension, which owns its text |
| `busy` | `bool` | offered only while a build, a program or the debugger runs |

## Functions

### add

```mach
pub fun add(at: mide.core.app.Place, command: str, label: str, owner: u16)
```

add a row to a place's menu for an owner

| Parameter | |
| :--- | :--- |
| `at` | the place |
| `command` | the name of the command it runs, copied |
| `label` | what the row says, copied |
| `owner` | the extension adding it |

### drop

```mach
pub fun drop(owner: u16)
```

take away every row an owner added

### open

```mach
pub fun open(a: *App, at: mide.core.app.Place)
```

open the menu of a place where the right button was pressed this frame

| Parameter | |
| :--- | :--- |
| `a` | the app, what was pressed already shown, selected or holding the cursor |
| `at` | the place |

### view

```mach
pub fun view(a: *App)
```

draw the open menu and run what is chosen in it

| Parameter | |
| :--- | :--- |
| `a` | the app, once everything under the menu is drawn |

