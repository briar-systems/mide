[mide](../README.md) / [ext](README.md) / **run**

# mide.ext.run

making the calls extensions' programs are owed

once a frame, before anything is drawn, the editor takes in what the programs wait on
and calls the functions they left. one that takes longer than a moment goes on for a few
milliseconds of each frame until it has ended, or until a person stops it. it is the one place
a program runs after it has loaded, so the editor is never in the middle of something of
its own, and a function may do anything the mide.* modules let it.

Source: [`src/ext/run.mach`](../../../src/ext/run.mach)

| Functions | |
| :--- | :--- |
| [`trim`](#trim) | keep what an extension said from growing without end, the oldest half going first |
| [`go_on`](#go_on) | go on for a turn with every call and load that is under way |
| [`leave`](#leave) | let go of what an extension's program is in the middle of, as the program ends |
| [`longest`](#longest) | the extension that has been in the middle of one call, or of loading, the longest |
| [`halt`](#halt) | end what an extension is in the middle of, as a person asked |
| [`overdue`](#overdue) | let go of the calls a person made that waited past calls.HOLD_MS for what their gate owed, which never came: a bug of the editor's, said where the extension's failures are |
| [`frame`](#frame) | take in what programs wait on and make the calls that are owed |
| [`drain`](#drain) | make the calls that wait |
| [`due`](#due) | how long the editor may wait for input before something here is due, in milliseconds, or -1 for as long as it likes |

---

## Functions

### trim

```mach
pub fun trim(x: *Ext)
```

keep what an extension said from growing without end, the oldest half going first

### go_on

```mach
pub fun go_on() bool
```

go on for a turn with every call and load that is under way

| Parameter | |
| :--- | :--- |
| **returns** | whether any of them ended |

### leave

```mach
pub fun leave(x: *Ext)
```

let go of what an extension's program is in the middle of, as the program ends

### longest

```mach
pub fun longest(ms: *i64) *Ext
```

the extension that has been in the middle of one call, or of loading, the longest

| Parameter | |
| :--- | :--- |
| `ms` | receives for how long, in milliseconds |
| **returns** | the extension, or nil when none is |

### halt

```mach
pub fun halt(x: *Ext)
```

end what an extension is in the middle of, as a person asked. one stopped in a call is
still there to be called, and one stopped as it loads did not load

### overdue

```mach
pub fun overdue(now: i64)
```

let go of the calls a person made that waited past calls.HOLD_MS for what their gate
owed, which never came: a bug of the editor's, said where the extension's failures are

| Parameter | |
| :--- | :--- |
| `now` | the time by clock, or a time past every call's to let go of all of them |

### frame

```mach
pub fun frame(a: *App)
```

take in what programs wait on and make the calls that are owed

| Parameter | |
| :--- | :--- |
| `a` | the app |

### drain

```mach
pub fun drain() bool
```

make the calls that wait

| Parameter | |
| :--- | :--- |
| **returns** | whether any were made |

### due

```mach
pub fun due() i64
```

how long the editor may wait for input before something here is due, in milliseconds,
or -1 for as long as it likes

