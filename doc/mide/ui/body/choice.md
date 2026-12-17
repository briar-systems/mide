[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **choice**

# mide.ui.body.choice

a popup's body that picks one of a list of choices, each with a line about it

the value it has now is marked, the arrows move over the list, a press picks one, and
letters typed jump to the first choice they begin. the popup's enter takes the one the
list is on.

Source: [`src/ui/body/choice.mach`](../../../../src/ui/body/choice.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Pick`](#pick) | `rec` | a pick under way |

| Functions | |
| :--- | :--- |
| [`ahead`](#ahead) | the first choice typed letters begin |
| [`begin`](#begin) | start a pick on the value a setting has |
| [`height`](#height) | the rows the body takes |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the list of choices and take its keys |

---

## Types

### Pick

```mach
pub rec Pick {
    row:   usize;
    typed: [TYPED]u8;
    n:     usize;
    shown: bool;
}
```

a pick under way

| Field | Type | |
| :--- | :--- | :--- |
| `row` | `usize` | the choice the list is on |
| `typed` | `[TYPED]u8` | the letters typed to jump |
| `n` | `usize` | how many |
| `shown` | `bool` | the list was drawn, and scrolled to the value it has |

## Functions

### ahead

```mach
pub fun ahead(choices: *Choice, count: usize, typed: *u8, n: usize) usize
```

the first choice typed letters begin

| Parameter | |
| :--- | :--- |
| `choices` | the choices |
| `count` | how many |
| `typed` | the letters |
| `n` | how many |
| **returns** | its place, or count when none begins with them |

### begin

```mach
pub fun begin(p: *Pick, now: usize)
```

start a pick on the value a setting has

| Parameter | |
| :--- | :--- |
| `p` | the pick |
| `now` | the place of the value among the choices, or past them when it is none of them |

### height

```mach
pub fun height(count: usize) i32
```

the rows the body takes

### keys

```mach
pub fun keys(out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, pop: *mide.ui.popup.Popup, p: *Pick, choices: *Choice, count: usize, now: usize)
```

draw the list of choices and take its keys

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `pop` | the popup it is the body of, confirmed when a choice is pressed or entered |
| `p` | the pick |
| `choices` | the choices |
| `count` | how many |
| `now` | the place of the value it has now |

