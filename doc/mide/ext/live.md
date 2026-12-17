[mide](../README.md) / [ext](README.md) / **live**

# mide.ext.live

the editor that runs, as the side of the mide.* modules that programs reach

Source: [`src/ext/live.mach`](../../../src/ext/live.mach)

Uses types from [`mide.ext.host`](host.md).

| Functions | |
| :--- | :--- |
| [`editor`](#editor) | the side of the mide.* modules an app is |

---

## Functions

### editor

```mach
pub fun editor(a: *App) *mide.ext.host.Editor
```

the side of the mide.* modules an app is

| Parameter | |
| :--- | :--- |
| `a` | the app |
| **returns** | what host.editor is set to |

