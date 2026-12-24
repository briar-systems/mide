[mide](../README.md) / [ui](README.md) / **adding**

# mide.ui.adding

adding folders to a window and taking them out of it

the first folder is what the window and its project are known by, so it stays. the others
come and go, and what goes by the folders is told of each change here and nowhere else.

Source: [`src/ui/adding.mach`](../../../src/ui/adding.mach)

| Functions | |
| :--- | :--- |
| [`join`](#join) | add a folder to the window, after those it has |
| [`declare`](#declare) | |

---

## Functions

### join

```mach
pub fun join(a: *App, path: str, why: *Bytes) bool
```

add a folder to the window, after those it has

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `path` | the folder, by its whole path |
| `why` | receives what is wrong with it |
| **returns** | whether it was added |

### declare

```mach
pub fun declare()
```

