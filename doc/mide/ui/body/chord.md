[mide](../../README.md) / [ui](../README.md) / [body](README.md) / **chord**

# mide.ui.body.chord

a popup's body that takes a key chord for a command, pressed rather than typed

every key but escape is the chord. one that types is refused, as a command on it would
take the letter from every document. a chord another command has is not taken at once:
the commands it runs are named, and enter takes it from them.

Source: [`src/ui/body/chord.mach`](../../../../src/ui/body/chord.mach)

Uses types from [`mide.ui.popup`](../popup.md).

| Type | | |
| :--- | :--- | :--- |
| [`Chord`](#chord) | `rec` | a chord being pressed |
| [`Got`](#got) | `tag` | what a frame of the body came to |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start on a command |
| [`keys`](#keys) | name the keys the body takes |
| [`shown`](#shown) | append a chord as it is shown, as "Ctrl+Shift+P" |
| [`clash`](#clash) | append what a chord runs now, naming every command it would be taken from |
| [`takes`](#takes) | whether a pressed key can be a chord for a command, saying why when it cannot |
| [`hold`](#hold) | hold a chord another command has, for enter to take it |
| [`body`](#body) | take the key pressed, or the enter that takes a held chord |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `HEIGHT` | `i32` | `3` | the rows the body takes |

## Types

### Chord

```mach
pub rec Chord {
    key:  loom.core.io.Key;
    held: bool;
    said: Bytes;
}
```

a chord being pressed

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `loom.core.io.Key` | the chord pressed that another command has |
| `held` | `bool` | such a chord waits for enter to take it |
| `said` | `Bytes` | what that chord runs now, or why the last key was refused |

### Got

```mach
pub tag Got: u8 {
    none;
    cleared;
    chord: loom.core.io.Key;
}
```

what a frame of the body came to

| Case | Payload | |
| :--- | :--- | :--- |
| `none` |  | nothing yet |
| `cleared` |  | backspace alone, for the command to have no key |
| `chord` | `loom.core.io.Key` | a chord to bind: one no other command has, or one enter took from them |

## Functions

### begin

```mach
pub fun begin(c: *Chord)
```

start on a command

### keys

```mach
pub fun keys(c: *Chord, out: *mide.ui.popup.Keys)
```

name the keys the body takes

### shown

```mach
pub fun shown(k: loom.core.io.Key, out: *Bytes)
```

append a chord as it is shown, as "Ctrl+Shift+P"

### clash

```mach
pub fun clash(k: loom.core.io.Key, titles: *str, n: usize, out: *Bytes)
```

append what a chord runs now, naming every command it would be taken from

| Parameter | |
| :--- | :--- |
| `k` | the chord |
| `titles` | the commands' titles |
| `n` | how many |
| `out` | receives the text |

### takes

```mach
pub fun takes(k: loom.core.io.Key, why: *Bytes) bool
```

whether a pressed key can be a chord for a command, saying why when it cannot

| Parameter | |
| :--- | :--- |
| `k` | the key, as keymap.normal spells it |
| `why` | receives why not |
| **returns** | whether it can |

### hold

```mach
pub fun hold(c: *Chord, k: loom.core.io.Key, said: *Bytes)
```

hold a chord another command has, for enter to take it

| Parameter | |
| :--- | :--- |
| `c` | the body |
| `k` | the chord |
| `said` | what it runs now, as clash says it |

### body

```mach
pub fun body(u: *loom.core.ui.Ui, p: *mide.ui.popup.Popup, c: *Chord) Got
```

take the key pressed, or the enter that takes a held chord

| Parameter | |
| :--- | :--- |
| `u` | the ui |
| `p` | the popup it is the body of |
| `c` | the body |
| **returns** | what came of it |

