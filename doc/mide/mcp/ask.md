[mide](../README.md) / [mcp](README.md) / **ask**

# mide.mcp.ask

an ask: one thing an agent asked of the editor, and the tool that answers it

a tool is given the ask and its arguments, and says what is to be done by what it leaves
in the ask: input to feed the editor, that it did something itself, a test for when it
is done, or only its answer. the hub that takes asks reads these and no tool's mind, so a
new tool is a function that fills an ask in and a row of the table.

Source: [`src/mcp/ask.mach`](../../../src/mcp/ask.mach)

Uses types from [`mide.base.js`](../base/js.md).

| Type | | |
| :--- | :--- | :--- |
| [`Tool`](#tool) | `rec` | one thing an agent can ask |
| [`Event`](#event) | `rec` | an event waiting to be fed to the editor |
| [`Ask`](#ask) | `rec` | an ask being answered |

| Functions | |
| :--- | :--- |
| [`refuse`](#refuse) | refuse an ask, with why |
| [`flag`](#flag) | whether an argument is given as true, or is not given and so is as it defaults |
| [`text_of`](#text_of) | an argument's text, owned, or nil when it is not given as one |
| [`shows`](#shows) | answer with the screen when the ask says to |
| [`did`](#did) | mark that an ask's tool changed the editor, so its answer waits for the screen to be still |
| [`drop`](#drop) | release what an ask holds |
| [`titled`](#titled) | whether the name an ask gives, if it gives one, is one the user can be shown, the ask refused when it is not |

---

## Constants

| Name | Type | Value | |
| :--- | :--- | :--- | :--- |
| `SAID` | `usize` | `2048` | the most bytes of what a tool is for, and of what is said of them all, that a client shows |
| `TITLE` | `usize` | `40` | the longest name an agent gives itself or a shell |
| `NEVER` | `u8` | `0` | it does not take the arguments that ask for the screen |
| `SHOWN` | `u8` | `1` | the screen comes with its answer unless it is told not to |
| `ASKED` | `u8` | `2` | the screen comes with its answer when it is asked for |
| `KEY` | `u8` | `0` |  |
| `MOUSE` | `u8` | `1` |  |
| `PASTE` | `u8` | `2` |  |
| `SAY` | `u8` | `0` | what an ask is answered with once it is done |
| `SCREEN` | `u8` | `1` | that, and the screen as it then is |
| `NEVER_UP` | `i64` | `0x7FFFFFFFFFFFFFFF` | a test is given as long as it takes |

## Types

### Tool

```mach
pub rec Tool {
    name:  str;
    about: str;
    props: str;
    needs: str;
    shows: u8;
    apart: str;
    brief: bool;
    run:   fun(*App, *mide.base.js.Value, *Ask);
}
```

one thing an agent can ask

| Field | Type | |
| :--- | :--- | :--- |
| `name` | `str` | what it is called by |
| `about` | `str` | what it is for, as the agent is told |
| `props` | `str` | its arguments, as the members of a json schema's properties |
| `needs` | `str` | the names of the ones it cannot do without, as the items of a json array |
| `shows` | `u8` | whether it answers with the screen: NEVER, SHOWN unless told not to, or ASKED for |
| `apart` | `str` | the argument that, given as true, has it answered whenever that is, holding up no call the client makes after it, or nil for a tool with none |
| `brief` | `bool` | it is one of those used most, whose arguments are said before anything is asked |
| `run` | `fun(*App, *mide.base.js.Value, *Ask)` | does it in a running editor, or nil for one the bridge answers itself |

### Event

```mach
pub rec Event {
    kind:  u8;
    key:   loom.core.io.Key;
    mouse: loom.core.io.Mouse;
    text:  str;
}
```

an event waiting to be fed to the editor

| Field | Type | |
| :--- | :--- | :--- |
| `kind` | `u8` | KEY, MOUSE or PASTE |
| `key` | `loom.core.io.Key` | the key |
| `mouse` | `loom.core.io.Mouse` | the pointer event |
| `text` | `str` | the pasted text, owned |

### Ask

```mach
pub rec Ask {
    who:    usize;
    id:     i64;
    out:    Bytes;
    failed: bool;
    feed:   Vector[Event];
    acted:  bool;
    then:   u8;
    styles: bool;
    tell:   fun(*App, *Ask);
    done:   fun(*App, *Ask, bool) bool;
    until:  i64;
    hold:   ptr;
    free:   fun(ptr);
    fed:    i64;
    busy:   bool;
}
```

an ask being answered

one that fed input or acted is answered when the screen has gone still after it. one with
a test is answered when the test says so, and is set aside while it waits, holding no
other ask up. one with none of these is answered at once.

| Field | Type | |
| :--- | :--- | :--- |
| `who` | `usize` | the client that sent it |
| `id` | `i64` | the number the client gave it, sent back with its answer |
| `out` | `Bytes` | the answer's text so far |
| `failed` | `bool` | the answer is a refusal |
| `feed` | `Vector[Event]` | input still to be sent |
| `acted` | `bool` | it changed the editor, by input fed or by what its tool did |
| `then` | `u8` | what it is answered with |
| `styles` | `bool` | the screen is to come with how each run of it is drawn |
| `tell` | `fun(*App, *Ask)` | writes what it has to say once it is done, for what is not known until then, or nil |
| `done` | `fun(*App, *Ask, bool) bool` | its test: whether it is done, called a frame at a time, and with late set once its time is up, when it says what it has to and is done. nil for an ask with no test |
| `until` | `i64` | when its test's time is up, on the clock that only runs forward, or NEVER_UP |
| `hold` | `ptr` | what its tool keeps for its test, or nil |
| `free` | `fun(ptr)` | frees that |
| `fed` | `i64` | when it last changed the editor |
| `busy` | `bool` | its test has more to do and is tried again at once, as one that works a little a frame |

## Functions

### refuse

```mach
pub fun refuse(k: *Ask, why: str, what: str)
```

refuse an ask, with why

| Parameter | |
| :--- | :--- |
| `k` | the ask |
| `why` | what is wrong |
| `what` | more of it, or nil |

### flag

```mach
pub fun flag(args: *mide.base.js.Value, name: str, unset: bool) bool
```

whether an argument is given as true, or is not given and so is as it defaults

### text_of

```mach
pub fun text_of(args: *mide.base.js.Value, name: str) str
```

an argument's text, owned, or nil when it is not given as one

### shows

```mach
pub fun shows(k: *Ask, args: *mide.base.js.Value, unset: bool)
```

answer with the screen when the ask says to

| Parameter | |
| :--- | :--- |
| `k` | the ask |
| `args` | its arguments |
| `unset` | whether it does when they do not say |

### did

```mach
pub fun did(k: *Ask)
```

mark that an ask's tool changed the editor, so its answer waits for the screen to be still

### drop

```mach
pub fun drop(k: *Ask)
```

release what an ask holds

### titled

```mach
pub fun titled(args: *mide.base.js.Value, k: *Ask) bool
```

whether the name an ask gives, if it gives one, is one the user can be shown, the ask
refused when it is not

