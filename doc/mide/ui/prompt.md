[mide](../README.md) / [ui](README.md) / **prompt**

# mide.ui.prompt

the prompt: a line of text over a list narrowed by what is typed, in a popup

one popup serves every question the editor asks: which command, which file, which line,
what name. a host opens it with a kind of its own choosing, adds the items there are to
pick from, and reads the answer the frame it is accepted. the list is the matches body,
and a prompt opened free takes the text itself when nothing is picked.

Source: [`src/ui/prompt.mach`](../../../src/ui/prompt.mach)

Uses types from [`mide.ui.body.matches`](body/matches.md), [`mide.ui.popup`](popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Prompt`](#prompt) | `rec` | the prompt's state |
| [`Answer`](#answer) | `tag` | what a frame of the prompt came to |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up a closed prompt |
| [`free`](#free) | release what the prompt holds |
| [`ask`](#ask) | open the prompt on a new question, with no items yet |
| [`edit`](#edit) | have the text the prompt opened on edited, where it would be replaced by the first key |
| [`offer`](#offer) | offer the text as it stands on a row under the matches |
| [`add`](#add) | add an item to pick from |
| [`light`](#light) | highlight the item a tag names, once it is added |
| [`label`](#label) | the label of the item a tag names, borrowed until the next question, or nil |
| [`typed`](#typed) | the text typed |
| [`beside`](#beside) | the columns there are beside an item's label for its detail, which is cut short when wider |
| [`forget`](#forget) | forget the text typed |
| [`view`](#view) | draw the prompt while it is open and report what came of it |

---

## Types

### Prompt

```mach
pub rec Prompt {
    open:  bool;
    kind:  usize;
    title: str;
    free:  bool;
    list:  mide.ui.body.matches.Matches;
    keys:  mide.ui.popup.Keys;
}
```

the prompt's state

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | it is shown |
| `kind` | `usize` | the host's own number for the question asked |
| `title` | `str` | the popup's title, borrowed |
| `free` | `bool` | the text itself is an answer |
| `list` | `mide.ui.body.matches.Matches` | the text and what there is to pick from |
| `keys` | `mide.ui.popup.Keys` | every key the popup takes, for the editor's key bar |

### Answer

```mach
pub tag Answer: u8 {
    none;
    closed;
    picked: usize;
    entered;
}
```

what a frame of the prompt came to

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | still open, or not open at all |
| `closed` |  | dismissed with nothing chosen |
| `picked` | `usize` | an item was chosen, its tag given |
| `entered` |  | the text itself was accepted, by a free prompt |

## Functions

### init

```mach
pub fun init(p: *Prompt)
```

set up a closed prompt

### free

```mach
pub fun free(p: *Prompt)
```

release what the prompt holds

### ask

```mach
pub fun ask(p: *Prompt, kind: usize, title: str, start: str, free: bool)
```

open the prompt on a new question, with no items yet

| Parameter | |
| :--- | :--- |
| `p` | the prompt |
| `kind` | the host's number for the question |
| `title` | the popup's title, which must outlive the prompt's being open |
| `start` | the text it starts with, or nil |
| `free` | accept the text itself when no item is picked |

### edit

```mach
pub fun edit(p: *Prompt)
```

have the text the prompt opened on edited, where it would be replaced by the first key

### offer

```mach
pub fun offer(p: *Prompt, does: str)
```

offer the text as it stands on a row under the matches

| Parameter | |
| :--- | :--- |
| `p` | the prompt, which must be free |
| `does` | what taking it does, which must outlive the prompt's being open |

### add

```mach
pub fun add(p: *Prompt, label: str, detail: str, tag: usize)
```

add an item to pick from

| Parameter | |
| :--- | :--- |
| `p` | the prompt |
| `label` | what is matched and shown, copied |
| `detail` | shown beside it, copied, or nil |
| `tag` | the host's number for it |

### light

```mach
pub fun light(p: *Prompt, tag: usize)
```

highlight the item a tag names, once it is added

### label

```mach
pub fun label(p: *Prompt, tag: usize) str
```

the label of the item a tag names, borrowed until the next question, or nil

### typed

```mach
pub fun typed(p: *Prompt) str
```

the text typed

### beside

```mach
pub fun beside(u: *loom.core.ui.Ui, label: str) i32
```

the columns there are beside an item's label for its detail, which is cut short when wider

### forget

```mach
pub fun forget(p: *Prompt)
```

forget the text typed

### view

```mach
pub fun view(u: *loom.core.ui.Ui, p: *Prompt, look: loom.core.cell.Style) Answer
```

draw the prompt while it is open and report what came of it

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `p` | the prompt |
| `look` | how a key's name is drawn on the key bar |
| **returns** | the answer this frame, the prompt closed on any but none |

