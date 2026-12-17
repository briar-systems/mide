[mide](../README.md) / [lang](README.md) / **shape**

# mide.lang.shape

a formatter: a language's format tool, handed a document's text and read for it formatted

the tool is given the text on its input and writes it formatted on its output. what it
writes replaces the document's text only when it ended well and the document is as it
was when the tool was started, so nothing typed meanwhile is lost.

Source: [`src/lang/shape.mach`](../../../src/lang/shape.mach)

Uses types from [`mide.sys.proc`](../sys/proc.md).

| Type | | |
| :--- | :--- | :--- |
| [`State`](#state) | `def` | what a poll found |
| [`Shaper`](#shaper) | `rec` | a document being formatted |

| Functions | |
| :--- | :--- |
| [`init`](#init) | |
| [`start`](#start) | start formatting a document |
| [`poll`](#poll) | read what the tool wrote since the last poll |
| [`stop`](#stop) | end a formatter under way, its document left as it is |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `IDLE` | `State` | `0` | nothing is being formatted |
| `BUSY` | `State` | `1` | the tool has not ended |
| `DONE` | `State` | `2` | it ended well, and out holds the text formatted |
| `FAILED` | `State` | `3` | it ended badly, and said holds why |

## Types

### State

```mach
pub def State: u8
```

what a poll found

### Shaper

```mach
pub rec Shaper {
    child: mide.sys.proc.Child;
    on:    bool;
    out:   Bytes;
    said:  Bytes;
    path:  str;
    rev:   u64;
    save:  bool;
}
```

a document being formatted

| Field | Type | |
| :--- | :--- | :--- |
| `child` | `mide.sys.proc.Child` | the tool |
| `on` | `bool` | it has not ended |
| `out` | `Bytes` | what it wrote on its output |
| `said` | `Bytes` | what it wrote on its error stream |
| `path` | `str` | the document's file, owned |
| `rev` | `u64` | the document's revision when the tool was started |
| `save` | `bool` | the document is to be written to its file once it is formatted |

## Functions

### init

```mach
pub fun init(s: *Shaper)
```

### start

```mach
pub fun start(s: *Shaper, argv: *Vector[str], root: str, text: *Bytes, path: str, rev: u64, save: bool) bool
```

start formatting a document

| Parameter | |
| :--- | :--- |
| `s` | the formatter, with nothing under way |
| `argv` | the tool's command line |
| `root` | the folder it runs in |
| `text` | the document's text |
| `path` | the document's file, copied |
| `rev` | the document's revision |
| `save` | write the document once it is formatted |
| **returns** | whether the tool started |

### poll

```mach
pub fun poll(s: *Shaper) State
```

read what the tool wrote since the last poll

### stop

```mach
pub fun stop(s: *Shaper)
```

end a formatter under way, its document left as it is

