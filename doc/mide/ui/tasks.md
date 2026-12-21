[mide](../README.md) / [ui](README.md) / **tasks**

# mide.ui.tasks

the tasks view: every task there is for the folder beside the keys of the one picked, each
changed in a popup made for its kind

the list is runner.list, the tasks after every settings file is read over what extensions
offer and the language's own, so the view only ever shows what is. a change is one key of
one [[task]] set in the file the task is from, and the settings are read again, so a hand
edit and a change made here are the same thing. a task offered or the language's own is
kept in the project's own settings first, and changed there.

tab goes between the list and the keys. the actions are commands of the view's own, run
by a key or by the button that names the key.

Source: [`src/ui/tasks.mach`](../../../src/ui/tasks.mach)

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the view's commands, each on the task the list is on |
| [`value`](#value) | append what a key of a task is set to, as a file writes it |
| [`over`](#over) | draw the popup open over the view, once every pane is drawn so it lies over all of them |
| [`bar`](#bar) | draw the keys of the open popup on the key bar |
| [`view`](#view) | the tasks view |
| [`text`](#text) | the list as text, a line for each task: its name, its group, what it starts and where it is from |

---

## Functions

### declare

```mach
pub fun declare()
```

add the view's commands, each on the task the list is on

### value

```mach
pub fun value(t: *Task, k: usize, out: *Bytes) bool
```

append what a key of a task is set to, as a file writes it

| Parameter | |
| :--- | :--- |
| `t` | the task |
| `k` | the key, of KEYS |
| `out` | receives it |
| **returns** | whether the task sets it |

### over

```mach
pub fun over(a: *App)
```

draw the popup open over the view, once every pane is drawn so it lies over all of them.
it goes when the view was not drawn this frame

| Parameter | |
| :--- | :--- |
| `a` | the app |

### bar

```mach
pub fun bar(a: *App, r: loom.core.geom.Rect)
```

draw the keys of the open popup on the key bar

| Parameter | |
| :--- | :--- |
| `a` | the app, a popup open over the view |
| `r` | the key bar |

### view

```mach
pub fun view(a: *App, leaf: usize, r: loom.core.geom.Rect)
```

the tasks view

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane it is in |
| `r` | where it is drawn |

### text

```mach
pub fun text(a: *App, out: *Bytes)
```

the list as text, a line for each task: its name, its group, what it starts and where it
is from

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `out` | receives it |

