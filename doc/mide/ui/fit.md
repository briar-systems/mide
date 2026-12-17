[mide](../README.md) / [ui](README.md) / **fit**

# mide.ui.fit

the width a view takes to show all it holds, and a rule put where a pane has that

a kind of view says how many columns its content takes, as the view in shell draws it, or
0 when it has no width of its own: a terminal's lines are as long as the pane it is given.
a new kind is a function here and its place in WIDE.

Source: [`src/ui/fit.mach`](../../../src/ui/fit.mach)

| Functions | |
| :--- | :--- |
| [`rule`](#rule) | put a rule where the pane beside it shows all it holds |

---

## Functions

### rule

```mach
pub fun rule(a: *App, s: usize)
```

put a rule where the pane beside it shows all it holds

the side that fits is the one held at a size, else the left, and the other when that one
has no width of its own. the cut moves as a drag would move it, so every limit of one holds.

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `s` | the split whose rule it is, of two side by side |

