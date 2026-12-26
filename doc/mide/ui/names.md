[mide](../README.md) / [ui](README.md) / **names**

# mide.ui.names

names: a row of names over a view that shows one of several things, a press picking one

it goes on to more lines where one has no room for them all, up to a third of the view.
past that the lines are those around the name that is on, and the last says how many names
are out of sight, a press there going to the next of them. a row may lead with a name that is
not one of the things, which is then always in sight, with the others beside it.

Source: [`src/ui/names.mach`](../../../src/ui/names.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Name`](#name) | `rec` | a name in the row |
| [`Did`](#did) | `rec` | what was done to a row |

| Functions | |
| :--- | :--- |
| [`latest`](#latest) | the name that leads a row where the view goes to the latest of its things by itself |
| [`draw`](#draw) | draw a row of names along the top of a view |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no name |

## Types

### Name

```mach
pub rec Name {
    text: str;
    mark: str;
    tail: str;
    on:   bool;
    dim:  bool;
}
```

a name in the row

| Field | Type | |
| :--- | :--- | :--- |
| `text` | `str` | what it says, borrowed until it is drawn |
| `mark` | `str` | a mark before it, of one cell, or nil |
| `tail` | `str` | a mark after it, of one cell, or nil |
| `on` | `bool` | what it names is what the view shows |
| `dim` | `bool` | what it names is over |

### Did

```mach
pub rec Did {
    pick: usize;
    shut: usize;
}
```

what was done to a row

| Field | Type | |
| :--- | :--- | :--- |
| `pick` | `usize` | the name pressed, or NONE |
| `shut` | `usize` | the name pressed with the middle button, as closes a tab, or NONE |

## Functions

### latest

```mach
pub fun latest(on: bool) Name
```

the name that leads a row where the view goes to the latest of its things by itself

| Parameter | |
| :--- | :--- |
| `on` | it does, none having been picked |

### draw

```mach
pub fun draw(a: *App, r: *loom.core.geom.Rect, names: *Vector[Name], leads: bool, held: bool) Did
```

draw a row of names along the top of a view

| Parameter | |
| :--- | :--- |
| `a` | the app |
| `r` | the view, which has what the row leaves of it after |
| `names` | the names |
| `leads` | the first of them is always in sight |
| `held` | the view has the keyboard |
| **returns** | what the user did to them |

