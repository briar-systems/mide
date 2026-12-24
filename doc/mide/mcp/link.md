[mide](../README.md) / [mcp](README.md) / **link**

# mide.mcp.link

the door other programs come in by: a local socket, and the lines its clients send

an editor that is let be driven listens on a socket of its own, in a directory only its
user reads, with a card beside it saying which folder it has open. a client connects and
speaks in lines. everything here is carriage: what a line means is the caller's.

three kinds of thread move the bytes, and none of them allocates or touches the editor.
one accepts connections and parks them. each client has a reader, a pipe as a child's
output has, and a writer that empties a fixed buffer the main loop fills, so a client that
stops reading costs its own buffer and never holds the interface. the main loop takes
clients and lines when it runs, and is the only thing that acts on them.

Source: [`src/mcp/link.mach`](../../../src/mcp/link.mach)

Uses types from [`mide.sys.proc`](../sys/proc.md).

| Type | | |
| :--- | :--- | :--- |
| [`Link`](#link) | `rec` | the door |

| Functions | |
| :--- | :--- |
| [`home`](#home) | the directory every editor of this user keeps its socket and card in, made if it is not there, or false when no place for it is known |
| [`listen`](#listen) | start reading a connection by a thread, which wakes who waits on the queue |
| [`open`](#open) | open the door and say on a card what is behind it |
| [`tell`](#tell) | say on the card what is behind the door, in place of what it said before |
| [`next`](#next) | the next whole line a client has sent |
| [`send`](#send) | send a client a line |
| [`drop`](#drop) | let go of a client: what is waiting to be written to it is, and then it is hung up on |
| [`here`](#here) | whether a client is still connected |
| [`count`](#count) | how many clients are connected |
| [`close`](#close) | shut the door: no more come in, those inside are told it is over, and the card goes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `WIRE` | `i64` | `3` | the version of what is spoken over the socket |
| `CLIENTS` | `usize` | `8` | how many may be connected at once |
| `NONE` | `usize` | `0` | no client: ids count from 1 |
| `OUT` | `usize` | `1048576` | bytes a client may have waiting to be written to it |

## Types

### Link

```mach
pub rec Link {
    on:      bool;
    path:    str;
    card:    str;
    door:    std.net.local.Listener;
    lock:    std.sync.mutex.Mutex;
    fresh:   [CLIENTS]std.net.local.Stream;
    nfresh:  usize;
    stop:    bool;
    idle:    bool;
    clients: [CLIENTS]*Client;
    next:    usize;
}
```

the door

| Field | Type | |
| :--- | :--- | :--- |
| `on` | `bool` | it is open |
| `path` | `str` | its socket |
| `card` | `str` | the file beside it that says what this editor has open |
| `door` | `std.net.local.Listener` | the listener |
| `lock` | `std.sync.mutex.Mutex` | guards fresh, nfresh, stop and idle |
| `fresh` | `[CLIENTS]std.net.local.Stream` | connections accepted and not yet taken up by the main loop |
| `nfresh` | `usize` | how many |
| `stop` | `bool` | the accepting thread is to end |
| `idle` | `bool` | it has ended |
| `clients` | `[CLIENTS]*Client` | who is connected |
| `next` | `usize` | the id the next client gets |

## Functions

### home

```mach
pub fun home(out: *Bytes) bool
```

the directory every editor of this user keeps its socket and card in, made if it is not
there, or false when no place for it is known

### listen

```mach
pub fun listen(s: *std.net.local.Stream) *mide.sys.proc.Pipe
```

start reading a connection by a thread, which wakes who waits on the queue

| Parameter | |
| :--- | :--- |
| `s` | the connection, whose reading and closing are the pipe's from here |
| **returns** | the pipe, or nil when no thread could be started, the connection closed |

### open

```mach
pub fun open(l: *Link, roots: *Vector[str]) bool
```

open the door and say on a card what is behind it

| Parameter | |
| :--- | :--- |
| `l` | the link, which stays where it is while it is open |
| `roots` | the folders this editor has open, the one it is known by first |
| **returns** | whether it opened |

### tell

```mach
pub fun tell(l: *Link, roots: *Vector[str])
```

say on the card what is behind the door, in place of what it said before

the card is replaced whole, since a bridge may be reading it.

| Parameter | |
| :--- | :--- |
| `l` | the link, open |
| `roots` | the folders this editor has open, the one it is known by first |

### next

```mach
pub fun next(l: *Link, who: *usize, line: *Bytes) bool
```

the next whole line a client has sent

connections accepted since the last call become clients, and a client whose far end hung
up is let go, here, since this is what the main loop calls each time it runs.

| Parameter | |
| :--- | :--- |
| `l` | the link |
| `who` | receives the client's id |
| `line` | receives the line, without its end |
| **returns** | whether there was one |

### send

```mach
pub fun send(l: *Link, who: usize, line: *Bytes)
```

send a client a line

a client with no room left for it is not reading, and is let go of.

| Parameter | |
| :--- | :--- |
| `l` | the link |
| `who` | the client |
| `line` | the line, without its end |

### drop

```mach
pub fun drop(l: *Link, who: usize)
```

let go of a client: what is waiting to be written to it is, and then it is hung up on

### here

```mach
pub fun here(l: *Link, who: usize) bool
```

whether a client is still connected

### count

```mach
pub fun count(l: *Link) usize
```

how many clients are connected

### close

```mach
pub fun close(l: *Link)
```

shut the door: no more come in, those inside are told it is over, and the card goes

a client's threads end when its far end hangs up, which a client that is told does. one
that does not is left with its threads and its buffer, which cost nothing else.

