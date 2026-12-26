[mide](../README.md) / [ui](README.md) / **shellview**

# mide.ui.shellview

the Agent Shell view: what the commands agents ran wrote, one shell at a time

a row of names over it says which there are, once there is a choice or a name to tell. the
first of them, Latest, is a way to have it show whichever a command last started in, and
says by its mark whether it does.

Source: [`src/ui/shellview.mach`](../../../src/ui/shellview.mach)

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the view's commands |
| [`view`](#view) | draw the view |

---

## Functions

### declare

```mach
pub fun declare()
```

add the view's commands

### view

```mach
pub fun view(a: *App, leaf: usize, r: loom.core.geom.Rect) bool
```

draw the view

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane it is in |
| `r` | where |
| **returns** | whether there was a shell to show |

