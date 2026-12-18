[mide](../README.md) / [lang](README.md) / **tools**

# mide.lang.tools

a language's tools: their command lines made, and what they write read

a tool is data: a command line with holes in it, and for a build how its lines are read
for problems. nothing here knows any one tool.

Source: [`src/lang/tools.mach`](../../../src/lang/tools.mach)

Uses types from [`mide.core.config`](../core/config.md), [`mide.lang.problems`](problems.md).

| Type | | |
| :--- | :--- | :--- |
| [`Fill`](#fill) | `rec` | what fills the holes of a command line |

| Functions | |
| :--- | :--- |
| [`next_hole`](#next_hole) | the next hole of a word |
| [`has`](#has) | whether a tool is there to run |
| [`wants`](#wants) | whether a tool's command line has a hole of a name |
| [`command`](#command) | a tool's command line with its holes filled |
| [`line`](#line) | a task's command line with its holes filled, as a tool's is: {args} alone is the arguments, a list setting's hole alone its words, and a word whose hole is empty goes |
| [`takes_args`](#takes_args) | whether a word of a command line is {args} alone, where the arguments go |
| [`filled`](#filled) | words with their holes filled, as a run's command line and arguments are |
| [`filled_one`](#filled_one) | one word with its holes filled, owned by the caller, or nil when a hole stood for nothing |
| [`release`](#release) | release a command line |
| [`read`](#read) | read one line a build wrote |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NOTHING` | `u8` | `255` | what a line that reports no problem reports |

## Types

### Fill

```mach
pub rec Fill {
    cfg:  *mide.core.config.Config;
    home: str;
    file: str;
    root: str;
    out:  str;
    tty:  str;
}
```

what fills the holes of a command line

| Field | Type | |
| :--- | :--- | :--- |
| `cfg` | `*mide.core.config.Config` | the settings |
| `home` | `str` | the table of the settings file the tool's own settings are in, or nil |
| `file` | `str` | the document being worked on, or nil |
| `root` | `str` | the project's folder |
| `out` | `str` | what the build wrote, or nil |
| `tty` | `str` | the terminal a debugged program is given, or nil |

## Functions

### next_hole

```mach
pub fun next_hole(text: str, from: *usize, name: *Bytes) bool
```

the next hole of a word

| Parameter | |
| :--- | :--- |
| `text` | the word |
| `from` | where to look from, moved past the hole found |
| `name` | receives the hole's name |
| **returns** | whether there was one |

### has

```mach
pub fun has(t: *Tool) bool
```

whether a tool is there to run

### wants

```mach
pub fun wants(t: *Tool, name: str) bool
```

whether a tool's command line has a hole of a name

### command

```mach
pub fun command(t: *Tool, f: *Fill, args: *Vector[str], out: *Vector[str]) bool
```

a tool's command line with its holes filled

| Parameter | |
| :--- | :--- |
| `t` | the tool |
| `f` | what fills the holes |
| `args` | what the word {args} becomes, each a word of its own |
| `out` | receives the words, owned by the caller |
| **returns** | whether there is a command to run |

### line

```mach
pub fun line(words: *Vector[str], f: *Fill, args: *Vector[str], out: *Vector[str]) bool
```

a task's command line with its holes filled, as a tool's is: {args} alone is the
arguments, a list setting's hole alone its words, and a word whose hole is empty goes

| Parameter | |
| :--- | :--- |
| `words` | the words, each a group of its own |
| `f` | what fills the holes |
| `args` | what the word {args} becomes |
| `out` | receives the words, owned by the caller |
| **returns** | whether there is a command to run |

### takes_args

```mach
pub fun takes_args(words: *Vector[str]) bool
```

whether a word of a command line is {args} alone, where the arguments go

### filled

```mach
pub fun filled(f: *Fill, words: *Vector[str], out: *Vector[str]) bool
```

words with their holes filled, as a run's command line and arguments are

| Parameter | |
| :--- | :--- |
| `f` | what fills the holes |
| `words` | the words |
| `out` | receives each filled, owned by the caller, a hole that stands for nothing left empty |
| **returns** | whether every hole stood for something |

### filled_one

```mach
pub fun filled_one(f: *Fill, text: str) str
```

one word with its holes filled, owned by the caller, or nil when a hole stood for nothing

### release

```mach
pub fun release(argv: *Vector[str])
```

release a command line

### read

```mach
pub fun read(r: *Reader, root: str, line: *u8, n: usize, list: *mide.lang.problems.List, built: *str, outs: *Vector[Pair]) u8
```

read one line a build wrote

| Parameter | |
| :--- | :--- |
| `r` | how its lines are read |
| `root` | the folder its paths are under |
| `line` | the line |
| `n` | its length |
| `list` | receives a problem the line reports, unless a language server reported it there already |
| `built` | set to the file the line says was built, owned, the one it held released |
| `outs` | receives each output the line names by its artifact, its path absolute, or nil |
| **returns** | the level of the problem the line reports, or NOTHING |

