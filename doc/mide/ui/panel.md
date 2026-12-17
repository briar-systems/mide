[mide](../README.md) / [ui](README.md) / **panel**

# mide.ui.panel

the view of a panel an extension fills: its rows, lined up in its columns, and the detail
of the row the cursor is on beside them

the rows are drawn from what the panel keeps. a panel filled on demand asks for the rows
on screen and a page either side as it is drawn, and draws a row not filled yet as
nothing until it comes. the cursor moves by rows, or in a panel whose cursor is "part"
among the parts of its rows that are stops. tab moves the keyboard between the rows and
the detail, which is beside them or under them as aside parts a view.

Source: [`src/ui/panel.mach`](../../../src/ui/panel.mach)

Uses types from [`mide.core.panels`](../core/panels.md).

| Functions | |
| :--- | :--- |
| [`toned`](#toned) | the style a tone gives a run of text drawn over a style |
| [`styled`](#styled) | a style with a part's styles set on it |
| [`view`](#view) | a panel an extension fills: its rows, enter or a double press choosing one, and the detail beside them |

---

## Functions

### toned

```mach
pub fun toned(a: *App, tone: mide.core.panels.Tone, st: loom.core.cell.Style) loom.core.cell.Style
```

the style a tone gives a run of text drawn over a style

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `tone` | the tone |
| `st` | the style it is drawn over |
| **returns** | the style |

### styled

```mach
pub fun styled(st: loom.core.cell.Style, style: mide.core.panels.Style) loom.core.cell.Style
```

a style with a part's styles set on it

| Parameter | |
| :--- | :--- |
| `st` | the style |
| `style` | the part's styles |
| **returns** | the style with them |

### view

```mach
pub fun view(a: *App, leaf: usize, r: loom.core.geom.Rect)
```

a panel an extension fills: its rows, enter or a double press choosing one, and the
detail beside them

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane it is in |
| `r` | where it is drawn |

