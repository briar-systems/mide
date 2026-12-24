[mide](../README.md) / [ui](README.md) / **projects**

# mide.ui.projects

the projects view, and the commands that open, rename and delete a project

the index of projects is a file every editor on the machine shares, so the list is read
again as time goes by while it is shown. opening one has this window go to it: the editor
quits as ever and starts again on the project's folder, so nothing of the one it leaves is
carried along.

Source: [`src/ui/projects.mach`](../../../src/ui/projects.mach)

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the view's commands, each on the project the list is on, and those for anywhere |
| [`view`](#view) | the projects view |
| [`text`](#text) | the list as text, a line for each project: its name, its folder, and whether it is open here or its folder is gone |

---

## Functions

### declare

```mach
pub fun declare()
```

add the view's commands, each on the project the list is on, and those for anywhere

### view

```mach
pub fun view(a: *App, leaf: usize, r: loom.core.geom.Rect)
```

the projects view

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane it is in |
| `r` | where it is drawn |

### text

```mach
pub fun text(a: *App, out: *Bytes)
```

the list as text, a line for each project: its name, its folder, and whether it is open
here or its folder is gone

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `out` | receives it |

