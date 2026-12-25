[mide](../README.md) / [text](README.md) / **fuzzy**

# mide.text.fuzzy

how well typed text matches a label, for every list narrowed as it is typed in

Source: [`src/text/fuzzy.mach`](../../../src/text/fuzzy.mach)

| Functions | |
| :--- | :--- |
| [`score`](#score) | how well some typed text matches a label: its characters in order, scored higher when they run together and when they start a word, -1 when they are not all there |
| [`holds`](#holds) | whether a text holds what was typed as it was typed, whatever the case |

---

## Functions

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

### holds

```mach
pub fun holds(text: str, f: *u8, n: usize) bool
```

whether a text holds what was typed as it was typed, whatever the case

| Parameter | |
| :--- | :--- |
| `text` | the text |
| `f` | the typed text |
| `n` | its length |
| **returns** | whether it is somewhere in the text |

