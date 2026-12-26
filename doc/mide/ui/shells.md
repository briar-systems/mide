[mide](../README.md) / [ui](README.md) / **shells**

# mide.ui.shells

agents' shells: what the commands agents run are watched in

a shell is a tape with whose it is and what it is called. an agent has one, and one more
for each name it gives, which is how the agents that share a client's connection are told
apart. the editor owns them all and one view shows them, a row of their names over the one
shown, so they are there whether or not a tab shows the view. what is run and where it is
written is the caller's.

the shell shown is the one a command last started in, until the user picks one.

Source: [`src/ui/shells.mach`](../../../src/ui/shells.mach)

Uses types from [`mide.term.tape`](../term/tape.md).

| Type | | |
| :--- | :--- | :--- |
| [`Shell`](#shell) | `rec` | one shell |
| [`Shells`](#shells) | `rec` | the shells there are |

| Functions | |
| :--- | :--- |
| [`none`](#none) | no shells |
| [`dnit`](#dnit) | end every shell |
| [`at`](#at) | the shell of a number, or nil when it was let go of |
| [`shown`](#shown) | the shell to look at, or nil when there is none |
| [`forget`](#forget) | let go of a shell nothing runs in |
| [`clear`](#clear) | let go of every shell nothing runs in |
| [`claim`](#claim) | the shell a client's command is to be shown in: its own of that name, else one so called whose agent has left, else a new one |
| [`started`](#started) | a command starts in a shell |
| [`stopped`](#stopped) | a command that ran in a shell is over |
| [`left`](#left) | a client has left, and what was its own is anybody's |
| [`write`](#write) | write in a shell, when it is still there |
| [`step`](#step) | pick the shell so many after the one shown, going round |
| [`label`](#label) | append what a shell is called: the name it was given, else its client's, and its number where another was called so before it |

---

## Types

### Shell

```mach
pub rec Shell {
    id:     u64;
    who:    usize;
    client: Bytes;
    name:   Bytes;
    nth:    usize;
    gone:   bool;
    live:   usize;
    news:   bool;
    tape:   *mide.term.tape.Tape;
}
```

one shell

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `u64` | its number, never given twice in a run, which what writes to it holds |
| `who` | `usize` | the client whose commands it shows, or 0 for those no agent asked for |
| `client` | `Bytes` | what the client calls itself, empty where it does not say |
| `name` | `Bytes` | what the agent called it, empty for one it did not name |
| `nth` | `usize` | which it is of those called the same, from 1 |
| `gone` | `bool` | its agent has left |
| `live` | `usize` | how many commands run in it |
| `news` | `bool` | it was written to since it was last seen |
| `tape` | `*mide.term.tape.Tape` | what the commands wrote |

### Shells

```mach
pub rec Shells {
    list:   Vector[*Shell];
    made:   u64;
    last:   u64;
    picked: u64;
}
```

the shells there are

| Field | Type | |
| :--- | :--- | :--- |
| `list` | `Vector[*Shell]` | each, in the order they were made |
| `made` | `u64` | how many there have been |
| `last` | `u64` | the one a command last started in, by its number |
| `picked` | `u64` | the one the user picked, by its number, or 0 to show the last |

## Functions

### none

```mach
pub fun none() Shells
```

no shells

### dnit

```mach
pub fun dnit(g: *Shells)
```

end every shell

### at

```mach
pub fun at(g: *Shells, id: u64) *Shell
```

the shell of a number, or nil when it was let go of

### shown

```mach
pub fun shown(g: *Shells) *Shell
```

the shell to look at, or nil when there is none

### forget

```mach
pub fun forget(g: *Shells, i: usize) bool
```

let go of a shell nothing runs in

| Parameter | |
| :--- | :--- |
| `g` | the shells |
| `i` | its place in the list |
| **returns** | whether it went, which one with a command running does not |

### clear

```mach
pub fun clear(g: *Shells)
```

let go of every shell nothing runs in

### claim

```mach
pub fun claim(g: *Shells, who: usize, client: str, name: str) *Shell
```

the shell a client's command is to be shown in: its own of that name, else one so called
whose agent has left, else a new one

| Parameter | |
| :--- | :--- |
| `g` | the shells |
| `who` | the client, or 0 when no agent asked |
| `client` | what it calls itself, or nil |
| `name` | what the shell is called, or nil |
| **returns** | the shell, which has the client from here |

### started

```mach
pub fun started(g: *Shells, s: *Shell)
```

a command starts in a shell

### stopped

```mach
pub fun stopped(g: *Shells, id: u64)
```

a command that ran in a shell is over

### left

```mach
pub fun left(g: *Shells, who: usize)
```

a client has left, and what was its own is anybody's

### write

```mach
pub fun write(g: *Shells, id: u64, p: *u8, n: usize) bool
```

write in a shell, when it is still there

| Parameter | |
| :--- | :--- |
| `g` | the shells |
| `id` | its number |
| `p` | the bytes |
| `n` | how many |
| **returns** | whether it is |

### step

```mach
pub fun step(g: *Shells, by: i64)
```

pick the shell so many after the one shown, going round

### label

```mach
pub fun label(s: *Shell, out: *Bytes)
```

append what a shell is called: the name it was given, else its client's, and its number
where another was called so before it

