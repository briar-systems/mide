[mide](../README.md) / [lang](README.md) / **dap**

# mide.lang.dap

the debug adapter: a debugger spoken to over its pipes

this is the protocol and nothing else. it starts the adapter, sends the requests the
editor makes and hands back what comes in as events for the editor to act on. lines are
counted from 0 here and from 1 on the wire.

Source: [`src/lang/dap.mach`](../../../src/lang/dap.mach)

Uses types from [`mide.base.js`](../base/js.md), [`mide.sys.rpc`](../sys/rpc.md).

| Type | | |
| :--- | :--- | :--- |
| [`What`](#what) | `def` | what a request asks for |
| [`Kind`](#kind) | `def` | what came in |
| [`Session`](#session) | `rec` | a session with an adapter |
| [`Event`](#event) | `rec` | one thing that came in |
| [`Frame`](#frame) | `rec` | a function being run, one entry of the stack |
| [`Var`](#var) | `rec` | a variable, or a scope holding some |

| Functions | |
| :--- | :--- |
| [`init`](#init) | set up with no adapter running |
| [`start`](#start) | start the adapter |
| [`stop`](#stop) | end the adapter and the program it runs |
| [`launch`](#launch) | run a program under the debugger |
| [`breakpoints`](#breakpoints) | say which lines of a file to stop at, replacing what was said of it before |
| [`ask`](#ask) | a request that names one thing by a number |
| [`evaluate`](#evaluate) | ask what an expression is worth in a frame |
| [`next`](#next) | the next thing that came in |
| [`frames_clear`](#frames_clear) | drop a list of frames |
| [`frames`](#frames) | read the frames of a stack |
| [`var_at`](#var_at) | read one of a list of variables or scopes |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `INITIALIZE` | `What` | `0` |  |
| `LAUNCH` | `What` | `1` |  |
| `BREAKPOINTS` | `What` | `2` |  |
| `CONFIGURED` | `What` | `3` |  |
| `STACK` | `What` | `4` |  |
| `SCOPES` | `What` | `5` |  |
| `VARIABLES` | `What` | `6` |  |
| `CONTINUE` | `What` | `7` |  |
| `NEXT` | `What` | `8` |  |
| `STEP_IN` | `What` | `9` |  |
| `STEP_OUT` | `What` | `10` |  |
| `PAUSE` | `What` | `11` |  |
| `EVALUATE` | `What` | `12` |  |
| `DISCONNECT` | `What` | `13` |  |
| `NOTHING` | `Kind` | `0` |  |
| `REPLY` | `Kind` | `1` | the answer to a request |
| `INITIALIZED` | `Kind` | `2` | the adapter is ready for breakpoints |
| `STOPPED` | `Kind` | `3` | the program stopped |
| `CONTINUED` | `Kind` | `4` | the program runs again |
| `OUTPUT` | `Kind` | `5` | the program or the debugger wrote something |
| `EXITED` | `Kind` | `6` | the program ended |
| `TERMINATED` | `Kind` | `7` | the session is over |
| `DIED` | `Kind` | `8` | the adapter is gone |

## Types

### What

```mach
pub def What: u8
```

what a request asks for

### Kind

```mach
pub def Kind: u8
```

what came in

### Session

```mach
pub rec Session {
    peer:  mide.sys.rpc.Peer;
    on:    bool;
    seq:   i64;
    waits: Vector[Wait];
    out:   Bytes;
}
```

a session with an adapter

| Field | Type | |
| :--- | :--- | :--- |
| `peer` | `mide.sys.rpc.Peer` | the process and its messages |
| `on` | `bool` | it was started and has not ended |
| `seq` | `i64` | the number of the last request sent |
| `waits` | `Vector[Wait]` | requests not answered yet |
| `out` | `Bytes` | the message being written |

### Event

```mach
pub rec Event {
    kind: Kind;
    what: What;
    tag:  i64;
    ok:   bool;
    body: *mide.base.js.Value;
    why:  *mide.base.js.Value;
}
```

one thing that came in

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `Kind` | what it is |
| `what` | `What` | for a reply, what was asked |
| `tag` | `i64` | for a reply, the asker's number |
| `ok` | `bool` | for a reply, whether the request succeeded |
| `body` | `*mide.base.js.Value` | the message's body, valid until the next call |
| `why` | `*mide.base.js.Value` | for a reply that failed, the adapter's reason |

### Frame

```mach
pub rec Frame {
    id:   i64;
    name: str;
    path: str;
    line: usize;
}
```

a function being run, one entry of the stack

| Field | Type | |
| :--- | :--- | :--- |
| `id` | `i64` | what the adapter knows it by |
| `name` | `str` | the function, owned |
| `path` | `str` | its source file, owned, or nil when it has none |
| `line` | `usize` | the line it is at |

### Var

```mach
pub rec Var {
    name:  str;
    value: str;
    ref:   i64;
}
```

a variable, or a scope holding some

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | its name, owned |
| `value` | `str` | its value as text, owned |
| `ref` | `i64` | what its children are asked for by, 0 when it has none |

## Functions

### init

```mach
pub fun init(s: *Session)
```

set up with no adapter running

### start

```mach
pub fun start(s: *Session, argv: *str, n: usize, cwd: str) bool
```

start the adapter

| Parameter | |
| :--- | :--- |
| `s` | the session |
| `argv` | the adapter's command line |
| `n` | how many arguments |
| `cwd` | the folder it runs in |
| **returns** | whether it started |

### stop

```mach
pub fun stop(s: *Session)
```

end the adapter and the program it runs

### launch

```mach
pub fun launch(s: *Session, program: str, cwd: str, args: *str, n: usize, env: *Vector[Pair])
```

run a program under the debugger

| Parameter | |
| :--- | :--- |
| `s` | the session |
| `program` | the program's file |
| `cwd` | the folder it runs in |
| `args` | its arguments |
| `n` | how many |
| `env` | names set in its environment over the adapter's |

### breakpoints

```mach
pub fun breakpoints(s: *Session, path: str, lines: *usize, n: usize)
```

say which lines of a file to stop at, replacing what was said of it before

| Parameter | |
| :--- | :--- |
| `s` | the session |
| `path` | the file |
| `lines` | the lines |
| `n` | how many |

### ask

```mach
pub fun ask(s: *Session, what: What, key: str, n: i64, tag: i64)
```

a request that names one thing by a number

| Parameter | |
| :--- | :--- |
| `s` | the session |
| `what` | the request |
| `key` | what the number is called |
| `n` | the number |
| `tag` | handed back with the answer |

### evaluate

```mach
pub fun evaluate(s: *Session, text: str, frame: i64)
```

ask what an expression is worth in a frame

### next

```mach
pub fun next(s: *Session, out: *Event) bool
```

the next thing that came in

| Parameter | |
| :--- | :--- |
| `s` | the session |
| `out` | receives it |
| **returns** | whether there was one |

### frames_clear

```mach
pub fun frames_clear(v: *Vector[Frame])
```

drop a list of frames

### frames

```mach
pub fun frames(body: *mide.base.js.Value, out: *Vector[Frame])
```

read the frames of a stack

| Parameter | |
| :--- | :--- |
| `body` | the answer to a STACK request |
| `out` | receives them, the innermost first |

### var_at

```mach
pub fun var_at(list: *mide.base.js.Value, i: usize) Var
```

read one of a list of variables or scopes

| Parameter | |
| :--- | :--- |
| `list` | the list |
| `i` | which |
| **returns** | it, its text owned |

