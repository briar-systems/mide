[mide](../README.md) / [sys](README.md) / **proc**

# mide.sys.proc

child processes whose output arrives without blocking the interface

a Pipe is the reading end of a stream and a thread that reads it. the thread fills a
fixed buffer and wakes the main loop, which moves the bytes out when it next runs, so the
interface never waits on a child and a child never waits on the interface for long. the
thread allocates nothing, so the one allocator stays with the main thread.

a Child is a process with its output, and its error stream when that is kept apart,
behind pipes and its input open to write to. a write to a child blocks until it is
taken, which is safe because the child's output is always being read.

Source: [`src/sys/proc.mach`](../../../src/sys/proc.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Pipe`](#pipe) | `rec` | one stream being read |
| [`Spout`](#spout) | `rec` | one stream being written by a thread of its own, so that a reader that stops reading holds up nobody but itself: what it has no room for is not written |
| [`Meal`](#meal) | `rec` | all of a child's input, written by a thread and then closed, so that a program that writes before it has read all of it holds up nobody |
| [`Child`](#child) | `rec` | a running process |
| [`Command`](#command) | `rec` | a program found on the PATH and its arguments, as the system wants them |
| [`Env`](#env) | `rec` | the variables a child is given: this process's own, with some set over them |

| Functions | |
| :--- | :--- |
| [`wake`](#wake) | wake the main loop from another thread, which has left it something to find |
| [`listen`](#listen) | start reading a pipe's end |
| [`listen_to`](#listen_to) | start reading a stream |
| [`take`](#take) | move what a pipe has read into a buffer |
| [`over`](#over) | whether a pipe's stream ended and everything it read was taken |
| [`hang_up`](#hang_up) | stop reading a stream whose writers are gone or going |
| [`command`](#command-1) | find a program and lay out its arguments |
| [`become`](#become) | go on as another program, with this one's terminal, folder and environment |
| [`start`](#start) | start a process with its streams behind pipes |
| [`spout`](#spout-1) | have a child's input written by a thread, for input its program may never read |
| [`pour`](#pour) | give a child whose input a thread writes a line of it, whole or not at all |
| [`give`](#give) | hand a child all of its input, which a thread writes and then closes |
| [`send`](#send) | write to a child's input, all of it |
| [`hush`](#hush) | close a child's input, so that what reads it finds its end |
| [`exited`](#exited) | whether a child has exited, its code kept once it has |
| [`stop`](#stop) | end a child and everything it started, and stop reading it |
| [`same_name`](#same_name) | whether two name=value, or a name alone, say the same name |
| [`env_over`](#env_over) | this process's variables with others set over them |
| [`env_list`](#env_list) | the variables as start takes them, nil for this process's own |
| [`env_free`](#env_free) | let go of variables |

---

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `queue` | `*std.system.os.IoQueue` | `nil` | the queue a reader wakes when it has something, set once by main |

## Types

### Pipe

```mach
pub rec Pipe {
    fd:   usize;
    read: fun(usize, *u8, usize) i64;
    shut: fun(usize);
    lock: std.sync.mutex.Mutex;
    data: [ROOM]u8;
    len:  usize;
    over: bool;
}
```

one stream being read

a stream is whatever its read can read from: a pipe's end by default, or a socket, which
not every system reads as it reads a file.

| Field | Type | |
| :--- | :--- | :--- |
| `fd` | `usize` | the reading end |
| `read` | `fun(usize, *u8, usize) i64` | reads from it, giving the bytes read, 0 at its end or less on a failure |
| `shut` | `fun(usize)` | closes it |
| `lock` | `std.sync.mutex.Mutex` | guards data, len and over |
| `data` | `[ROOM]u8` | bytes read and not yet taken |
| `len` | `usize` | how many |
| `over` | `bool` | the stream ended and the thread is gone |

### Spout

```mach
pub rec Spout {
    fd:   usize;
    lock: std.sync.mutex.Mutex;
    more: std.sync.condition.Condition;
    data: [POUR]u8;
    len:  usize;
    shut: bool;
    gone: bool;
}
```

one stream being written by a thread of its own, so that a reader that stops reading
holds up nobody but itself: what it has no room for is not written

| Field | Type | |
| :--- | :--- | :--- |
| `fd` | `usize` | the writing end |
| `lock` | `std.sync.mutex.Mutex` | guards data, len, shut and gone |
| `more` | `std.sync.condition.Condition` | wakes the writer when there is something to write or it is to end |
| `data` | `[POUR]u8` | bytes waiting to be written |
| `len` | `usize` | how many |
| `shut` | `bool` | nothing more is to be written: the writer ends once data is empty |
| `gone` | `bool` | the writer has ended and the end is closed |

### Meal

```mach
pub rec Meal {
    fd:   usize;
    data: *u8;
    len:  usize;
    lock: std.sync.mutex.Mutex;
    gone: bool;
}
```

all of a child's input, written by a thread and then closed, so that a program that
writes before it has read all of it holds up nobody

| Field | Type | |
| :--- | :--- | :--- |
| `fd` | `usize` | the writing end |
| `data` | `*u8` | the input |
| `len` | `usize` | how long it is |
| `lock` | `std.sync.mutex.Mutex` | guards gone |
| `gone` | `bool` | the thread has ended and the end is closed |

### Child

```mach
pub rec Child {
    run:   std.process.exec.Child;
    stdin: usize;
    fed:   bool;
    feed:  *Spout;
    meal:  *Meal;
    out:   *Pipe;
    errs:  *Pipe;
    live:  bool;
    code:  i32;
}
```

a running process

| Field | Type | |
| :--- | :--- | :--- |
| `run` | `std.process.exec.Child` | its handle |
| `stdin` | `usize` | the writing end of its input |
| `fed` | `bool` | its input is still open, and is written to from here |
| `feed` | `*Spout` | what writes its input when that is not written from here, or nil |
| `meal` | `*Meal` | all of its input, being written by a thread, or nil |
| `out` | `*Pipe` | its output |
| `errs` | `*Pipe` | its error stream, or nil when that goes to out |
| `live` | `bool` | it has not been seen to exit |
| `code` | `i32` | its exit code once it has |

### Command

```mach
pub rec Command {
    path: str;
    args: [64]str;
}
```

a program found on the PATH and its arguments, as the system wants them

| Field | Type | |
| :--- | :--- | :--- |
| `path` | `str` | the program's file, owned |
| `args` | `[64]str` | the program and its arguments as given, a nil after the last |

### Env

```mach
pub rec Env {
    list: Vector[str];
}
```

the variables a child is given: this process's own, with some set over them

| Field | Type | |
| :--- | :--- | :--- |
| `list` | `Vector[str]` | each name=value, owned, and a nil after the last. empty when none are set over, so the child has this process's own |

## Functions

### wake

```mach
pub fun wake()
```

wake the main loop from another thread, which has left it something to find

### listen

```mach
pub fun listen(fd: usize) *Pipe
```

start reading a pipe's end

| Parameter | |
| :--- | :--- |
| `fd` | its reading end, which the pipe owns from here |
| **returns** | the pipe, or nil when no thread could be started |

### listen_to

```mach
pub fun listen_to(fd: usize, read: fun(usize, *u8, usize) i64, shut: fun(usize)) *Pipe
```

start reading a stream

| Parameter | |
| :--- | :--- |
| `fd` | what is read from, which the pipe owns from here |
| `read` | reads from it |
| `shut` | closes it |
| **returns** | the pipe, or nil when no thread could be started |

### take

```mach
pub fun take(p: *Pipe, out: *Bytes) bool
```

move what a pipe has read into a buffer

| Parameter | |
| :--- | :--- |
| `p` | the pipe |
| `out` | receives the bytes |
| **returns** | whether there were any |

### over

```mach
pub fun over(p: *Pipe) bool
```

whether a pipe's stream ended and everything it read was taken

### hang_up

```mach
pub fun hang_up(p: *Pipe)
```

stop reading a stream whose writers are gone or going

the thread ends when the last writer closes. one that has not ended after a moment is
left running with its pipe, which costs the pipe's memory and nothing else.

### command

```mach
pub fun command(c: *Command, argv: *str, n: usize, env: *str) bool
```

find a program and lay out its arguments

| Parameter | |
| :--- | :--- |
| `c` | receives the command, whose path the caller frees |
| `argv` | the program and its arguments |
| `n` | how many, 63 at most |
| `env` | the environment whose PATH it is looked up on, or nil for this process's |
| **returns** | whether there is such a program |

### become

```mach
pub fun become(argv: *str, n: usize)
```

go on as another program, with this one's terminal, folder and environment

the process becomes it where the system has that. windows has not, so there it is started
and waited for, and this one ends as it did. a return is that it did not start.

| Parameter | |
| :--- | :--- |
| `argv` | the program and its arguments, the program looked up on the PATH |
| `n` | how many, 63 at most |

### start

```mach
pub fun start(c: *Child, argv: *str, n: usize, env: *str, cwd: str, merged: bool) bool
```

start a process with its streams behind pipes

it has no controlling terminal, so a program that would ask on the terminal, as git and
ssh do for a password, fails on its error stream rather than writing over the editor.

| Parameter | |
| :--- | :--- |
| `c` | receives the child |
| `argv` | the program and its arguments, the program looked up on the PATH of its environment |
| `n` | how many, 63 at most |
| `env` | its environment, each name=value and a nil after the last, or nil for this one's |
| `cwd` | the directory it runs in, or nil for this one |
| `merged` | send its error stream to its output rather than keeping it apart |
| **returns** | whether it started |

### spout

```mach
pub fun spout(c: *Child) bool
```

have a child's input written by a thread, for input its program may never read

| Parameter | |
| :--- | :--- |
| `c` | the child, whose input is still open |
| **returns** | whether the thread started. the input is written as before when it did not |

### pour

```mach
pub fun pour(c: *Child, p: *u8, n: usize) bool
```

give a child whose input a thread writes a line of it, whole or not at all

| Parameter | |
| :--- | :--- |
| `c` | the child |
| `p` | the line, without its end |
| `n` | how long it is |
| **returns** | whether it was taken. it is not when the program has left too much unread |

### give

```mach
pub fun give(c: *Child, p: *u8, n: usize) bool
```

hand a child all of its input, which a thread writes and then closes

| Parameter | |
| :--- | :--- |
| `c` | the child, whose input is still open |
| `p` | the input, copied |
| `n` | how long it is |
| **returns** | whether the thread started. the input is open as before when it did not |

### send

```mach
pub fun send(c: *Child, p: *u8, n: usize) bool
```

write to a child's input, all of it

| Parameter | |
| :--- | :--- |
| `c` | the child |
| `p` | the bytes |
| `n` | how many |
| **returns** | whether they were all written |

### hush

```mach
pub fun hush(c: *Child)
```

close a child's input, so that what reads it finds its end

### exited

```mach
pub fun exited(c: *Child) bool
```

whether a child has exited, its code kept once it has

### stop

```mach
pub fun stop(c: *Child)
```

end a child and everything it started, and stop reading it

### same_name

```mach
pub fun same_name(a: str, b: str) bool
```

whether two name=value, or a name alone, say the same name

### env_over

```mach
pub fun env_over(over: *str, n: usize) Env
```

this process's variables with others set over them

| Parameter | |
| :--- | :--- |
| `over` | each name=value, set over a variable of the name or added |
| `n` | how many there are |
| **returns** | the variables, to be let go with env_free |

### env_list

```mach
pub fun env_list(e: *Env) *str
```

the variables as start takes them, nil for this process's own

### env_free

```mach
pub fun env_free(e: *Env)
```

let go of variables

