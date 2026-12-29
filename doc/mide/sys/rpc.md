[mide](../README.md) / [sys](README.md) / **rpc**

# mide.sys.rpc

json messages over a child's pipes, each behind a Content-Length header

the language server and the debug adapter both speak this framing. a Peer is the child
and what it has written that is not a whole message yet. next hands over one message at
a time, parsed, and valid until the next call.

Source: [`src/sys/rpc.mach`](../../../src/sys/rpc.mach)

Uses types from [`mide.base.js`](../base/js.md), [`mide.sys.proc`](proc.md).

| Type | | |
| :--- | :--- | :--- |
| [`Peer`](#peer) | `rec` | a child spoken to in messages |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up with no child |
| [`start`](#start) | start the child |
| [`why`](#why) | the queue failure or last line from the child's error stream |
| [`stop`](#stop) | end the child |
| [`gone`](#gone) | whether the stream failed or the child exited and next has drained it |
| [`send`](#send) | queue one complete message without waiting for the child |
| [`cut`](#cut) | cut one whole message off the front of what was read |
| [`next`](#next) | the next message the child sent, or nil when none is whole yet |

---

## Types

### Peer

```mach
pub rec Peer {
    child: mide.sys.proc.Child;
    live:  bool;
    peak:  usize;
    lost:  bool;
    raw:   Bytes;
    body:  Bytes;
    msg:   mide.base.js.Doc;
    held:  bool;
    junk:  Bytes;
}
```

a child spoken to in messages

| Field | Type | |
| :--- | :--- | :--- |
| `child` | `mide.sys.proc.Child` | the process |
| `live` | `bool` | it was started and has not been stopped |
| `peak` | `usize` | largest frame queued for this child |
| `lost` | `bool` | a message could not be queued, so the stream must end |
| `raw` | `Bytes` | what it wrote that is not yet read as messages |
| `body` | `Bytes` | the bytes of the message last handed over, which its tree points into |
| `msg` | `mide.base.js.Doc` | that message |
| `held` | `bool` | msg holds a tree to release |
| `junk` | `Bytes` | the end of what it wrote to its error stream, read so the stream never fills |

## Functions

### init

```mach
pub fun init(p: *Peer)
```

set up with no child

### start

```mach
pub fun start(p: *Peer, argv: *str, n: usize, cwd: str) bool
```

start the child

| Parameter | |
| :--- | :--- |
| `p` | the peer |
| `argv` | its command line |
| `n` | how many arguments |
| `cwd` | the directory it runs in, or nil |
| **returns** | whether it started |

### why

```mach
pub fun why(p: *Peer, out: *Bytes)
```

the queue failure or last line from the child's error stream

| Parameter | |
| :--- | :--- |
| `p` | the peer |
| `out` | receives the line, nothing when it wrote none |

### stop

```mach
pub fun stop(p: *Peer)
```

end the child

### gone

```mach
pub fun gone(p: *Peer) bool
```

whether the stream failed or the child exited and next has drained it

| Parameter | |
| :--- | :--- |
| `p` | the peer, after next returned nil |
| **returns** | whether to stop the peer |

### send

```mach
pub fun send(p: *Peer, body: *Bytes)
```

queue one complete message without waiting for the child

| Parameter | |
| :--- | :--- |
| `p` | the peer |
| `body` | the message's json, copied before returning |

### cut

```mach
pub fun cut(raw: *Bytes, body: *Bytes) bool
```

cut one whole message off the front of what was read

| Parameter | |
| :--- | :--- |
| `raw` | what was read |
| `body` | receives the message's bytes |
| **returns** | whether there was a whole one |

### next

```mach
pub fun next(p: *Peer) *mide.base.js.Value
```

the next message the child sent, or nil when none is whole yet

the tree is the peer's and lasts until the next call.

