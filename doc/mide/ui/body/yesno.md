[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **yesno**

# mide.ui.body.yesno

a popup's body that asks a yes or no question

the question is set on as many rows as it takes, broken at its blanks, so all of it is
read before it is answered. y or n answer at once, the arrows and tab move between the two
buttons, and the popup's enter answers with the one lit. no is lit when it opens, so a
stray enter never confirms.

Source: [`src/ui/body/yesno.mach`](../../../../src/ui/body/yesno.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`YesNo`](#yesno) | `rec` | a question being answered |
| [`Got`](#got) | `tag` | what the body got this frame |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start on a question, no lit |
| [`width`](#width) | the columns the body asks for |
| [`height`](#height) | the rows the body takes in a width: the question, a blank and the buttons |
| [`keys`](#keys) | name the keys the body takes |
| [`body`](#body) | draw the question and its buttons and take their keys |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIDE` | `i32` | `72` | columns a row of the question has at most |

## Types

### YesNo

```mach
pub rec YesNo {
    yes: bool;
}
```

a question being answered

| Field | Type | |
| :--- | :--- | :--- |
| `yes` | `bool` | the yes button is lit |

### Got

```mach
pub tag Got: u8 {
    undecided;
    yes;
    no;
}
```

what the body got this frame

| Case | Payload | |
| :--- | :--- | :--- |
| `undecided` |  | no answer yet |
| `yes` |  | y, or the yes button pressed |
| `no` |  | n, or the no button pressed |

## Functions

### begin

```mach
pub fun begin(y: *YesNo)
```

start on a question, no lit

### width

```mach
pub fun width(text: str, most: i32) i32
```

the columns the body asks for

| Parameter | |
| :--- | :--- |
| `text` | the question |
| `most` | the columns there are |

### height

```mach
pub fun height(text: str, w: i32) i32
```

the rows the body takes in a width: the question, a blank and the buttons

### keys

```mach
pub fun keys(out: *mide.ui.popup.Keys)
```

name the keys the body takes

### body

```mach
pub fun body(u: *loom.core.ui.Ui, pop: *mide.ui.popup.Popup, y: *YesNo, text: str) Got
```

draw the question and its buttons and take their keys

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `pop` | the popup it is the body of |
| `y` | the answer under way |
| `text` | the question |
| **returns** | the answer given this frame by a key or a button, the popup's enter left to the caller |

