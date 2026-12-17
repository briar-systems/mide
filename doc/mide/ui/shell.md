[mide](../README.md) / [ui](README.md) / **shell**

# mide.ui.shell

the shell: one frame of the whole interface

a frame runs the keys as commands, then draws what the app holds: every pane with its
tabs and the view its shown tab names, the rules between them, the status bar at the
foot, and whichever popup is open over them. what each widget reports goes back into the
app, and nothing about the interface is kept here between frames.

a view is one function taking the app, its pane and a rect, listed in DRAW in the order
of the app's kinds. a view that takes the keyboard says so with app.holding, which is how a
press in a pane makes it the focused one.

Source: [`src/ui/shell.mach`](../../../src/ui/shell.mach)

| Functions | |
| :--- | :--- |
| [`frame`](#frame) | run one frame |

---

## Functions

### frame

```mach
pub fun frame(a: *App)
```

run one frame

| Parameter | |
| :--- | :--- |
| `a` | the app |

