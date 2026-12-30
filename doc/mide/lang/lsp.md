[mide](../README.md) / [lang](README.md) / **lsp**

# mide.lang.lsp

a language server, spoken to over its pipes

this is the protocol and nothing else. it starts a server, keeps it told of what the
open documents hold, sends the requests the editor makes and hands back what comes in as
events for the editor to act on. which server reads which file is not known here.

a column is a byte here. a server is asked to count the same way, and one that will not
counts in utf-16, so what goes to it and what comes from it is counted again at the door.

Source: [`src/lang/lsp.mach`](../../../src/lang/lsp.mach)

Uses types from [`mide.base.js`](../base/js.md), [`mide.sys.rpc`](../sys/rpc.md), [`mide.text.doc`](../text/doc.md), [`mide.text.syntax`](../text/syntax.md).

| Type | | |
| :--- | :--- | :--- |
| [`What`](#what) | `def` | what a request asks for |
| [`State`](#state) | `def` | where the server is in its life |
| [`Server`](#server) | `rec` | a server |
| [`Paint`](#paint) | `rec` | what one kind of name a server tells of is colored as |
| [`Kind`](#kind) | `def` | what came in |
| [`Event`](#event) | `rec` | one thing that came in |
| [`Location`](#location) | `rec` | a place in a file |
| [`Edit`](#edit) | `rec` | a change to make to a document |

| Functions | |
| :--- | :--- |
| [`rule`](#rule) | read one color: a kind, any modifiers after dots, = and a class |
| [`names`](#names) | whether a server tells what the names in a document are |
| [`named`](#named) | read what a server said the names in a document are |
| [`init`](#init) | set up with no server running |
| [`is`](#is) | whether a server is the one a command line on a folder would start |
| [`narrow`](#narrow) | a column a server wrote, as a byte of the line it is in |
| [`uri`](#uri) | append a path as a file uri: its separators as /, and a / before a path that starts with none, as a windows drive's does |
| [`path_of`](#path_of) | the path a file uri names, owned by the caller |
| [`member_path`](#member_path) | the path an object's member is keyed by, when its keys are file uris, owned by the caller |
| [`pos_of`](#pos_of) | a position the server wrote |
| [`start`](#start) | start a server on a folder |
| [`waiting`](#waiting) | whether this server still owes an answer to a request |
| [`stop`](#stop) | end the server and leave its place ready for another |
| [`sync`](#sync) | bring the server up to date with a document: open it there, or send what changed |
| [`saved`](#saved) | tell the server a document reached the disk |
| [`closed`](#closed) | tell the server a document was closed |
| [`ask`](#ask) | ask something about a place in a document the server has been told of |
| [`next`](#next) | the next thing that came in |
| [`locations`](#locations) | read a location, or each of a list of them |
| [`edits`](#edits) | read a list of text edits |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INITIALIZE` | `What` | `0` |  |
| `COMPLETION` | `What` | `1` |  |
| `HOVER` | `What` | `2` |  |
| `DEFINITION` | `What` | `3` |  |
| `REFERENCES` | `What` | `4` |  |
| `RENAME` | `What` | `5` |  |
| `FORMAT` | `What` | `6` |  |
| `SYMBOLS` | `What` | `7` |  |
| `FIXES` | `What` | `8` |  |
| `SIGNATURE` | `What` | `9` |  |
| `TOKENS` | `What` | `10` |  |
| `OFF` | `State` | `0` |  |
| `STARTING` | `State` | `1` |  |
| `READY` | `State` | `2` |  |
| `FAILED` | `State` | `3` | it would not start or it died, and is not tried again |
| `NOTHING` | `Kind` | `0` |  |
| `DIAGNOSTICS` | `Kind` | `1` | body is the notification's params |
| `REPLY` | `Kind` | `2` | body is the result, nil when the request failed |
| `DIED` | `Kind` | `3` |  |
| `RENAMED` | `Kind` | `4` | what the server told of names holds no longer |

## Types

### What

```mach
pub def What: u8
```

what a request asks for

### State

```mach
pub def State: u8
```

where the server is in its life

### Server

```mach
pub rec Server {
    peer:  mide.sys.rpc.Peer;
    state: State;
    argv:  Vector[str];
    root:  str;
    wide:  bool;
    whole: bool;
    waits: Vector[Wait];
    out:   Bytes;
    why:   Bytes;
    rules: Vector[str];
    names: Vector[Paint];
}
```

a server

| Field | Type | |
| :--- | :--- | :--- |
| `peer` | `mide.sys.rpc.Peer` | the process and its messages |
| `state` | `State` | where it is in its life |
| `argv` | `Vector[str]` | its command line, owned |
| `root` | `str` | the folder it was started on, owned |
| `wide` | `bool` | it counts columns in utf-16 |
| `whole` | `bool` | it takes a changed document as its whole text, and not as what changed |
| `waits` | `Vector[Wait]` | requests not answered yet |
| `out` | `Bytes` | the message being written |
| `why` | `Bytes` | the last line it wrote to its error stream before it ended |

### Paint

```mach
pub rec Paint {
    kind:  u32;
    with:  u32;
    class: mide.text.syntax.Class;
}
```

what one kind of name a server tells of is colored as

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `u32` | the kind's place in the server's own list of them |
| `with` | `u32` | the modifiers a name has to have, as bits in the server's own order |
| `class` | `mide.text.syntax.Class` | the class |

### Kind

```mach
pub def Kind: u8
```

what came in

### Event

```mach
pub rec Event {
    kind: Kind;
    what: What;
    id:   i64;
    tag:  i64;
    body: *mide.base.js.Value;
}
```

one thing that came in

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is |
| `what` | `What` | for a reply, what was asked |
| `id` | `i64` | for a reply, the request's id |
| `tag` | `i64` | for a reply, the asker's number |
| `body` | `*mide.base.js.Value` | the part of the message that matters, valid until the next call |

### Location

```mach
pub rec Location {
    path: str;
    from: Pos;
    to:   Pos;
}
```

a place in a file

| Field | Type | |
| :--- | :--- | :--- |
| `path` | `str` | the file, owned |
| `from` | `Pos` | where it starts |
| `to` | `Pos` | where it ends |

### Edit

```mach
pub rec Edit {
    from: Pos;
    to:   Pos;
    text: str;
}
```

a change to make to a document

| Field | Type | |
| :--- | :--- | :--- |
| `from` | `Pos` | where the replaced text starts |
| `to` | `Pos` | where it ends |
| `text` | `str` | what replaces it, owned |

## Functions

### rule

```mach
pub fun rule(text: str, kinds: *mide.base.js.Value, mods: *mide.base.js.Value, out: *Paint) bool
```

read one color: a kind, any modifiers after dots, = and a class

| Parameter | |
| :--- | :--- |
| `text` | the color as it is written |
| `kinds` | the server's kinds of name, or nil only to see that it is well written |
| `mods` | the server's modifiers |
| `out` | receives it |
| **returns** | whether it is well written, and with a server's lists whether the server has its kind and every modifier |

### names

```mach
pub fun names(s: *Server) bool
```

whether a server tells what the names in a document are

### named

```mach
pub fun named(s: *Server, d: *Doc, body: *mide.base.js.Value, out: *Vector[mide.text.doc.Tok])
```

read what a server said the names in a document are

the answer is runs of five numbers: lines down from the run before, columns along from it
or from the line's start, a length, a kind and its modifiers, the columns and lengths
counted as the server counts them. a run that is not in the document is passed over.

| Parameter | |
| :--- | :--- |
| `s` | the server |
| `d` | the document, as it was when the server was asked |
| `body` | the answer |
| `out` | receives the runs that have a color, in order |

### init

```mach
pub fun init(s: *Server)
```

set up with no server running

### is

```mach
pub fun is(s: *Server, argv: *Vector[str], root: str) bool
```

whether a server is the one a command line on a folder would start

### narrow

```mach
pub fun narrow(s: *Server, line: *u8, n: usize, col: usize) usize
```

a column a server wrote, as a byte of the line it is in

### uri

```mach
pub fun uri(path: str, out: *Bytes)
```

append a path as a file uri: its separators as /, and a / before a path that starts with
none, as a windows drive's does

### path_of

```mach
pub fun path_of(v: *mide.base.js.Value) str
```

the path a file uri names, owned by the caller

### member_path

```mach
pub fun member_path(v: *mide.base.js.Value, i: usize) str
```

the path an object's member is keyed by, when its keys are file uris, owned by the caller

### pos_of

```mach
pub fun pos_of(v: *mide.base.js.Value) Pos
```

a position the server wrote

### start

```mach
pub fun start(s: *Server, argv: *Vector[str], root: str, options: str, colors: *Vector[str]) bool
```

start a server on a folder

| Parameter | |
| :--- | :--- |
| `s` | the server, not running |
| `argv` | its command line, copied |
| `root` | the folder, copied |
| `options` | what it is handed as it starts, as json, or nil |
| **returns** | whether it started |

### waiting

```mach
pub fun waiting(s: *Server, id: i64) bool
```

whether this server still owes an answer to a request

| Parameter | |
| :--- | :--- |
| `s` | the server |
| `id` | the request's id, or zero for none |

### stop

```mach
pub fun stop(s: *Server)
```

end the server and leave its place ready for another

### sync

```mach
pub fun sync(s: *Server, d: *Doc, id: str)
```

bring the server up to date with a document: open it there, or send what changed

the queued changes are read from where the server was last told to, and left queued:
whoever owns the queue forgets them once every follower of the document has read them.

| Parameter | |
| :--- | :--- |
| `s` | the server |
| `d` | the document, which this server and no other reads |
| `id` | what the server calls the document's language |

### saved

```mach
pub fun saved(s: *Server, d: *Doc)
```

tell the server a document reached the disk

### closed

```mach
pub fun closed(s: *Server, d: *Doc)
```

tell the server a document was closed

### ask

```mach
pub fun ask(s: *Server, what: What, d: *Doc, at: Pos, text: str, tag: i64, tab: i32, spaces: bool) i64
```

ask something about a place in a document the server has been told of

| Parameter | |
| :--- | :--- |
| `s` | the server |
| `what` | what to ask |
| `d` | the document |
| `at` | the place |
| `text` | the new name of a rename, else nil |
| `tag` | handed back with the answer |
| `tab` | for a format, the width of an indent |
| `spaces` | for a format, whether it indents with spaces |
| **returns** | the request's id, or 0 when the server cannot be asked |

### next

```mach
pub fun next(s: *Server, out: *Event) bool
```

the next thing that came in

| Parameter | |
| :--- | :--- |
| `s` | the server |
| `out` | receives it |
| **returns** | whether there was one |

### locations

```mach
pub fun locations(v: *mide.base.js.Value, out: *Vector[Location])
```

read a location, or each of a list of them

| Parameter | |
| :--- | :--- |
| `v` | a Location, a list of them, or nil |
| `out` | receives them, their paths owned |

### edits

```mach
pub fun edits(v: *mide.base.js.Value, out: *Vector[Edit])
```

read a list of text edits

| Parameter | |
| :--- | :--- |
| `v` | the list |
| `out` | receives them, their text owned |

