[mide](../README.md) / [core](README.md) / **docs**

# mide.core.docs

the open documents: opened, found, shown, renamed and saved

a document is held once however many tabs show it. opening a path that is open shows the
document there is, and the file it came from is written and followed here.

Source: [`src/core/docs.mach`](../../../src/core/docs.mach)

Uses types from [`mide.core.panels`](panels.md), [`mide.ui.views`](../ui/views.md).

| Functions | |
| :--- | :--- |
| [`make`](#make) | a new empty document in no tab yet, its one view for the tab that will show it |
| [`loaded`](#loaded) | have a file's document, reading it when it is not open, in no tab yet |
| [`place`](#place) | find the project a folder is in, and the language it is a project of |
| [`respeak`](#respeak) | find every document's language again once the languages have changed, and the folders' projects |
| [`fresh`](#fresh) | a new empty document, shown |
| [`repath`](#repath) | give a document another path, as when it is saved under a new name or its file is moved |
| [`moved`](#moved) | follow a file or a folder to where it was moved: the documents open from it, and the breakpoints set in it |
| [`doc_at`](#doc_at) | the open document with a path, or nil |
| [`tend`](#tend) | look after the tabs that are previews, and the documents that have no tab, which an agent left so |
| [`hold`](#hold) | have a file open in a tab, reading it when it is not, without showing it |
| [`seen`](#seen) | a pane that shows a document now, the one documents open in before any other |
| [`show`](#show) | have a document be the tab shown where documents open, the keyboard left where it is |
| [`viewer`](#viewer) | the view a file opens in when it is not a text document: the one it is open in already, else one made of the opener named, else of the one chosen for it |
| [`reviewer`](#reviewer) | the view a file a project kept opens in again |
| [`open_file`](#open_file) | open a file a person asked for, as viewer chooses |
| [`open_with`](#open_with) | open a file a person asked for in the view of an opener, or as viewer chooses |
| [`open`](#open) | open a file where documents open, in a view of its own when that pane does not show it |
| [`visit`](#visit) | go to a file something points into, by a view it already has when there is one |
| [`page`](#page) | show a text that is no file's in a tab of its own, in place of what the page of its name showed |
| [`draft`](#draft) | a document with no file for a person to write lines in, as an extension asked for them, taking the keyboard |
| [`jump`](#jump) | put the cursor at a place in the shown document, a third of the way down the view |
| [`save`](#save) | write a document to its path |
| [`unsaved`](#unsaved) | how many documents hold changes not on disk |

---

## Functions

### make

```mach
pub fun make(a: *App) *Doc
```

a new empty document in no tab yet, its one view for the tab that will show it

### loaded

```mach
pub fun loaded(a: *App, path: str) *Doc
```

have a file's document, reading it when it is not open, in no tab yet

a path that names no file opens empty, and the file is made when it is saved.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file's absolute path |
| **returns** | its document, or nil when it is there and cannot be read |

### place

```mach
pub fun place(a: *App, at: usize, prefer: usize)
```

find the project a folder is in, and the language it is a project of

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `at` | the folder's place |
| `prefer` | the language it is rather of where its folder holds the marks of several, or NONE |

### respeak

```mach
pub fun respeak(a: *App)
```

find every document's language again once the languages have changed, and the folders' projects

### fresh

```mach
pub fun fresh(a: *App) *Doc
```

a new empty document, shown

### repath

```mach
pub fun repath(a: *App, d: *Doc, path: str)
```

give a document another path, as when it is saved under a new name or its file is moved

the language server knows a document by its path, so it is closed there and opened again
under the new one by the next sync.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document |
| `path` | the new path, copied |

### moved

```mach
pub fun moved(a: *App, from: str, to: str)
```

follow a file or a folder to where it was moved: the documents open from it, and the
breakpoints set in it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `from` | where it was |
| `to` | where it is |

### doc_at

```mach
pub fun doc_at(a: *App, path: str) *Doc
```

the open document with a path, or nil

### tend

```mach
pub fun tend(a: *App)
```

look after the tabs that are previews, and the documents that have no tab, which an agent left so

a preview that was changed is kept.

the user sees what is unsaved, and a project keeps it, by its tab, so one with changes not
on disk is lent one until they are saved. the others are kept for their undo, the newest
BARE of them and those an agent is in, and one whose file is gone is let go of, as there is
nothing left it is a copy of.

| Parameter | |
| :--- | :--- |
| `a` | the app |

### hold

```mach
pub fun hold(a: *App, path: str, stay: mide.ui.views.Stay) *Doc
```

have a file open in a tab, reading it when it is not, without showing it

a path that names no file opens empty, and the file is made when it is saved.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file's absolute path |
| `stay` | what becomes of its tab. asked to be KEPT, one it has already is |
| **returns** | its document, or nil when it is there and cannot be read |

### seen

```mach
pub fun seen(a: *App, d: *Doc) usize
```

a pane that shows a document now, the one documents open in before any other

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document |
| **returns** | the pane, NONE when none shows it |

### show

```mach
pub fun show(a: *App, d: *Doc, stay: mide.ui.views.Stay) usize
```

have a document be the tab shown where documents open, the keyboard left where it is

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document |
| `stay` | what becomes of the tab made for it, when there is none |
| **returns** | the pane it is shown in |

### viewer

```mach
pub fun viewer(a: *App, path: str, with: str, grab: bool) *mide.core.panels.Panel
```

the view a file opens in when it is not a text document: the one it is open in already,
else one made of the opener named, else of the one chosen for it

a person's [files] open_with is asked first, its longest pattern that fits the file's name
naming an opener or text. then of the openers that take a file, one whose pattern fits its
name comes before one that takes binary files, a longer pattern before a shorter, and of
two alike the one added first. an opener open_with names that is not here is passed over,
which is said the first time. a view whose open function fails, or gives back without
setting the view up, is closed and the file opens as a document, which is said.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file's whole path |
| `with` | an opener's full name or openers.TEXT, or nil or empty for the one chosen |
| `grab` | a person asked for it, so the view may take the keyboard |
| **returns** | the view, or nil when the file opens as a text document |

### reviewer

```mach
pub fun reviewer(a: *App, path: str, opener: str) *mide.core.panels.Panel
```

the view a file a project kept opens in again

a file kept as an opener's view opens in that opener, and in what is chosen for it when it
is not here. one kept as a document stays one unless open_with names an opener for it.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file's whole path |
| `opener` | the opener's full name it was kept with, or nil for a document |
| **returns** | the view, or nil when the file opens as a text document |

### open_file

```mach
pub fun open_file(a: *App, path: str, stay: mide.ui.views.Stay)
```

open a file a person asked for, as viewer chooses

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `stay` | what becomes of its tab |

### open_with

```mach
pub fun open_with(a: *App, path: str, with: str, stay: mide.ui.views.Stay)
```

open a file a person asked for in the view of an opener, or as viewer chooses

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `with` | an opener's full name or openers.TEXT, or nil for the one chosen |
| `stay` | what becomes of its tab |

### open

```mach
pub fun open(a: *App, path: str, stay: mide.ui.views.Stay) *Doc
```

open a file where documents open, in a view of its own when that pane does not show it

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file, which need not exist yet |
| `stay` | what becomes of its tab |
| **returns** | the document, acting through that view, or nil when it cannot be read |

### visit

```mach
pub fun visit(a: *App, path: str, stay: mide.ui.views.Stay) *Doc
```

go to a file something points into, by a view it already has when there is one

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the file |
| `stay` | what becomes of its tab |
| **returns** | the document, acting through that view, or nil when it cannot be read |

### page

```mach
pub fun page(a: *App, name: str, title: str, like: str, lang: str, text: *u8, n: usize, grab: bool) *Doc
```

show a text that is no file's in a tab of its own, in place of what the page of its name showed

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `name` | which page it is |
| `title` | what the tab says |
| `like` | a file's name its language is found by, or nil |
| `text` | the text |
| `n` | its length in bytes |
| `grab` | give it the keyboard. without, it does not take the place of what is being worked on |
| **returns** | the document |

### draft

```mach
pub fun draft(a: *App, title: str, start: str) *Doc
```

a document with no file for a person to write lines in, as an extension asked for them,
taking the keyboard. saving it hands its text to what asked

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `title` | what its tab says |
| `start` | the text it starts with |
| **returns** | the document |

### jump

```mach
pub fun jump(a: *App, d: *Doc, p: Pos)
```

put the cursor at a place in the shown document, a third of the way down the view

### save

```mach
pub fun save(a: *App, d: *Doc) bool
```

write a document to its path

the file is written in place rather than swapped for a new one, so a path that is a
link stays a link and the file keeps its owner and mode.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `d` | the document, which has a path |
| **returns** | whether it was written |

### unsaved

```mach
pub fun unsaved(a: *App) usize
```

how many documents hold changes not on disk

