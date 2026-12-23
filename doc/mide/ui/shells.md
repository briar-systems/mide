[mide](../README.md) / [ui](README.md) / **shells**

# mide.ui.shells

an agent's shell: the tab the commands an agent runs are watched in

it is a tape with whose it is and what it is called. an agent has one, and one more for
each name it gives, which is how the agents that share a client's connection are told
apart. what is run and where it is written is the caller's.

Source: [`src/ui/shells.mach`](../../../src/ui/shells.mach)

Uses types from [`mide.term.tape`](../term/tape.md).

| Type | | |
| :--- | :--- | :--- |
| [`Shell`](#shell) | `rec` | one shell |

| Functions | |
| :--- | :--- |
| [`make`](#make) | a new shell with nothing on it, which the tab that shows it owns |
| [`end`](#end) | end a shell and free it |
| [`label`](#label) | append what a shell's tab says |

---

## Types

### Shell

```mach
pub rec Shell {
    id:   u64;
    who:  usize;
    name: Bytes;
    nth:  usize;
    tape: *mide.term.tape.Tape;
}
```

one shell

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u64` | its number, never given twice in a run, which what writes to it holds |
| `who` | `usize` | the client whose commands it shows, or 0 for those no agent asked for |
| `name` | `Bytes` | what the agent called it, empty for one it did not name |
| `nth` | `usize` | which it is of those with no name, from 1, or 0 for one with a name |
| `tape` | `*mide.term.tape.Tape` | what the commands wrote |

## Functions

### make

```mach
pub fun make(id: u64, who: usize, name: str, nth: usize) *Shell
```

a new shell with nothing on it, which the tab that shows it owns

| Parameter | |
| :--- | :--- |
| `id` | its number |
| `who` | the client, or 0 |
| `name` | what it is called, which is copied, or nil |
| `nth` | which it is of those with no name |

### end

```mach
pub fun end(s: *Shell)
```

end a shell and free it

### label

```mach
pub fun label(s: *Shell, out: *Bytes)
```

append what a shell's tab says

