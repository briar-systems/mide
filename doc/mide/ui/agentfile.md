[mide](../README.md) / [ui](README.md) / **agentfile**

# mide.ui.agentfile

the Agent File view: the document an agent is in, seen where its cursor is

it is one view whatever the number of agents and of files they go through, and it shows a
document through the agent's own place in it. so it gives a file no tab, and never moves a
view of the user's. having it open is what following an agent is.

with several agents a row of their names picks whose file it shows. until one is picked it
is the one that acted last, but one still at work is not left for another before it rests.

Source: [`src/ui/agentfile.mach`](../../../src/ui/agentfile.mach)

| Functions | |
| :--- | :--- |
| [`declare`](#declare) | add the view's commands |
| [`shown`](#shown) | the agent whose file the view shows, or nil |
| [`nap`](#nap) | how long until the view may go to another agent with nothing else happening, in milliseconds, or -1 when it will not |
| [`catch_up`](#catch_up) | go to the files agents read before anyone followed them, each in its turn |
| [`steady`](#steady) | before the view is drawn: have it stay where it is while the user reads what they scrolled to |
| [`turned`](#turned) | the user scrolled the view: it is where they look, and with several agents it stays with this one |
| [`typed`](#typed) | the view has the keyboard: say why typing in it does nothing |
| [`label`](#label) | append what the view's tab says |
| [`row`](#row) | the row of the agents that are in a document, where there are several |
| [`open_tab`](#open_tab) | open the file shown in a tab of the user's, at the same place, with the keyboard in it |

---

## Functions

### declare

```mach
pub fun declare()
```

add the view's commands

### shown

```mach
pub fun shown(a: *App) *Guest
```

the agent whose file the view shows, or nil

### nap

```mach
pub fun nap(a: *App) i64
```

how long until the view may go to another agent with nothing else happening, in
milliseconds, or -1 when it will not

### catch_up

```mach
pub fun catch_up(a: *App)
```

go to the files agents read before anyone followed them, each in its turn

### steady

```mach
pub fun steady(a: *App, g: *Guest)
```

before the view is drawn: have it stay where it is while the user reads what they scrolled to

### turned

```mach
pub fun turned(a: *App, g: *Guest)
```

the user scrolled the view: it is where they look, and with several agents it stays with this one

### typed

```mach
pub fun typed(a: *App)
```

the view has the keyboard: say why typing in it does nothing

### label

```mach
pub fun label(a: *App, out: *Bytes)
```

append what the view's tab says

### row

```mach
pub fun row(a: *App, leaf: usize, r: *loom.core.geom.Rect, on: *Guest)
```

the row of the agents that are in a document, where there are several

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `leaf` | the pane the view is in |
| `r` | the view, which has what the row leaves of it after |
| `on` | the one whose file is shown |

### open_tab

```mach
pub fun open_tab(a: *App, arg: i64)
```

open the file shown in a tab of the user's, at the same place, with the keyboard in it

