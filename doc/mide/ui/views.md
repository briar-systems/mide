[mide](../README.md) / [ui](README.md) / **views**

# mide.ui.views

the views on screen: which pane a view or a document opens in, and tabs added, taken and closed

any pane takes any kind of view. a kind's row of app.VIEWS says where one opens when it is
asked for and is not on screen, and the functions here are the only ones that decide it.

Source: [`src/ui/views.mach`](../../../src/ui/views.mach)

Uses types from [`mide.core.app`](../core/app.md), [`mide.core.panels`](../core/panels.md), [`mide.term.terminal`](../term/terminal.md), [`mide.text.doc`](../text/doc.md), [`mide.ui.panes`](panes.md).

| Type | | |
| :--- | :--- | :--- |
| [`Stay`](#stay) | `def` | what becomes of the tab a file is shown in |
| [`Own`](#own) | `rec` | what a kind does with the item each of its tabs has, nil for what it has none of |

| Functions | |
| :--- | :--- |
| [`home`](#home) | the pane a document opens in |
| [`focus_doc`](#focus_doc) | move the keyboard to where documents are |
| [`add`](#add) | add a tab to a pane and show it |
| [`add_file`](#add_file) | add a file's tab to a pane and show it |
| [`keep`](#keep) | keep every tab of a document that is a preview |
| [`settle`](#settle) | keep the previews that were changed, and all of them where the settings want none |
| [`lodge`](#lodge) | give something an agent made a tab of its own |
| [`lift`](#lift) | lift a tab out of its pane without ending what it shows, as a move does |
| [`take`](#take) | take a tab that is closing out of its pane |
| [`close_tab`](#close_tab) | close a tab, whatever it holds and without asking |
| [`give_back`](#give_back) | the tab that had the keyboard as lines were asked for has it again, once they are saved or closed, when it is still open |
| [`let_go`](#let_go) | close a document, whose last tab is closed or which had none |
| [`tabbed`](#tabbed) | whether some pane has a tab for a document, shown or not |
| [`view_of`](#view_of) | the view of a document for a new tab of it: the one it was made with while no tab has it, so that a document's views are its tabs, else another |
| [`end`](#end) | end what a tab shows that no pane shows any more: a document's view, the document with its last, or the thing of a kind with things of its own |
| [`dock`](#dock) | the pane a view opens in when nothing shows its kind: with its group, else beside what shares its side of the screen, in the order of the groups, else a new band along that side |
| [`dock_as`](#dock_as) | the pane a view opens in by what it is, a panel's side and group being its own |
| [`terminal_in`](#terminal_in) | start a shell in a new tab of a pane, in the folder tools run in |
| [`terminal_at`](#terminal_at) | start a shell in a new tab of a pane |
| [`shell`](#shell) | start a shell, for a tab to show |
| [`put`](#put) | put a view in a pane: a new one of a kind with several, the one there is of the others |
| [`can_put`](#can_put) | whether put has a view of a kind to give a pane: one it makes, or one there is |
| [`show_panel`](#show_panel) | show a panel, opening it where it docks when it is not on screen |
| [`put_panel`](#put_panel) | put a panel in a pane, moving it there from where it is |
| [`reveal`](#reveal) | bring a view that is on screen to the front of its pane, and leave the panes as they are |
| [`show`](#show) | show a view, opening it where its kind docks when it is not on screen |
| [`raise`](#raise) | bring a view forward for something that happened in it and was not asked for |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `KEPT` | `Stay` | `0` | it is there until it is closed |
| `PREVIEW` | `Stay` | `1` | the next file looked at takes it, until it is kept |
| `OWN` | `[app.KINDS]Own` | `[app.KINDS]Own{...}` | the kinds whose tabs have items of their own that are not documents, in the order of the app's kinds |

## Types

### Stay

```mach
pub def Stay: u8
```

what becomes of the tab a file is shown in

### Own

```mach
pub rec Own {
    make: fun(*App, usize) bool;
    end:  fun(ptr);
    runs: fun(ptr) bool;
    tick: fun(ptr) bool;
}
```

what a kind does with the item each of its tabs has, nil for what it has none of

| Field | Type | |
| :--- | :--- | :--- |
| `make` | `fun(*App, usize) bool` | start one in a new tab of a pane, for a kind a user makes |
| `end` | `fun(ptr)` | end one and free it |
| `runs` | `fun(ptr) bool` | whether ending one would lose something |
| `tick` | `fun(ptr) bool` | take in what came for one since the last frame, false when it is over and its tab goes |

## Functions

### home

```mach
pub fun home(a: *App) usize
```

the pane a document opens in

a pane standing empty is filled first when the keyboard is in a view that is not a document,
the file tree above all. else it is the pane last used that shows a document or nothing, else
any that holds one, else an empty one, else a new one.

### focus_doc

```mach
pub fun focus_doc(a: *App)
```

move the keyboard to where documents are

### add

```mach
pub fun add(a: *App, leaf: usize, kind: mide.core.app.Kind, item: ptr)
```

add a tab to a pane and show it

### add_file

```mach
pub fun add_file(a: *App, leaf: usize, kind: mide.core.app.Kind, item: ptr, stay: Stay)
```

add a file's tab to a pane and show it

a preview takes the place of the one its pane has, which is closed. one with changes not on
disk is kept instead, and a new tab made.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| `kind` | what shows the file |
| `item` | the view of it |
| `stay` | KEPT or PREVIEW, which is KEPT too where the settings want none |

### keep

```mach
pub fun keep(a: *App, d: *Doc)
```

keep every tab of a document that is a preview

### settle

```mach
pub fun settle(a: *App)
```

keep the previews that were changed, and all of them where the settings want none

### lodge

```mach
pub fun lodge(a: *App, leaf: usize, kind: mide.core.app.Kind, item: ptr, behind: bool) usize
```

give something an agent made a tab of its own

it is shown in its pane, unless the user is at work in that pane: it never takes the
keyboard, nor the place of what they are looking at.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane, or panes.NONE for where its kind docks |
| `kind` | what it is |
| `item` | the thing, which the tab owns from here |
| `behind` | leave its pane as it is, the tab it shows and folded or not, for a thing that is not what is to be looked at |
| **returns** | the pane it is in |

### lift

```mach
pub fun lift(a: *App, leaf: usize, tab: usize)
```

lift a tab out of its pane without ending what it shows, as a move does. the pane stays,
empty when the tab was its last

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| `tab` | the tab's index |

### take

```mach
pub fun take(a: *App, leaf: usize, tab: usize)
```

take a tab that is closing out of its pane

a pane goes with its last tab, but for the screen's only one and the last one documents
open in, which stay empty.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| `tab` | the tab's index |

### close_tab

```mach
pub fun close_tab(a: *App, leaf: usize, tab: usize)
```

close a tab, whatever it holds and without asking

### give_back

```mach
pub fun give_back(a: *App)
```

the tab that had the keyboard as lines were asked for has it again, once they are saved or
closed, when it is still open

### let_go

```mach
pub fun let_go(a: *App, d: *Doc)
```

close a document, whose last tab is closed or which had none

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document, freed with its views and its undo |

### tabbed

```mach
pub fun tabbed(a: *App, d: *Doc) bool
```

whether some pane has a tab for a document, shown or not

### view_of

```mach
pub fun view_of(a: *App, d: *Doc) *mide.text.doc.View
```

the view of a document for a new tab of it: the one it was made with while no tab has it,
so that a document's views are its tabs, else another

### end

```mach
pub fun end(a: *App, t: mide.ui.panes.Tab)
```

end what a tab shows that no pane shows any more: a document's view, the document with its
last, or the thing of a kind with things of its own

### dock

```mach
pub fun dock(a: *App, kind: mide.core.app.Kind) usize
```

the pane a view opens in when nothing shows its kind: with its group, else beside what
shares its side of the screen, in the order of the groups, else a new band along that side

### dock_as

```mach
pub fun dock_as(a: *App, want: mide.core.app.Info) usize
```

the pane a view opens in by what it is, a panel's side and group being its own

### terminal_in

```mach
pub fun terminal_in(a: *App, leaf: usize) bool
```

start a shell in a new tab of a pane, in the folder tools run in

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| **returns** | whether one runs |

### terminal_at

```mach
pub fun terminal_at(a: *App, leaf: usize, dir: str) bool
```

start a shell in a new tab of a pane

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| `dir` | the folder it starts in |
| **returns** | whether one runs |

### shell

```mach
pub fun shell(a: *App, dir: str, rows: i32, cols: i32) *mide.term.terminal.Terminal
```

start a shell, for a tab to show

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `dir` | the folder it starts in |
| `rows` | the rows it is to have, until it is drawn |
| `cols` | the columns |
| **returns** | the terminal, which the tab it is given owns, or nil when it did not start, which is said |

### put

```mach
pub fun put(a: *App, leaf: usize, kind: mide.core.app.Kind)
```

put a view in a pane: a new one of a kind with several, the one there is of the others

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane |
| `kind` | what to show, not a document |

### can_put

```mach
pub fun can_put(a: *App, kind: mide.core.app.Kind) bool
```

whether put has a view of a kind to give a pane: one it makes, or one there is

### show_panel

```mach
pub fun show_panel(a: *App, p: *mide.core.panels.Panel, grab: bool, stay: Stay) usize
```

show a panel, opening it where it docks when it is not on screen

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `p` | the panel |
| `grab` | give it the keyboard |
| `stay` | what becomes of its tab, for a view of a file. asked to be KEPT, one there is is |
| **returns** | the pane it is in |

### put_panel

```mach
pub fun put_panel(a: *App, leaf: usize, p: *mide.core.panels.Panel)
```

put a panel in a pane, moving it there from where it is

### reveal

```mach
pub fun reveal(a: *App, kind: mide.core.app.Kind) usize
```

bring a view that is on screen to the front of its pane, and leave the panes as they are

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `kind` | the view, not a document |
| **returns** | the pane it is in, or panes.NONE when it is nowhere |

### show

```mach
pub fun show(a: *App, kind: mide.core.app.Kind, grab: bool) usize
```

show a view, opening it where its kind docks when it is not on screen

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `kind` | what to show, not a document |
| `grab` | give it the keyboard |
| **returns** | the pane it is in |

### raise

```mach
pub fun raise(a: *App, kind: mide.core.app.Kind, grab: bool)
```

bring a view forward for something that happened in it and was not asked for

it opens only when the settings say views open themselves. otherwise one that is on
screen comes to the front of its pane, and the panes stay as they are.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `kind` | the view, not a document |
| `grab` | give it the keyboard when it opens |

