[mide](../README.md) / [ui](README.md) / **layout**

# mide.ui.layout

the arrangement of the panes as one line of text, written and read

a pane is the names of its views with commas between, as app.VIEWS names them: `file` is
where documents open, `empty` a pane with nothing in it, and a * goes before the one that
is shown when that is not the first. a name with more in it than letters, digits, _, - and .,
as an extension's panel `briar-systems/git.changes` has, is in single quotes, so its / is
not read as a cut. panes side by side have | between them and panes stacked have /, and
brackets go around a group that is cut the other way:

    files:28 | (file / problems,terminal:12)

after a pane or a group, :28 holds it at 28 cells, :40% gives it that share of what the
panes of its row share (to a tenth, as :40.5%), and :folded folds it away. panes with no
size share alike.

the line is a setting, so a hand may have written it: nothing of the screen changes until
all of it has been read.

a project's state keeps the panes in the same line, numbered: each tab with a thing of its
own is its view's name and #n, its place in a table of tabs kept beside the line, so
`file#0,*file#1 | terminal#2` is three tabs in order with the second shown. a canvas is
named too, and every cut is written as one pair, its size exactly as the tree holds it.

Source: [`src/ui/layout.mach`](../../../src/ui/layout.mach)

Uses types from [`mide.ui.panes`](panes.md).

| Functions | |
| :--- | :--- |
| [`write`](#write) | append the arrangement of a tree as a line |
| [`write_numbered`](#write_numbered) | append a tree exactly as a numbered line, for a project's state |
| [`raise`](#raise) | arrange the panes as a numbered line says, from nothing, each tab taking what the table has at its number |
| [`apply`](#apply) | arrange the panes as a line says, everything that is open keeping a place |
| [`start`](#start) | arrange the panes as the settings keep them, for a folder as it is opened |
| [`keep`](#keep) | keep the arrangement there is in a settings file, as its ui.layout |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `USED` | `u8` | `255` | a tab given its place in the new arrangement, from the screen or a table |

## Functions

### write

```mach
pub fun write(l: *mide.ui.panes.Layout, editor: usize, out: *Bytes)
```

append the arrangement of a tree as a line

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `editor` | the pane documents open in, or panes.NONE |
| `out` | receives the line |

### write_numbered

```mach
pub fun write_numbered(l: *mide.ui.panes.Layout, editor: usize, out: *Bytes, tabs: *Vector[mide.ui.panes.Tab], focus: *usize, docs: *usize)
```

append a tree exactly as a numbered line, for a project's state

| Parameter | |
| :--- | :--- |
| `l` | the tree |
| `editor` | the pane documents open in, or panes.NONE |
| `out` | receives the line |
| `tabs` | receives the tab of each number in it, a thing two tabs show numbered once |
| `focus` | receives the place of the pane with the keyboard among the panes as the line has them |
| `docs` | receives the place of the pane documents open in, or NONE |

### raise

```mach
pub fun raise(a: *App, text: str, tabs: *Vector[mide.ui.panes.Tab], focus: usize, docs: usize, why: *Bytes) bool
```

arrange the panes as a numbered line says, from nothing, each tab taking what the table
has at its number

the tree is made whole as it was. a number whose thing could not be made again, as a file
that is gone, leaves no tab, and its pane keeps the rest. a view with no number is the
editor's one of its kind, put where the line has it.

| Parameter | |
| :--- | :--- |
| `a` | the app, its panes empty |
| `text` | the line |
| `tabs` | the table: the kind and the thing of each number, nil for one that could not be made. each tab placed is marked USED, so the caller ends what was given no place |
| `focus` | the place among the panes of the one to have the keyboard |
| `docs` | the place of the pane documents open in, or NONE |
| `why` | receives why the line cannot be read |
| **returns** | whether it was read: nothing changed when it was not |

### apply

```mach
pub fun apply(a: *App, text: str) bool
```

arrange the panes as a line says, everything that is open keeping a place

the documents go to the first pane the line gives to `file`, a terminal that runs takes the
place of one the line names, and a view the line leaves out is put away. what the line has
no place for is not closed: it goes where it would open.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `text` | the line |
| **returns** | whether it was read: the panes are as they were when it was not |

### start

```mach
pub fun start(a: *App) bool
```

arrange the panes as the settings keep them, for a folder as it is opened

| Parameter | |
| :--- | :--- |
| `a` | the app |
| **returns** | whether an arrangement is kept and was read |

### keep

```mach
pub fun keep(a: *App, path: str) bool
```

keep the arrangement there is in a settings file, as its ui.layout

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the settings file |
| **returns** | whether it was written, the settings then to be read again |

