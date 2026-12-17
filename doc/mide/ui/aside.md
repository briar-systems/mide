[mide](../README.md) / [ui](README.md) / **aside**

# mide.ui.aside

aside: a view's body parted into its list and the detail of what the list is on

the detail is beside the list where the view is at least WIDE columns, and under it where
it is narrower.

Source: [`src/ui/aside.mach`](../../../src/ui/aside.mach)

| Functions | |
| :--- | :--- |
| [`wide`](#wide) | whether a view is wide enough to show the detail beside the list |
| [`split`](#split) | part a view's body into the list and the detail: side by side when it is wide, else the list over the detail |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIDE` | `i32` | `100` | the columns a view needs to show the detail beside the list |

## Functions

### wide

```mach
pub fun wide(w: i32) bool
```

whether a view is wide enough to show the detail beside the list

### split

```mach
pub fun split(r: loom.core.geom.Rect, list: *loom.core.geom.Rect, detail: *loom.core.geom.Rect)
```

part a view's body into the list and the detail: side by side when it is wide, else the
list over the detail

| Parameter | |
| :--- | :--- |
| `r` | the body |
| `list` | receives the list's part |
| `detail` | receives the detail's part |

