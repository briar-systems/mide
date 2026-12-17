[mide](../README.md) / [core](README.md) / **keymap**

# mide.core.keymap

key chords: reading "ctrl+shift+p", showing one, and the table from chord to command

a chord is modifiers and one key, written with + between them. a binding maps a chord to
a command's index. the table is a list read from its end, and whoever owns the commands
says which binding of a chord holds where the keyboard is, so one chord may start a
command in one place and another elsewhere. a chord bound to nothing ends the reading.

Source: [`src/core/keymap.mach`](../../../src/core/keymap.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Bind`](#bind) | `rec` | a chord bound to a command |
| [`Map`](#map) | `def` |  |

| Functions | |
| :--- | :--- |
| [`normal`](#normal) | the one spelling of a key: a capital letter is its lowercase with shift named apart, since a terminal may send either, and ctrl with a slash is the byte most terminals send for it, which reads as ctrl with an underscore |
| [`plain`](#plain) | whether every terminal can send a chord, and not only one that reports keys in full |
| [`parse`](#parse) | read a chord |
| [`held`](#held) | append a chord's modifiers as parse reads them, each with its plus |
| [`show`](#show) | append a chord as parse reads it |
| [`pretty`](#pretty) | begin each word of the chords appended from an offset on with a capital, as they are shown |
| [`bind`](#bind-1) | bind a chord to a command, read before every binding the chord had |
| [`same`](#same) | whether two keys are one chord |
| [`before`](#before) | the binding of a chord read next, going back from an index |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `usize` | `0 - 1` | no command |

## Types

### Bind

```mach
pub rec Bind {
    key:     loom.core.io.Key;
    command: usize;
}
```

a chord bound to a command

| Field | Type | |
| :--- | :--- | :--- |
| `key` | `loom.core.io.Key` | the chord |
| `command` | `usize` | the command's index, NONE for a chord bound to nothing |

### Map

```mach
pub def Map: Vector[Bind]
```

## Functions

### normal

```mach
pub fun normal(k: loom.core.io.Key) loom.core.io.Key
```

the one spelling of a key: a capital letter is its lowercase with shift named apart, since a
terminal may send either, and ctrl with a slash is the byte most terminals send for it,
which reads as ctrl with an underscore

| Parameter | |
| :--- | :--- |
| `k` | the key as decoded or parsed |
| **returns** | the key as the table holds it |

### plain

```mach
pub fun plain(k: loom.core.io.Key) bool
```

whether every terminal can send a chord, and not only one that reports keys in full

a terminal of the old kind sends ctrl with a letter as one byte, whatever shift is doing,
so ctrl+shift+p arrives as ctrl+p. it has no byte at all for ctrl with most other
characters, and enter, tab, backspace and escape take few modifiers. arrows, the keys
around them and the function keys carry any modifiers.

| Parameter | |
| :--- | :--- |
| `k` | the chord, as normal spells it |
| **returns** | whether it arrives as itself everywhere |

### parse

```mach
pub fun parse(s: str, out: *loom.core.io.Key) bool
```

read a chord

| Parameter | |
| :--- | :--- |
| `s` | the chord, as "ctrl+shift+p", "alt+up" or "f5" |
| `out` | receives the key |
| **returns** | whether it is one |

### held

```mach
pub fun held(mods: u8, out: *Bytes)
```

append a chord's modifiers as parse reads them, each with its plus

### show

```mach
pub fun show(k: loom.core.io.Key, out: *Bytes)
```

append a chord as parse reads it

### pretty

```mach
pub fun pretty(out: *Bytes, from: usize)
```

begin each word of the chords appended from an offset on with a capital, as they are shown

### bind

```mach
pub fun bind(m: *Map, key: loom.core.io.Key, command: usize)
```

bind a chord to a command, read before every binding the chord had

### same

```mach
pub fun same(a: loom.core.io.Key, b: loom.core.io.Key) bool
```

whether two keys are one chord

### before

```mach
pub fun before(m: *Map, key: loom.core.io.Key, from: usize) usize
```

the binding of a chord read next, going back from an index

| Parameter | |
| :--- | :--- |
| `m` | the table |
| `key` | the chord, as normal spells it |
| `from` | one past where to read from, the table's length to begin |
| **returns** | the binding's index, or NONE when the chord has no more |

