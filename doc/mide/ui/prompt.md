[mide](../README.md) / [ui](README.md) / **prompt**

# mide.ui.prompt

the prompt: a line of text over a list narrowed by what is typed

one popup serves every question the editor asks: which command, which file, which line,
what name. a host opens it with a kind of its own choosing, adds the items there are to
pick from, and reads the answer the frame it is accepted. the list is narrowed and
ordered by a fuzzy match of the text, and a prompt opened free takes the text itself when
nothing is picked.

Source: [`src/ui/prompt.mach`](../../../src/ui/prompt.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Item`](#item) | `rec` | one thing to pick |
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
| [`label`](#label) | the label of the item a tag names, borrowed until the next question, or nil |
| [`score`](#score) | how well some typed text matches a label: its characters in order, scored higher when they run together and when they start a word, -1 when they are not all there |
| [`view`](#view) | draw the prompt while it is open and report what came of it |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no item |
| `TEXT_CAP` | `usize` | `512` | bytes of text a prompt holds |

## Types

### Item

```mach
pub rec Item {
    label:  str;
    detail: str;
    tag:    usize;
}
```

one thing to pick

| Field | Type | |
| :--- | :--- | :--- |
| `label` | `str` | what is matched and shown, owned |
| `detail` | `str` | shown faint beside it, owned, or nil |
| `tag` | `usize` | the host's own number for it |

### Prompt

```mach
pub rec Prompt {
    open:  bool;
    kind:  usize;
    title: str;
    free:  bool;
    typed: str;
    data:  [TEXT_CAP]u8;
    text:  loom.widgets.field.Text;
    items: Vector[Item];
    hits:  Vector[Hit];
    row:   usize;
    stale: bool;
}
```

the prompt's state

| Field | Type | |
| :--- | :--- | :--- |
| `open` | `bool` | it is shown |
| `kind` | `usize` | the host's own number for the question asked |
| `title` | `str` | shown before the text, borrowed |
| `free` | `bool` | the text itself is an answer |
| `typed` | `str` | what taking the text as it stands does, shown on a row of its own under the matches so it can be chosen over them, or nil for no such row |
| `data` | `[TEXT_CAP]u8` | the text's bytes |
| `text` | `loom.widgets.field.Text` | the text |
| `items` | `Vector[Item]` | what there is to pick from |
| `hits` | `Vector[Hit]` | the items the text matches, best first |
| `row` | `usize` | the highlighted match |
| `stale` | `bool` | the matches need working out again |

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
| `title` | shown before the text, which must outlive the prompt's being open |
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

### label

```mach
pub fun label(p: *Prompt, tag: usize) str
```

the label of the item a tag names, borrowed until the next question, or nil

### score

```mach
pub fun score(label: str, f: *u8, n: usize) i32
```

how well some typed text matches a label: its characters in order, scored higher when
they run together and when they start a word, -1 when they are not all there

| Parameter | |
| :--- | :--- |
| `label` | the label |
| `f` | the typed text |
| `n` | its length |
| **returns** | the score, higher the better |

### view

```mach
pub fun view(u: *loom.core.ui.Ui, p: *Prompt) Answer
```

draw the prompt while it is open and report what came of it

| Parameter | |
| :--- | :--- |
| `u` | the ui to draw into |
| `p` | the prompt |
| **returns** | the answer this frame, the prompt closed on any but none |

