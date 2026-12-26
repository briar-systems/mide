[mide](../README.md) / [core](README.md) / **calls**

# mide.core.calls

ordered callbacks and file events for extensions

Source: [`src/core/calls.mach`](../../../src/core/calls.mach)

| Type | | |
| :--- | :--- | :--- |
| [`Arg`](#arg) | `rec` | one thing a function is called with |
| [`Back`](#back) | `def` | what is done with what a function gave back, once it was called: given the call, the vm it ran in and a pointer to the value it gave, or nil for both when it failed or was never made |
| [`Call`](#call) | `rec` | one call |
| [`Event`](#event) | `rec` | something that happened, told to every program that asked |
| [`Gate`](#gate) | `def` | whether a call a person made to an extension waits, given the extension: true while it is owed something that must reach it first, as where a view's cursor went |

| Functions | |
| :--- | :--- |
| [`begin`](#begin) | start with nothing waiting |
| [`to`](#to) | a call with nothing to call its function with yet |
| [`num`](#num) | add a number to what a call's function is called with |
| [`flag`](#flag) | add a truth to what a call's function is called with |
| [`text`](#text) | add bytes of text, which are copied |
| [`word`](#word) | add a text that ends at its 0, nil counting as none |
| [`free`](#free) | free what a call holds |
| [`post`](#post) | leave a call to be made |
| [`unhold`](#unhold) | leave the calls that wait to be made, in order, of each extension whose gate is open now |
| [`expire`](#expire) | let go of the calls of each extension whose first waited past HOLD_MS, as well as those whose gate is open |
| [`deadline`](#deadline) | the time by clock the first call that waits waits until, or -1 for none |
| [`holding`](#holding) | how many calls wait on their gate |
| [`plain`](#plain) | leave a call to a function that takes nothing |
| [`event`](#event-1) | say that something happened to a file, when anything asked to be told |
| [`tell`](#tell) | say that something happened that one extension alone is told of |
| [`count`](#count) | number of calls waiting to run |
| [`once`](#once) | leave a call to be made, but for one the same as a call that waits to be made already: that one is still to see things as they are now |
| [`anew`](#anew) | start the wait of an extension's calls on their gate again, as one that is in the middle of a call cannot be told what they wait for |
| [`boundary`](#boundary) | capture the end of a batch before invoking any callbacks |
| [`take`](#take) | transfer one call to its consumer |
| [`purge`](#purge) | discard callbacks of an extension that is shutting down |
| [`waiting`](#waiting) | whether another frame has work ready |
| [`arg_of`](#arg_of) | the arg of a command that calls a function of an extension |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `NONE` | `u32` | `0xffffffff` | no function |
| `OPEN` | `u8` | `0` | what happens that a program can ask to be told of, each with the file it happened to |
| `SAVE` | `u8` | `1` | it was written to disk |
| `CLOSE` | `u8` | `2` | it was closed |
| `SHOW` | `u8` | `3` | it became the one being worked on |
| `SETTINGS` | `u8` | `4` | the settings were read, as the editor starts and when they change |
| `CLOSED` | `u8` | `5` | a view's tab was closed |
| `CHANGE` | `u8` | `6` | an open document's text changed, told once a turn however often it did |
| `FOLDERS` | `u8` | `7` | the project has other folders than it had |
| `WORKING` | `u8` | `8` | another of them is the one being worked in, told with its path |
| `EVENTS` | `usize` | `9` |  |
| `FIRST` | `usize` | `5` | the events before this are api 1.0's |
| `LATER` | `usize` | `6` | the events from this on are api 1.2's |
| `LAST` | `usize` | `7` | and from this on api 1.6's |
| `EVENT_NAMES` | `[EVENTS]str` | `[EVENTS]str{...}` |  |
| `ARGS` | `usize` | `3` | the most a function is called with |
| `HOLD_MS` | `i64` | `500` | the longest in milliseconds a call a person made waits on its gate |

## Variables

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `gate` | `Gate` | `nil` | what decides whether a call a person made waits, set by what runs the extensions, or nil for none ever waiting |
| `events` | `Vector[Event]` |  | what happened that is not yet told |
| `heard` | `[EVENTS]usize` |  | how many functions wait to be told of each thing that happens |

## Types

### Arg

```mach
pub rec Arg {
    is:   bool;
    text: Bytes;
    num:  f64;
    bit:  bool;
}
```

one thing a function is called with

| Field | Type | |
| :--- | :--- | :--- |
| `is` | `bool` | it is text, not a number |
| `text` | `Bytes` | the text's bytes, owned |
| `num` | `f64` | the number |
| `bit` | `bool` | the number is true or false, 1 or 0 |

### Back

```mach
pub def Back: fun(*Call, ptr, ptr)
```

what is done with what a function gave back, once it was called: given the call, the vm it
ran in and a pointer to the value it gave, or nil for both when it failed or was never made

### Call

```mach
pub rec Call {
    serial: u64;
    posted: i64;
    owner:  u16;
    hook:   u32;
    user:   bool;
    n:      usize;
    args:   [ARGS]Arg;
    back:   Back;
    ctx:    u64;
    gen:    u64;
}
```

one call

| Field | Type | |
| :--- | :--- | :--- |
| `serial` | `u64` | order within the queue |
| `posted` | `i64` | monotonic time of insertion in milliseconds |
| `owner` | `u16` | the extension |
| `hook` | `u32` | which function it left |
| `user` | `bool` | a person asked for it just now, by a key or a press, so what it does may take the keyboard. what happens by itself, as a timer does, may not |
| `n` | `usize` | how many things it is called with |
| `args` | `[ARGS]Arg` | those |
| `back` | `Back` | what is done with what it gives back, or nil |
| `ctx` | `u64` | what back knows it by |
| `gen` | `u64` | the moment of that it was asked at, for back to tell whether it is still wanted |

### Event

```mach
pub rec Event {
    what:  u8;
    path:  str;
    owner: u16;
}
```

something that happened, told to every program that asked

| Field | Type | |
| :--- | :--- | :--- |
| `what` | `u8` | what happened |
| `path` | `str` | the file it happened to, or the name of the view |
| `owner` | `u16` | the extension alone it is told to, or 0 for every one |

### Gate

```mach
pub def Gate: fun(u16) bool
```

whether a call a person made to an extension waits, given the extension: true while it
is owed something that must reach it first, as where a view's cursor went

## Functions

### begin

```mach
pub fun begin()
```

start with nothing waiting

### to

```mach
pub fun to(owner: u16, hook: u32, user: bool) Call
```

a call with nothing to call its function with yet

### num

```mach
pub fun num(c: *Call, n: f64)
```

add a number to what a call's function is called with

### flag

```mach
pub fun flag(c: *Call, b: bool)
```

add a truth to what a call's function is called with

### text

```mach
pub fun text(c: *Call, p: *u8, len: usize)
```

add bytes of text, which are copied

### word

```mach
pub fun word(c: *Call, s: str)
```

add a text that ends at its 0, nil counting as none

### free

```mach
pub fun free(c: *Call)
```

free what a call holds

### post

```mach
pub fun post(c: Call)
```

leave a call to be made. one to no function is let go, and one a person made waits while
its extension is owed something first, or has a call that waits before it

### unhold

```mach
pub fun unhold()
```

leave the calls that wait to be made, in order, of each extension whose gate is open now

### expire

```mach
pub fun expire(now: i64, late: *Vector[u16])
```

let go of the calls of each extension whose first waited past HOLD_MS, as well as those
whose gate is open

| Parameter | |
| :--- | :--- |
| `now` | the time by clock, or a time past every call's for all of them |
| `late` | receives each extension whose calls waited too long, once |

### deadline

```mach
pub fun deadline() i64
```

the time by clock the first call that waits waits until, or -1 for none

### holding

```mach
pub fun holding() usize
```

how many calls wait on their gate

### plain

```mach
pub fun plain(owner: u16, hook: u32, user: bool)
```

leave a call to a function that takes nothing

### event

```mach
pub fun event(what: u8, path: str)
```

say that something happened to a file, when anything asked to be told

### tell

```mach
pub fun tell(what: u8, owner: u16, path: str)
```

say that something happened that one extension alone is told of

| Parameter | |
| :--- | :--- |
| `what` | what happened |
| `owner` | the extension, or 0 for every one |
| `path` | what it happened to |

### count

```mach
pub fun count() usize
```

number of calls waiting to run

| Parameter | |
| :--- | :--- |
| **returns** | pending calls |

### once

```mach
pub fun once(c: Call)
```

leave a call to be made, but for one the same as a call that waits to be made already: that
one is still to see things as they are now. for what comes round again and again, which
would pile up behind a call that runs for long

### anew

```mach
pub fun anew(owner: u16)
```

start the wait of an extension's calls on their gate again, as one that is in the middle
of a call cannot be told what they wait for

### boundary

```mach
pub fun boundary() u64
```

capture the end of a batch before invoking any callbacks

| Parameter | |
| :--- | :--- |
| **returns** | last serial eligible for this batch |

### take

```mach
pub fun take(through: u64, busy: Gate, out: *Call) bool
```

transfer one call to its consumer

| Parameter | |
| :--- | :--- |
| `through` | last eligible serial |
| `busy` | whether an extension is in the middle of a call, and so takes no other until it has ended, its calls keeping their order. nil when none ever is |
| `out` | recipient of the call and its arguments |
| **returns** | whether a call was transferred |

### purge

```mach
pub fun purge(owner: u16)
```

discard callbacks of an extension that is shutting down

| Parameter | |
| :--- | :--- |
| `owner` | extension to remove |

### waiting

```mach
pub fun waiting(busy: Gate) bool
```

whether another frame has work ready

| Parameter | |
| :--- | :--- |
| `busy` | as take has it |
| **returns** | true for calls that can be made or file events |

### arg_of

```mach
pub fun arg_of(owner: u16, hook: u32) i64
```

the arg of a command that calls a function of an extension

