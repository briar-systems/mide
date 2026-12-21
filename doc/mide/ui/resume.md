[mide](../README.md) / [ui](README.md) / **resume**

# mide.ui.resume

a project's editor: kept as it changes, and opened where it was left off

a folder that is a project has its state written to its file in the state folder as the
editor goes: DEBOUNCE after the last change, and as it quits, so a crash loses only the
last moment. a change is a frame with input in it, or an edit or a tab made without any,
as an agent's are. what is written is all of it each time, and only when it differs from
what was written last, so two editors on one project leave it as the last to close had it.

what is kept is kept's to say. here it is read from the editor and given back to it: the
documents with their cursors and unsaved text, the files extensions' openers showed in
those openers, terminals as new shells in the project's folder,
canvases with what was drawn and their programs run again, and the views' searches.

Source: [`src/ui/resume.mach`](../../../src/ui/resume.mach)

| Functions | |
| :--- | :--- |
| [`panel_state`](#panel_state) | what an extension's view kept, appended, false when the project's state has not said yet |
| [`keep_panel`](#keep_panel) | keep a text for an extension's view, written with the project's state at the next write |
| [`write`](#write) | write the state of the project the editor keeps, when it is not what was written last |
| [`tick`](#tick) | after a frame: note a change, and write the state once none has come for a while |
| [`due`](#due) | how long the loop may sleep before a write is due, in milliseconds, or -1 for none due |
| [`leave`](#leave) | as the editor quits: write what it is |
| [`open`](#open) | open a folder as the project it is, if it is one |
| [`declare`](#declare) | add the project commands to the table, which the table cannot name itself: they reach the views, which reach the table |

---

## Functions

### panel_state

```mach
pub fun panel_state(name: str, out: *Bytes) bool
```

what an extension's view kept, appended, false when the project's state has not said yet

| Parameter | |
| :--- | :--- |
| `name` | the view's full name |
| `out` | receives what it kept |

### keep_panel

```mach
pub fun keep_panel(name: str, state: View)
```

keep a text for an extension's view, written with the project's state at the next write

| Parameter | |
| :--- | :--- |
| `name` | the view's full name |
| `state` | what it keeps |

### write

```mach
pub fun write(a: *App) bool
```

write the state of the project the editor keeps, when it is not what was written last

| Parameter | |
| :--- | :--- |
| `a` | the app |
| **returns** | whether the file holds the state now |

### tick

```mach
pub fun tick(a: *App, in: *loom.core.io.Input)
```

after a frame: note a change, and write the state once none has come for a while

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `in` | the frame's input |

### due

```mach
pub fun due() i64
```

how long the loop may sleep before a write is due, in milliseconds, or -1 for none due

### leave

```mach
pub fun leave(a: *App)
```

as the editor quits: write what it is

### open

```mach
pub fun open(a: *App, fresh: bool) bool
```

open a folder as the project it is, if it is one

a project is resumed unless fresh: then it opens as a plain folder does, and its state is
left as it was, for the next time.

| Parameter | |
| :--- | :--- |
| `a` | the app, its panes empty |
| `fresh` | open it without its state, and keep none |
| **returns** | whether its panes came from its state |

### declare

```mach
pub fun declare()
```

add the project commands to the table, which the table cannot name itself: they reach the
views, which reach the table

